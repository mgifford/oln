# MCP server (read-only)

`scripts/oln_mcp.py` exposes approved public records over the Model Context Protocol, stdio
JSON-RPC. It uses only the Python standard library, makes no network calls, and cannot write.

```sh
python3 scripts/oln_mcp.py --root .
```

Client configuration for any stdio MCP client:

```json
{
  "mcpServers": {
    "oln": {
      "command": "python3",
      "args": ["/absolute/path/to/oln/scripts/oln_mcp.py", "--root", "/absolute/path/to/oln"]
    }
  }
}
```

## Tools

| Tool | Arguments | Returns |
|---|---|---|
| `search_records` | `query`, optional `topic`, `limit` | id, title, summary, topics, verification, URL |
| `get_record` | `id` | the full public record |
| `list_topics` | — | topic ids with record counts |
| `list_sources` | optional `query` | unique sources with citing records |
| `get_source` | `id` | one source and the records citing it |
| `get_manifest` | — | the federation manifest |

## Resources

| URI | Contents |
|---|---|
| `oln://llms.txt` | what to read first |
| `oln://resources.json` | approved public records |
| `oln://sources.json` | the source catalogue |
| `oln://federation.json` | the manifest |

## Guarantees and limits

- Only `public` + `approved` records. Pending records and local drafts are invisible.
- No write tools, no authentication, no network. A write proposal goes through an issue or a
  pull request, where a person reviews it.
- Search is a case-insensitive substring over title, summary, notes, id and topics. There is no
  semantic search and no ranking beyond the order of records.
- `limit` defaults to 10 for search; there is no cursor pagination.
