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
    args = parser.parse_args(argv)
    root = args.root.resolve()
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
