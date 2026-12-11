#!/usr/bin/env python3
"""Run three deterministic OLN retrieval demonstrations.

These are actual local MCP calls, not model sessions and not MCP Dojo recordings. They show what
an agent would receive for three questions and preserve the snapshot and call sizes so a person
can inspect the evidence. They do not establish that an agent used the evidence correctly.

    python3 scripts/mcp_demonstrations.py
"""
import argparse
import datetime
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import mcp_server  # noqa: E402

CASES = [
    {
        'id': 'open-health-standards',
        'question': 'How do openEHR and FHIR complement each other?',
        'query': 'openEHR FHIR complement',
        'purpose': 'Multiple sources, claim-level evidence and distinct architectural responsibilities.',
    },
    {
        'id': 'gdhf-dpg-status',
        'question': ('Which Digital Public Goods were represented at GDHF 2026, and what does '
                     'the evidence establish about their registration status?'),
        'query': 'GDHF 2026 digital public good registration status',
        'purpose': 'Historical versus current status, evidence limitations and avoiding an '
                   'unsupported classification.',
    },
    {
        'id': 'agent-accessibility',
        'question': 'How should AI agents evaluate and improve web accessibility?',
        'query': 'WCAG Drupal automated checks accessibility',
        'purpose': 'Connecting standards, practices, tools and experiments; separating automated '
                   'checks from conformance and human evaluation.',
    },
]


def call(root, name, arguments):
    started = time.perf_counter()
    result = mcp_server.handle(root, 'tools/call', {'name': name, 'arguments': arguments})
    text = result['content'][0]['text']
    return json.loads(text), len(text.encode('utf-8')), round(
        (time.perf_counter() - started) * 1000, 1)


def run(root, limit):
    reports = []
    for case in CASES:
        case_limit = case.get('limit', limit)
        bundle, bundle_bytes, bundle_ms = call(
            root, 'get_research_bundle',
            {'query': case['query'], 'limit': case_limit, 'depth': 0})
        records = []
        for record in bundle.get('records') or []:
            records.append({
                'id': record['id'], 'title': record.get('title'),
                'url': record.get('url'), 'verification': record.get('verification'),
                'review_status': record.get('review_status'),
            })
        claims = []
        for claim in (bundle.get('claims') or [])[:6]:
            claims.append({
                'id': claim.get('id'), 'record': claim.get('record'),
                'text': claim.get('text'), 'url': claim.get('url'),
                'review_status': claim.get('review_status'),
                'evidence': [
                    {'url': item.get('url'), 'stance': item.get('stance'),
                     'review_status': item.get('review_status'),
                     'quote': item.get('quote'), 'limitations': item.get('limitations')}
                    for item in (claim.get('evidence') or [])[:3]
                ],
            })
        reports.append({
            'id': case['id'],
            'question': case['question'],
            'query': case['query'],
            'purpose': case['purpose'],
            'tool': 'get_research_bundle',
            'tool_arguments': {'query': case['query'], 'limit': case_limit, 'depth': 0},
            'snapshot': bundle.get('snapshot'),
            'result_bytes': bundle_bytes,
            'latency_ms': bundle_ms,
            'record_count': len(records),
            'claim_count': len(bundle.get('claims') or []),
            'challenging_evidence': len(bundle.get('challenging_evidence') or []),
            'sources': len(bundle.get('sources') or []),
            'limitations': [item.get('text') for item in (bundle.get('limitations') or [])][:5],
            'records': records,
            'claims': claims,
            'truncated': bundle.get('truncated'),
            'not_a_recording': True,
            'model_called': False,
        })
    return {
        'schema_version': 1,
        'generated_at': datetime.date.today().isoformat(),
        'kind': 'deterministic-retrieval-demonstration',
        'description': ('Actual local MCP calls for three questions. No model was called and no '
                        'MCP Dojo replay was produced. These show the evidence an agent would '
                        'receive; they do not show that an agent used it correctly.'),
        'snapshot': reports[0]['snapshot'] if reports else None,
        'cases': reports,
        'limits': [
            'Not a recording: there are no user, model or context events.',
            'Not an agent evaluation: no model selected these tools or wrote an answer.',
            'A person must review the evidence and the question before treating a demonstration '
            'as an educational example.',
            'The local snapshot differs from the deployed remote snapshot until the site is '
            'deployed and the Worker cache refreshes.',
        ],
    }


def markdown(report):
    lines = ['# MCP demonstration library (deterministic retrieval)', '',
             f"Generated {report['generated_at']}; snapshot {report['snapshot'] or 'unknown'}.", '',
             report['description'], '',
             'These are **not MCP Dojo recordings**. No model was called. They show the evidence '
             'an agent would receive for each question, with the exact query, snapshot and result '
             'size so a person can reproduce the call.', '']
    for case in report['cases']:
        lines += [f"## {case['question']}", '',
                  f"- Query: `{case['query']}`",
                  f"- Tool: `{case['tool']}` with `{json.dumps(case['tool_arguments'])}`",
                  f"- Snapshot: `{case['snapshot']}`",
                  f"- Result: {case['result_bytes']} bytes, {case['record_count']} records, "
                  f"{case['claim_count']} claims, {case['challenging_evidence']} challenging "
                  f"evidence items, {case['sources']} source references",
                  f"- Purpose: {case['purpose']}", '', 'Records:']
        lines += [f"- `{record['id']}` — {record['title']} (`{record['url']}`)"
                  for record in case['records']]
        lines += ['', 'Claims with evidence:']
        for claim in case['claims']:
            lines.append(f"- `{claim['record']}#{claim['id']}`: {claim['text']}")
            for item in claim['evidence']:
                lines.append(f"  - {item['stance']} ({item['review_status']}): "
                             f"{item['url']}")
                if item.get('quote'):
                    lines.append(f"    > {item['quote'][:300]}")
                if item.get('limitations'):
                    lines.append(f"    Limitation: {item['limitations']}")
        if case['limitations']:
            lines += ['', 'Recorded limitations:']
            lines += [f'- {value}' for value in case['limitations']]
        lines.append('')
    lines += ['## Limits', '']
    lines += [f'- {value}' for value in report['limits']]
    lines.append('')
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=pathlib.Path, default=ROOT)
    parser.add_argument('--limit', type=int, default=4)
    parser.add_argument('--json', type=pathlib.Path,
                        default=ROOT / 'reports/mcp-demonstrations-2026-12-09.json')
    parser.add_argument('--markdown', type=pathlib.Path,
                        default=ROOT / 'docs/analysis/mcp-demonstrations-2026-12-09.md')
    args = parser.parse_args(argv)
    report = run(args.root.resolve(), args.limit)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                         encoding='utf-8')
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown(report), encoding='utf-8')
    print(json.dumps({'snapshot': report['snapshot'],
                      'cases': [{'id': case['id'], 'records': case['record_count'],
                                 'claims': case['claim_count'],
                                 'bytes': case['result_bytes']}
                                for case in report['cases']]}, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
