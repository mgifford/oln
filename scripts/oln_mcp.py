#!/usr/bin/env python3
"""Read-only MCP server for this node (stdio JSON-RPC)."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.mcp_server import serve  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(prog='oln-mcp',
                                     description='Read-only MCP server over OLN records.')
    parser.add_argument('--root', default=ROOT, type=Path)
    args = parser.parse_args()
    serve(args.root)
    return 0


if __name__ == '__main__':
    sys.exit(main())
