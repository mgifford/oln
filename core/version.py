"""The version of the shared software, separate from any node's content."""
from pathlib import Path


def read_version(root):
    path = Path(root) / 'VERSION'
    if not path.exists():
        return '0.0.0'
    return path.read_text(encoding='utf-8').strip().splitlines()[0]
