"""Event provenance.

Ideas arrive at conferences, workshops and calls. A record can name the event it came from,
so "where did this come from?" is answerable later without relying on memory. The registry
is node-owned configuration, not shared software.
"""
import json
from pathlib import Path

EVENTS_PATH = 'config/events.json'


def load_events(root):
    path = Path(root) / EVENTS_PATH
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    return {event['id']: event for event in data.get('events', [])}


def current_event(root):
    path = Path(root) / EVENTS_PATH
    if not path.exists():
        return ''
    return json.loads(path.read_text(encoding='utf-8')).get('current', '')


def set_current(root, event_id):
    path = Path(root) / EVENTS_PATH
    data = json.loads(path.read_text(encoding='utf-8'))
    if event_id not in {event['id'] for event in data.get('events', [])}:
        raise ValueError(f'{event_id!r} is not in {EVENTS_PATH}')
    data['current'] = event_id
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return data['current']


def set_summary(root, event_id, record_id):
    path = Path(root) / EVENTS_PATH
    data = json.loads(path.read_text(encoding='utf-8'))
    for event in data.get('events', []):
        if event['id'] == event_id:
            event['summary_record'] = record_id
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n',
                            encoding='utf-8')
            return record_id
    raise ValueError(f'{event_id!r} is not in {EVENTS_PATH}')


def describe(event):
    start, end = event.get('start', ''), event.get('end', '')
    when = start if start == end else f'{start} to {end}'
    where = event.get('location', '')
    return ', '.join(part for part in (when, where) if part)
