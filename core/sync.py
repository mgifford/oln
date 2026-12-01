"""Software synchronisation: update the shared half of a node, never its knowledge.

A release is a directory produced by `export-template`: it carries `release.json` (version and
a hash per shared file) plus the files themselves. Updating is a comparison and a copy, not a
merge:

- only shared paths are ever written; knowledge, configuration, governance, reports, media and
  local drafts are protected even if a release lists them, and any other path a release lists
  (a git hook, an absolute path, a path climbing out with `..`) is ignored and reported;
- every file is checked against the hash in `release.json` before it is copied, so a corrupted
  or partly copied release is refused. The hashes travel with the files, so they cannot show
  who made the release: use a release only from a source you trust;
- overwritten files are backed up first, under `local/backup/`, which is gitignored;
- the default is a dry run. Writing requires `--apply`.

This is deliberately not a git merge or a fork sync: a node's intentional divergence from
upstream is allowed, and the update shows what it would replace.
"""
import hashlib, json, shutil
from datetime import datetime
from pathlib import Path, PurePosixPath

RELEASE_NAME = 'release.json'
RELEASE_SCHEMA_VERSION = 1
SHARED_DIRS = ('core', 'scripts', 'schemas', 'tests', 'examples')
SHARED_FILES = (
    'VERSION', 'LICENSE', 'LICENSE-CONTENT', '.gitignore',
    'docs/PRINCIPLES.md', 'docs/WORKFLOW.md', 'docs/FEDERATION.md',
    '.github/workflows/pages.yml', '.github/workflows/link-check.yml',
    '.github/workflows/source-check.yml', '.github/workflows/ci.yml',
    '.github/ISSUE_TEMPLATE/resource.yml',
)
PROTECTED = (
    'knowledge', 'config', 'governance', 'local', 'media', 'reports',
    'docs/adr', 'docs/audit', 'docs/archive',
    'README.md', 'docs/CHARTER.md', 'docs/STATUS.md',
)


def is_protected(relative):
    relative = str(relative).replace('\\', '/')
    return any(relative == prefix or relative.startswith(prefix + '/')
               for prefix in PROTECTED)


def is_shared(relative):
    """True for a relative path the software owns: a shared file, or one inside a shared
    directory. Absolute paths, backslashes and `..` never qualify."""
    if not isinstance(relative, str) or '\\' in relative:
        return False
    path = PurePosixPath(relative)
    if path.is_absolute() or '..' in path.parts:
        return False
    return relative in SHARED_FILES or (len(path.parts) > 1 and path.parts[0] in SHARED_DIRS)


def shared_files(root):
    """Every file the software owns, as paths relative to the node root."""
    root = Path(root)
    paths = set()
    for name in SHARED_DIRS:
        directory = root / name
        if not directory.is_dir():
            continue
        for path in directory.rglob('*'):
            if path.is_file() and '__pycache__' not in path.parts and path.suffix != '.pyc':
                paths.add(path.relative_to(root).as_posix())
    for name in SHARED_FILES:
        if (root / name).is_file():
            paths.add(name)
    return sorted(paths)


def _sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_release(root, version):
    root = Path(root)
    files = {}
    for relative in shared_files(root):
        if is_protected(relative):
            continue
        files[relative] = _sha256(root / relative)
    return {
        'schema_version': RELEASE_SCHEMA_VERSION,
        'version': version,
        'files': files,
    }


def write_release(root, version):
    root = Path(root)
    release = build_release(root, version)
    (root / RELEASE_NAME).write_text(
        json.dumps(release, indent=2, sort_keys=True, ensure_ascii=False) + '\n',
        encoding='utf-8')
    return release


def read_release(directory):
    path = Path(directory) / RELEASE_NAME
    if not path.exists():
        raise ValueError(f'{directory} has no {RELEASE_NAME}')
    release = json.loads(path.read_text(encoding='utf-8'))
    if release.get('schema_version') != RELEASE_SCHEMA_VERSION:
        raise ValueError(f'unsupported release schema {release.get("schema_version")!r}')
    if not isinstance(release.get('files'), dict):
        raise ValueError('release has no file list')
    return release


def compare(root, release_dir):
    """What an update would change. Reads only the release and the local node."""
    root = Path(root)
    release = read_release(release_dir)
    changed, same, protected, invalid, missing, outside = [], [], [], [], [], []
    for relative, expected in sorted(release['files'].items()):
        if is_protected(relative):
            protected.append(relative)
            continue
        if not is_shared(relative):
            outside.append(relative)
            continue
        source = Path(release_dir) / relative
        if not source.is_file():
            missing.append(relative)
            continue
        if _sha256(source) != expected:
            invalid.append(relative)
            continue
        target = root / relative
        if not target.exists():
            changed.append((relative, 'new'))
        elif _sha256(target) != expected:
            changed.append((relative, 'update'))
        else:
            same.append(relative)
    return {'version': release.get('version', '?'), 'changed': changed, 'same': same,
            'protected': protected, 'invalid': invalid, 'missing': missing,
            'outside': outside}


def apply_update(root, release_dir, backup_root=None):
    """Apply a comparison. Refuses as a whole if the release is not intact."""
    plan = compare(root, release_dir)
    if plan['invalid'] or plan['missing']:
        raise ValueError('the release is not intact; nothing was written')
    root = Path(root)
    stamp = datetime.now().strftime('%Y%m%dT%H%M%S')
    backup = Path(backup_root) if backup_root else root / 'local' / 'backup' / stamp
    copied = []
    for relative, _kind in plan['changed']:
        target = root / relative
        if target.exists():
            saved = backup / relative
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(target, saved)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(release_dir) / relative, target)
        copied.append(relative)
    # Record the applied release, so `software-status` reflects what is installed.
    shutil.copyfile(Path(release_dir) / RELEASE_NAME, root / RELEASE_NAME)
    return {'copied': copied, 'backup': backup, 'version': plan['version']}


def status(root):
    """Local version, and how the node diverges from its recorded release."""
    root = Path(root)
    from .version import read_version
    version = read_version(root)
    report = {'version': version, 'release': None, 'diverged': [], 'missing': []}
    if not (root / RELEASE_NAME).exists():
        return report
    release = json.loads((root / RELEASE_NAME).read_text(encoding='utf-8'))
    report['release'] = release.get('version')
    for relative, expected in sorted(release.get('files', {}).items()):
        target = root / relative
        if not target.exists():
            report['missing'].append(relative)
        elif _sha256(target) != expected:
            report['diverged'].append(relative)
    return report


def report_text(plan):
    lines = [f"Release version: {plan['version']}",
             f"Would change: {len(plan['changed'])}, unchanged: {len(plan['same'])}"]
    for relative, kind in plan['changed']:
        lines.append(f'  {kind:6} {relative}')
    if plan['protected']:
        lines.append(f'Ignored (protected): {len(plan["protected"])}')
    if plan.get('outside'):
        lines.append(f'Ignored (not shared software): {", ".join(plan["outside"])}')
    if plan['invalid']:
        lines.append(f'Refused (hash mismatch): {", ".join(plan["invalid"])}')
    if plan['missing']:
        lines.append(f'Refused (file missing from release): {", ".join(plan["missing"])}')
    return '\n'.join(lines)
