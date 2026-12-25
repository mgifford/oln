"""Export a blank node from this repository.

The template is the reusable half: software, schemas, tests, workflows, documentation and
example fixtures. Personal material — knowledge, events, topic vocabulary, source registry,
reports, media, local drafts and this node's ADRs — is not copied.

The result must work on its own: its tests run, `validate` passes and `build` produces a site.
"""
import json, shutil
from pathlib import Path

TEMPLATE_ID = 'example-node'
COPY_DIRS = ('core', 'scripts', 'schemas', 'tests', 'examples')
COPY_FILES = ('LICENSE', 'LICENSE-CONTENT', '.gitignore', 'VERSION', 'AGENTS.md')
COPY_DOCS = ('PRINCIPLES.md', 'WORKFLOW.md', 'FEDERATION.md', 'TERMINOLOGY.md',
             'ENGAGE.md', 'MCP.md', 'NODE-DISCOVERABILITY.md', 'EVENTS.md',
             'EVENT-CHECKLIST.md', 'CAPTURE-AND-REUSE.md', 'COMMUNITY-NODES.md',
             'MAINTENANCE.md', 'MAINTENANCE-CHECKLIST.md')
COPY_WORKFLOWS = ('pages.yml', 'link-check.yml', 'source-check.yml')

NODE_CONFIG = {
    'schema_version': 1,
    'id': TEMPLATE_ID,
    'name': 'Example OLN node',
    'description': 'A new node. Replace this description with what your community learns about.',
    'base_url': 'https://example.org/',
    'visibility': 'public',
    'peers': [],
    'topics': [],
    'node_type': 'independent public knowledge node',
    'about': 'Replace this with what this node is for and how it is maintained.',
    'language': 'en',
    'maintainer': {'name': 'Your name', 'url': ''},
    'mcp_description': 'Read-only Model Context Protocol access to approved records.',
    'publication': {'require_review': True},
    'ai': {'provider': 'none'},
    'repository': '',
    'discovery': {'server_name': 'org.example/example-node',
                  'protocol_versions': ['2024-11-05'],
                  'registry': 'https://registry.modelcontextprotocol.io',
                  'server_card': 'experimental'},
    'software_licence': 'AGPL-3.0-only',
    'content_licence': 'CC-BY-SA-4.0',
    'licence_note': ('Software is AGPL-3.0-only. Content licensing is your decision; the '
                     'template sets CC-BY-SA-4.0 as a starting point.'),
}

GOVERNANCE = """# Node governance

Replace this template with your community's rules. It describes a starting point, not a
recommendation that fits every context.

## Ownership

`config/ownership.json` records which files are shared software and which belong to this node.

## Contribution and review

- Contributions arrive through an issue form or a pull request. Do not submit private or
  confidential information; issues are public.
- A record is published only when `visibility` is `public` and `review_status` is `approved`.
  The reviewer records the decision in `review_history`, naming themselves.
- An approved record is not rewritten: changes are staged in `knowledge/updates/`, reviewed,
  and applied as a decision that appends to history.

## Evidence

- Keep each source's position separate. Do not merge positions into one conclusion.
- Never fabricate evidence, dates, authors, licences or verification status.
- Approval is not verification: `verification` says how far the claim was checked, and a
  record above `unverified` needs evidence and a note.

## Privacy

This repository may be public. Keep private notes in `local/` (gitignored) or a separate
repository. Public-export filtering is a safeguard, not a confidentiality boundary.

## Audiences

Scopes are `public`, `team` and `private`. Only the public build writes to `site/`; team and
private builds belong in `local/build/`. A non-public record must not be committed to a public
repository.
"""

README = """# Open Learning Network node

A node of the Open Learning Network: a static, review-gated knowledge library with optional
federation between independently governed nodes.

This is a blank template. It contains the reusable software, schemas, tests, workflows and
documentation from a working node, with that node's knowledge removed.

## Start

Python 3.9+; from the repository root:

```sh
python3 -m unittest discover -s tests -b
python3 scripts/oln.py doctor
python3 scripts/oln.py build
python3 -m http.server 8000 --directory site
```

## Make it yours

1. Edit `config/node.json`: id, name, description, base_url, repository.
2. Add topics to `config/topics.json` and events to `config/events.json`.
3. Add sources you want to monitor to `config/sources.json`.
4. Replace `governance/GOVERNANCE.md` with your community's rules.
5. Choose licences. Software is AGPL-3.0-only in the template; content is set to
   CC-BY-SA-4.0 as a starting point. Change both if they do not suit you.
6. Capture something: `python3 scripts/oln.py capture <url>` writes a private draft by
   default; `--public` writes a pending record instead.

## Learn the workflow

- `AGENTS.md` and `docs/ENGAGE.md` — how people and AI tools should engage.


- `docs/WORKFLOW.md` — private drafts, promotion, review.
- `docs/FEDERATION.md` — peer bundles, import as proposal, annotations and reconciliation.
- `docs/CHARTER.md`, `docs/PRINCIPLES.md` — what the project is for and what it forbids.
- `examples/` — synthetic fixtures, not knowledge.

## Updating the software

This node carries `release.json`: its software version and a hash per shared file. To take a
newer release:

```sh
python3 scripts/oln.py software-status
python3 scripts/oln.py software-update --from ../path-to-release          # dry run
python3 scripts/oln.py software-update --from ../path-to-release --apply
```

Only shared software is written; knowledge, configuration, governance and reports are
protected, and replaced files are backed up under `local/backup/`.

## Limits

No discovery, no authentication, no AI, no hosting beyond static files and a scheduled
workflow. See the source repository's `docs/STATUS.md` for what is actually implemented
there.
"""


