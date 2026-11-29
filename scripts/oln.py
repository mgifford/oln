#!/usr/bin/env python3
"""Thin entry point so `python3 scripts/oln.py ...` keeps working.

All logic lives in core.cli, which is import-safe for tests.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.cli import main

if __name__ == '__main__':
    sys.exit(main())
