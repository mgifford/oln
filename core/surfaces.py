"""Coverage report for typed sources.

A source with a `role` is a surface of the project itself: its own repository, an API, an MCP
server, data, documentation or a published skill collection. This module only reports what the
records already say. It infers nothing and fetches nothing.

The report is deliberately blunt about gaps: a project with no `repository` role, a skill
record with no `skills` role. A gap is a review task, not a defect.
"""
from .model import SOURCE_ROLES

SHORT = {'repository': 'repo', 'documentation': 'docs'}


def record_roles(record):
    """Roles a record's sources carry, each with the sources that carry it."""
    roles = {role: [] for role in SOURCE_ROLES}
    for source in record.get('sources') or []:
        if not isinstance(source, dict):
            continue
        role = source.get('role')
        if role in roles:
            roles[role].append(source)
    return roles


def coverage(rows):
    """One entry per record, with which surfaces it names and what is missing."""
    entries = []
    for record in rows:
        roles = record_roles(record)
        present = [role for role in SOURCE_ROLES if roles[role]]
        entry = {
            'id': record.get('id', ''),
            'title': record.get('title', ''),
            'type': record.get('type', ''),
            'roles': present,
            'counts': {role: len(roles[role]) for role in present},
        }
        missing = []
        if record.get('type') == 'project' and not roles['repository']:
            missing.append('repository')
        if record.get('type') == 'skill' and not roles['skills']:
            missing.append('skills')
        entry['missing'] = missing
        entries.append(entry)
    return entries


def summary(entries):
    totals = {role: 0 for role in SOURCE_ROLES}
    for entry in entries:
        for role in entry['roles']:
            totals[role] += entry['counts'][role]
    return {
        'records': len(entries),
        'with_surface': sum(1 for entry in entries if entry['roles']),
        'without_surface': sum(1 for entry in entries if not entry['roles']),
        'role_totals': totals,
        'gaps': sum(1 for entry in entries if entry['missing']),
    }


def render(entries):
    """A plain table, one row per record that names a surface or has a gap."""
    lines = []
    header = (f'{"record":44} {"type":9} ' + ' '.join(f'{SHORT.get(r, r):5}'
                                                      for r in SOURCE_ROLES))
    lines.append(header)
    rows = [entry for entry in entries if entry['roles'] or entry['missing']]
    for entry in rows:
        marks = [('yes' if role in entry['roles'] else '-').ljust(5) for role in SOURCE_ROLES]
        line = f'{entry["id"][:44]:44} {entry["type"][:9]:9} ' + ' '.join(marks)
        if entry['missing']:
            line += '   missing: ' + ', '.join(entry['missing'])
        lines.append(line)
    if not rows:
        lines.append('(no record names a role yet)')
    return '\n'.join(lines)
