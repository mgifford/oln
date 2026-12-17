#!/usr/bin/env python3
"""Measure 13 representative retrieval tasks against the local MCP server.

For each task, compare one `get_research_bundle` call with the older
`search_records` + one `get_record` per result. The report records tool calls,
response bytes and whether the task's expected anchor record was retrieved. It
does not judge answer quality and does not use a model.

    python3 scripts/oln.py build
    python3 scripts/retrieval_quality.py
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


def call(root, name, arguments):
    started = time.perf_counter()
    result = mcp_server.handle(root, 'tools/call', {'name': name, 'arguments': arguments})
    text = result['content'][0]['text']
    elapsed = (time.perf_counter() - started) * 1000
    return json.loads(text), len(text.encode('utf-8')), elapsed


def run(root, config, limit):
    tasks = config.get('tasks') or []
    rows = []
    snapshots = set()
    for task in tasks:
        query = task['query']
        anchor = task['anchor']
        bundle, bundle_bytes, bundle_ms = call(
            root, 'get_research_bundle', {'query': query, 'limit': limit, 'depth': 0})
        _compact, compact_bytes, _compact_ms = call(
            root, 'get_research_bundle',
            {'query': query, 'limit': limit, 'depth': 0, 'compact': True})
        snapshots.add(bundle.get('snapshot'))
        search, search_bytes, search_ms = call(
            root, 'search_records', {'query': query, 'limit': limit})
        search_calls = 1
        search_total_bytes = search_bytes
        for item in search:
            _record, record_bytes, _record_ms = call(root, 'get_record', {'id': item['id']})
            search_calls += 1
            search_total_bytes += record_bytes
        bundle_ids = [item['id'] for item in bundle.get('records') or []]
        search_ids = [item['id'] for item in search]
        claims = bundle.get('claims') or []
        rows.append({
            'id': task['id'],
            'question': task['question'],
            'query': query,
            'anchor': anchor,
            'bundle': {
                'calls': 1,
                'bytes': bundle_bytes,
                'ms': round(bundle_ms, 1),
                'records': bundle_ids,
                'anchor_found': anchor in bundle_ids,
                'claims': len(claims),
                'claims_with_evidence': sum(1 for claim in claims
                                            if claim.get('has_public_evidence')),
            },
            'search_then_records': {
                'calls': search_calls,
                'bytes': search_total_bytes,
                'ms': round(search_ms, 1),
                'records': search_ids,
                'anchor_found': anchor in search_ids,
            },
        })
    totals = {
        'tasks': len(rows),
        'bundle_calls': sum(row['bundle']['calls'] for row in rows),
        'search_then_records_calls': sum(row['search_then_records']['calls'] for row in rows),
        'bundle_bytes': sum(row['bundle']['bytes'] for row in rows),
        'search_then_records_bytes': sum(row['search_then_records']['bytes'] for row in rows),
        'anchors_in_bundle': sum(1 for row in rows if row['bundle']['anchor_found']),
        'anchors_in_search': sum(1 for row in rows if row['search_then_records']['anchor_found']),
    }
    snapshot = next(iter(snapshots)) if len(snapshots) == 1 else None
    return {
        'schema_version': 1,
        'generated_at': datetime.date.today().isoformat(),
        'limit': limit,
        'snapshot': snapshot,
        'tasks': rows,
        'totals': totals,
    }



def _mean(values):
    values = [value for value in values if value is not None]
    return round(sum(values) / len(values), 3) if values else None


def evaluate_suite(root, suite, limit):
    """Deterministic known-answer retrieval evaluation. No model, no answer generation."""
    rows = []
    for case in suite.get('cases') or []:
        query = case['query']
        arguments = {'query': query, 'limit': limit, 'depth': 0}
        if case.get('collection'):
            arguments['collection'] = case['collection']
        bundle, bundle_bytes, bundle_ms = call(
            root, 'get_research_bundle', arguments)
        _compact, compact_bytes, _compact_ms = call(
            root, 'get_research_bundle', dict(arguments, compact=True))
        records = [item['id'] for item in bundle.get('records') or []]
        claims = bundle.get('claims') or []
        expected_records = case.get('expect_records') or []
        expected_claims = case.get('expect_claims') or []
        record_hits = [value for value in expected_records if value in records]
        claim_keys = {f"{item.get('record')}#{item.get('claim')}" for item in claims}
        claim_hits = [value for value in expected_claims if value in claim_keys]
        if case.get('expect_none'):
            recall = precision = 1.0 if not records and not claims else 0.0
            mrr = 1.0 if not records else 0.0
        else:
            recall = len(record_hits) / len(expected_records) if expected_records else None
            precision = (len(record_hits) / len(records)) if records else 0.0
            mrr = 0.0
            for index, value in enumerate(records, 1):
                if value in expected_records:
                    mrr = 1.0 / index
                    break
        citations = [item.get('url') or '' for item in claims]
        citation_ok = bool(claims) and all(
            f"/records/{item.get('record')}/#claim-{item.get('claim')}" in (item.get('url') or '')
            for item in claims)
        expected_citations = [item for item in claims
                              if f"{item.get('record')}#{item.get('claim')}" in expected_claims]
        rows.append({
            'id': case['id'],
            'kind': case.get('kind', 'known-answer'),
            'question': case.get('question', ''),
            'query': query,
            'collection': case.get('collection', ''),
            'expect_records': expected_records,
            'expect_claims': expected_claims,
            'expect_none': bool(case.get('expect_none')),
            'expect_challenge': bool(case.get('expect_challenge')),
            'retrieved_records': records,
            'record_hits': record_hits,
            'recall_at_k': recall,
            'precision_at_k': round(precision, 3),
            'mrr': round(mrr, 3),
            'retrieved_claims': sorted(claim_keys),
            'claim_hits': claim_hits,
            'claim_recall': (len(claim_hits) / len(expected_claims)
                             if expected_claims else None),
            'citation_accuracy': (1.0 if citation_ok else 0.0) if claims else None,
            'expected_citations_resolve': (all(
                f"/records/{item.get('record')}/#claim-{item.get('claim')}"
                in (item.get('url') or '') for item in expected_citations)
                if expected_claims else None),
            'unsupported_detected': (not records and not claims) if case.get('expect_none')
            else None,
            'contradiction_retrieved': (
                any(item.get('has_challenging_evidence') for item in claims)
                if case.get('expect_challenge') else None),
            'context_bytes': bundle_bytes,
            'context_bytes_compact': compact_bytes,
            'latency_ms': round(bundle_ms, 1),
        })
    by_kind = {}
    for row in rows:
        bucket = by_kind.setdefault(row['kind'], [])
        bucket.append(row)
    summary = {
        'cases': len(rows),
        'recall_at_k': _mean([row['recall_at_k'] for row in rows]),
        'precision_at_k': _mean([row['precision_at_k'] for row in rows]),
        'mrr': _mean([row['mrr'] for row in rows]),
        'claim_recall': _mean([row['claim_recall'] for row in rows]),
        'citation_accuracy': _mean([row['citation_accuracy'] for row in rows]),
        'unsupported_detection': _mean([row['unsupported_detected'] for row in rows]),
        'contradiction_retrieval': _mean([row['contradiction_retrieved'] for row in rows]),
        'context_bytes': sum(row['context_bytes'] for row in rows),
        'context_bytes_compact': sum(row['context_bytes_compact'] for row in rows),
        'latency_ms': round(sum(row['latency_ms'] for row in rows), 1),
    }
    by_kind_summary = {
        kind: {
            'cases': len(bucket),
            'recall_at_k': _mean([row['recall_at_k'] for row in bucket]),
            'mrr': _mean([row['mrr'] for row in bucket]),
        }
        for kind, bucket in sorted(by_kind.items())
    }
    return {
        'schema_version': 1,
        'generated_at': datetime.date.today().isoformat(),
        'limit': limit,
        'suite': suite.get('name', ''),
        'cases': rows,
        'summary': summary,
        'by_kind': by_kind_summary,
        'limits': [
            'Expected records and claims were chosen by a reviewer; a different reviewer could '
            'choose others.',
            'Finding an expected record is a coverage proxy, not proof that the returned '
            'evidence answers the question.',
            'The evaluation is deterministic retrieval only. No model generates or grades an '
            'answer.',
            'The approved corpus has no approved evidence with stance challenges, so '
            'contradiction retrieval is not exercised by this suite; a disagreement record and a '
            'synthetic bundle test cover the path.',
        ],
    }


def suite_markdown(report):
    lines = [
        '# Retrieval evaluation — known-answer suite', '',
        f"Generated {report['generated_at']}; `get_research_bundle` limit {report['limit']}, "
        f"depth 0; local in-process MCP calls. Suite: {report['suite']}.", '',
        'This separates deterministic retrieval from LLM answer evaluation. It does not call a '
        'model and does not judge an answer.', '',
        '| Case | Kind | Recall@K | Precision@K | MRR | Claim recall | Context bytes | Compact bytes | ms |',
        '|---|---|---:|---:|---:|---:|---:|---:|---:|',
    ]
    for row in report['cases']:
        recall = '—' if row['recall_at_k'] is None else row['recall_at_k']
        claim = '—' if row['claim_recall'] is None else row['claim_recall']
        lines.append(f"| {row['id']} | {row['kind']} | {recall} | {row['precision_at_k']} | "
                     f"{row['mrr']} | {claim} | {row['context_bytes']} | "
                     f"{row['context_bytes_compact']} | {row['latency_ms']} |")
    summary = report['summary']
    lines += ['', '## Summary', '', '| Measure | Value |', '|---|---:|']
    for key in ('cases', 'recall_at_k', 'precision_at_k', 'mrr', 'claim_recall',
                'citation_accuracy', 'unsupported_detection', 'contradiction_retrieval',
                'context_bytes', 'context_bytes_compact', 'latency_ms'):
        value = summary[key]
        lines.append(f"| {key.replace('_', ' ')} | "
                     f"{'not exercised' if value is None else value} |")
    lines += ['', '## By kind', '', '| Kind | Cases | Recall@K | MRR |', '|---|---:|---:|---:|']
    for kind, value in report['by_kind'].items():
        lines.append(f"| {kind} | {value['cases']} | {value['recall_at_k']} | {value['mrr']} |")
    lines += ['', '## Limits', '']
    lines += [f'- {value}' for value in report['limits']]
    lines.append('')
    return '\n'.join(lines)


def markdown(report):
    lines = [
        '# Retrieval quality — 13 representative tasks',
        '',
        f"Generated {report['generated_at']}; `get_research_bundle` limit "
        f"{report['limit']}, depth 0; local in-process MCP calls.",
        '',
        'This is a deterministic retrieval report, not a relevance judgement. The anchor is the '
        'record a reviewer would expect for the task; finding it is a proxy for coverage, not '
        'proof that an answer is correct.',
        '',
        '| Task | Bundle calls | Search + records calls | Bundle bytes | Search + records bytes | '
        'Anchor in bundle | Anchor in search |',
        '|---|---:|---:|---:|---:|---|---|',
    ]
    for row in report['tasks']:
        lines.append(
            f"| {row['id']} | {row['bundle']['calls']} | "
            f"{row['search_then_records']['calls']} | {row['bundle']['bytes']} | "
            f"{row['search_then_records']['bytes']} | "
            f"{'yes' if row['bundle']['anchor_found'] else 'no'} | "
            f"{'yes' if row['search_then_records']['anchor_found'] else 'no'} |")
    totals = report['totals']
    lines += [
        '',
        '## Totals',
        '',
        '| Measure | Bundle | Search + records |',
        '|---|---:|---:|',
        f"| Calls | {totals['bundle_calls']} | {totals['search_then_records_calls']} |",
        f"| Bytes | {totals['bundle_bytes']} | {totals['search_then_records_bytes']} |",
        f"| Anchors found | {totals['anchors_in_bundle']} / {totals['tasks']} | "
        f"{totals['anchors_in_search']} / {totals['tasks']} |",
        '',
        '## Limits',
        '',
        '- The query is the only input; topic, date and verification filters are not exercised.',
        '- The anchor set was chosen for these tasks. A different reviewer could choose other '
        'anchors, and a found anchor says nothing about whether the returned claims support an '
        'answer.',
        '- Calls are local in-process tool calls, not HTTP or model calls. Response bytes are the '
        'UTF-8 length of the compact JSON text.',
        '- No human relevance judgement, keyboard walk or screen-reader review was part of this '
        'report.',
        '',
    ]
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=pathlib.Path, default=ROOT)
    parser.add_argument('--config', type=pathlib.Path,
                        default=ROOT / 'config/retrieval-quality.json')
    parser.add_argument('--json', type=pathlib.Path,
                        default=ROOT / 'reports/retrieval-quality-2026-12-07.json')
    parser.add_argument('--markdown', type=pathlib.Path,
                        default=ROOT / 'docs/analysis/retrieval-quality-2026-12-07.md')
    parser.add_argument('--limit', type=int, default=5)
    parser.add_argument('--suite', type=pathlib.Path, default=None,
                        help='evaluate a known-answer suite instead of the 13-task report')
    parser.add_argument('--suite-json', type=pathlib.Path,
                        default=ROOT / 'reports/retrieval-eval-2026-12-09.json')
    parser.add_argument('--suite-markdown', type=pathlib.Path,
                        default=ROOT / 'docs/analysis/retrieval-eval-2026-12-09.md')
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.suite:
        suite = json.loads(args.suite.read_text(encoding='utf-8'))
        result = evaluate_suite(root, suite, args.limit)
        args.suite_json.parent.mkdir(parents=True, exist_ok=True)
        args.suite_json.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
        args.suite_markdown.parent.mkdir(parents=True, exist_ok=True)
        args.suite_markdown.write_text(suite_markdown(result), encoding='utf-8')
        print(json.dumps(result['summary'], indent=2))
        return 0
    config = json.loads(args.config.read_text(encoding='utf-8'))
    report = run(root, config, args.limit)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown(report), encoding='utf-8')
    print(json.dumps(report['totals'], indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