def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def export_template(root, out, force=False):
    root, out = Path(root).resolve(), Path(out).resolve()
    if out == root or root in out.parents:
        raise ValueError('refusing to export a template inside the node itself')
    if out.exists() and any(out.iterdir()) and not force:
        raise ValueError(f'{out} is not empty; pass --force to write into it')

    copied = []
    for name in COPY_DIRS:
        source = root / name
        if source.is_dir():
            shutil.copytree(source, out / name,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            copied.append(name)
    for name in COPY_FILES:
        source = root / name
        if source.is_file():
            (out / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, out / name)
            copied.append(name)
    for name in COPY_DOCS:
        source = root / 'docs' / name
        if source.is_file():
            (out / 'docs').mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, out / 'docs' / name)
            copied.append(f'docs/{name}')
    for name in COPY_WORKFLOWS:
        source = root / '.github/workflows' / name
        if source.is_file():
            (out / '.github/workflows').mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, out / '.github/workflows' / name)
            copied.append(f'.github/workflows/{name}')
    issue = root / '.github/ISSUE_TEMPLATE/resource.yml'
    if issue.is_file():
        (out / '.github/ISSUE_TEMPLATE').mkdir(parents=True, exist_ok=True)
        shutil.copyfile(issue, out / '.github/ISSUE_TEMPLATE/resource.yml')
        copied.append('.github/ISSUE_TEMPLATE/resource.yml')

    generated = []

    def generate(relative, text):
        path = out / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        generated.append(relative)

    generate('README.md', README)
    generate('docs/CHARTER.md',
             '# Charter\n\n'
             'Replace this with your community\'s purpose.\n\n'
             '## What this node is for\n\n'
             '- Discovery, organisation, comparison, reflection, questions, experiments,\n'
             '  evidence, practice, sharing, upstream contributions.\n\n'
             '## What it is not\n\n'
             '- Not a bookmark manager, a scanner, a certifier, or a sales channel.\n\n'
             '## Deployment context\n\n'
             'Describe who this node serves and what it does not cover.\n')
    generate('governance/GOVERNANCE.md', GOVERNANCE)
    generate('docs/adr/README.md',
             '# Decision records\n\n'
             'Record decisions that constrain future work. A short template:\n\n'
             '```md\n# N. Decision title\n\nDate: YYYY-MM-DD\nStatus: accepted\n\n'
             '## Context\n\n## Decision\n\n## Consequences\n```\n')
    generate('knowledge/.gitkeep', '')
    generate('media/.gitkeep', '')

    _write_json(out / 'config/node.json', NODE_CONFIG)
    _write_json(out / 'config/network.json', {'peers': [], 'inherit_upstream_peers': False})
    _write_json(out / 'config/ownership.json', {
        'shared': ['core', 'scripts', 'schemas', 'tests', 'examples', 'docs',
                   '.github/workflows'],
        'node': ['local', 'config', 'knowledge', 'governance', 'media', 'README.md'],
    })
    _write_json(out / 'config/topics.json', {'topics': []})
    _write_json(out / 'config/events.json', {'current': '', 'events': []})
    _write_json(out / 'config/sources.json', [])
    _write_json(out / 'config/import-exclusions.json', {'excluded': []})
    _write_json(out / 'config/link-check-exceptions.json', {'exceptions': []})

    from .sync import write_release
    from .version import read_version
    write_release(out, read_version(root))
    generated.append('release.json')
    generated.extend([
        'config/node.json', 'config/network.json', 'config/ownership.json',
        'config/topics.json', 'config/events.json', 'config/sources.json',
        'config/import-exclusions.json', 'config/link-check-exceptions.json'])

    return {'out': out, 'copied': copied, 'generated': generated}


def report_text(result):
    lines = [f"Template written to {result['out']}",
             f"Copied: {len(result['copied'])} path(s)",
             f"Generated: {len(result['generated'])} file(s)"]
    lines.append('Not copied: knowledge records, events, topic vocabulary, source registry, '
                 'reports, media, local drafts, this node\'s decision records.')
    lines.append('Next: edit config/node.json, replace governance, choose licences, then run '
                 'the tests and build.')
    return '\n'.join(lines)
