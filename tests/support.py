import json, pathlib, shutil
from core.model import ROOT


def record(**overrides):
    base = {
        'id': 'sample',
        'type': 'resource',
        'title': 'Sample resource',
        'summary': 'A sample summary.',
        'visibility': 'public',
        'review_status': 'pending',
        'sources': [{'url': 'https://example.org/source'}],
        'evidence': [],
    }
    base.update(overrides)
    return base


def node(directory, records=()):
    """Minimal node: real node config plus only the supplied records."""
    root = pathlib.Path(directory)
    (root / 'config').mkdir(parents=True, exist_ok=True)
    (root / 'knowledge').mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / 'config/node.json', root / 'config/node.json')
    shutil.copy(ROOT / 'config/network.json', root / 'config/network.json')
    for name in ('events.json', 'topics.json'):
        if (ROOT / 'config' / name).exists():
            shutil.copy(ROOT / 'config' / name, root / 'config' / name)
    for item in records:
        (root / 'knowledge' / f'{item["id"]}.json').write_text(
            json.dumps(item, indent=2), encoding='utf-8')
    return root
