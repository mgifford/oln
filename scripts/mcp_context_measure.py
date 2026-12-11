#!/usr/bin/env python3
"""Measure the context an MCP client would carry for each benchmark question.

This is a deterministic, server-side measurement. It counts:

* the system instructions from the canonical contract;
* the tool definitions a client would send (name, description, input schema);
* the question;
* the tool-result text for a research bundle, a compact bundle, or search + records.

It reports characters, UTF-8 bytes and an **estimated** token count at four characters per
token. It does not measure provider input/output tokens, cache tokens, energy or carbon. Those
are different quantities and are not inferred here.

    python3 scripts/mcp_context_measure.py
"""
import argparse
import datetime
import json
import math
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
    return text, len(text.encode('utf-8')), elapsed


def measure(root, suite, limit):
    contract = json.loads((ROOT / 'schemas/mcp-tools.json').read_text(encoding='utf-8'))
    system = contract.get('instructions') or ''
    tools = [{key: tool[key] for key in ('name', 'description', 'inputSchema') if key in tool}
             for tool in contract.get('tools') or []]
    tools_text = json.dumps(tools, ensure_ascii=False, separators=(',', ':'))
    rows = []
    for case in suite.get('cases') or []:
        if case.get('expect_none'):
            # An unsupported question still costs system + tools + question; it returns little.
            pass
        question = case.get('question') or case.get('query') or ''
        full, full_bytes, full_ms = call(
            root, 'get_research_bundle',
            {'query': case['query'], 'limit': limit, 'depth': 0})
        compact, compact_bytes, compact_ms = call(
            root, 'get_research_bundle',
            {'query': case['query'], 'limit': limit, 'depth': 0, 'compact': True})
        search, search_bytes, search_ms = call(
            root, 'search_records', {'query': case['query'], 'limit': limit})
        records = json.loads(search)
        record_text = []
        record_bytes = 0
        for item in records:
            text, size, _ms = call(root, 'get_record', {'id': item['id']})
            record_text.append(text)
            record_bytes += size
        search_path = search + ''.join(record_text)
        base = len(system) + len(tools_text) + len(question)
        rows.append({
            'id': case['id'],
            'kind': case.get('kind', 'known-answer'),
            'query': case['query'],
            'system_chars': len(system),
            'tool_definitions_chars': len(tools_text),
            'question_chars': len(question),
            'bundle_chars': len(full),
            'bundle_bytes': full_bytes,
            'bundle_estimated_tokens': math.ceil(len(full) / 4),
            'bundle_total_chars': base + len(full),
            'bundle_total_estimated_tokens': math.ceil((base + len(full)) / 4),
            'compact_chars': len(compact),
            'compact_bytes': compact_bytes,
            'compact_estimated_tokens': math.ceil(len(compact) / 4),
            'compact_total_chars': base + len(compact),
            'compact_total_estimated_tokens': math.ceil((base + len(compact)) / 4),
            'search_path_chars': len(search_path),
            'search_path_bytes': search_bytes + record_bytes,
            'search_path_estimated_tokens': math.ceil(len(search_path) / 4),
            'search_path_total_chars': base + len(search_path),
            'search_path_total_estimated_tokens': math.ceil((base + len(search_path)) / 4),
            'record_count': len(records),
            'bundle_ms': round(full_ms, 1),
            'compact_ms': round(compact_ms, 1),
            'search_path_ms': round(search_ms, 1),
        })
    totals = {
        'cases': len(rows),
        'system_chars': len(system),
        'tool_definitions_chars': len(tools_text),
        'bundle_chars': sum(row['bundle_chars'] for row in rows),
        'compact_chars': sum(row['compact_chars'] for row in rows),
        'search_path_chars': sum(row['search_path_chars'] for row in rows),
        'bundle_total_estimated_tokens': sum(row['bundle_total_estimated_tokens'] for row in rows),
        'compact_total_estimated_tokens': sum(row['compact_total_estimated_tokens'] for row in rows),
        'search_path_total_estimated_tokens': sum(
            row['search_path_total_estimated_tokens'] for row in rows),
    }
    snapshot = None
    try:
        snapshot = json.loads((ROOT / 'site/federation.json').read_text(
            encoding='utf-8')).get('snapshot_id')
    except (OSError, ValueError):
        pass
    return {
        'schema_version': 1,
        'generated_at': datetime.date.today().isoformat(),
        'snapshot': snapshot,
        'limit': limit,
        'method': {
            'system': 'canonical contract instructions',
            'tool_definitions': 'name, description and inputSchema for all tools',
            'result': 'MCP text content, UTF-8',
            'estimated_tokens': 'ceil(characters / 4); an estimate, not provider tokens',
        },
        'cases': rows,
        'totals': totals,
        'limits': [
            'Characters and bytes are exact for the measured strings; estimated tokens are not.',
            'Provider input/output and cache token counts are not available and are not inferred.',
            'The client may add framing, system prompts or history not measured here.',
            'The measurement is one local in-process run; latency is not a benchmark.',
            'No energy or carbon estimate is made.',
        ],
    }


def markdown(report):
    lines = [
        '# MCP context measurement', '',
        f"Generated {report['generated_at']}; snapshot {report['snapshot'] or 'not built'}; "
        f"`get_research_bundle` limit {report['limit']}, depth 0.", '',
        'This is a deterministic server-side measurement, not a model token count. Estimated '
        'tokens use four characters per token and are labelled as estimates.', '',
        '| Case | Bundle chars | Compact chars | Search+records chars | Bundle total est. tokens | Compact total est. tokens |',
        '|---|---:|---:|---:|---:|---:|',
    ]
    for row in report['cases']:
        lines.append(f"| {row['id']} | {row['bundle_chars']} | {row['compact_chars']} | "
                     f"{row['search_path_chars']} | {row['bundle_total_estimated_tokens']} | "
                     f"{row['compact_total_estimated_tokens']} |")
    totals = report['totals']
    lines += ['', '## Totals', '', '| Measure | Value |', '|---|---:|']
    for key, value in totals.items():
        lines.append(f'| {key.replace("_", " ")} | {value} |')
    lines += ['', '## Limits', '']
    lines += [f'- {value}' for value in report['limits']]
    lines.append('')
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=pathlib.Path, default=ROOT)
    parser.add_argument('--suite', type=pathlib.Path,
                        default=ROOT / 'config/retrieval-eval-2026-12-09.json')
    parser.add_argument('--json', type=pathlib.Path,
                        default=ROOT / 'reports/mcp-context-2026-12-09.json')
    parser.add_argument('--markdown', type=pathlib.Path,
                        default=ROOT / 'docs/analysis/mcp-context-2026-12-09.md')
    parser.add_argument('--limit', type=int, default=5)
    args = parser.parse_args(argv)
    suite = json.loads(args.suite.read_text(encoding='utf-8'))
    report = measure(args.root.resolve(), suite, args.limit)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                         encoding='utf-8')
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown(report), encoding='utf-8')
    print(json.dumps(report['totals'], indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
