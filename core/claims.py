"""A claim-level index over the approved public export.

A claim is addressed as `oln:<node>:claim:<record>:<claim-id>`: the node, the parent record and
the claim's local id. The local id alone is not enough to cite a claim across nodes, and the
record alone cannot name one.

The index is derived, never authored. It reads the same public records the site and the MCP
servers read, and it records evidence review status as it finds it. A claim does **not** inherit
the parent record's `verification`: an approved record can hold an unsupported claim, and the
index says so.
"""
import re

SCHEMA_VERSION = 1

STANCES = ('supports', 'challenges', 'informs')

STOPWORDS = frozenset('''a an and are as at be been but by can could do does for from how in
into is it its of on or should that the their them then there these this to was were what when
where which who why will with would about each other between over under'''.split())


def claim_id(node, record_id, local_id):
    return f'oln:{node}:claim:{record_id}:{local_id}'


def claim_url(base_url, record_id, local_id):
    base = (base_url or '').rstrip('/')
    path = f'{base}/records/{record_id}/' if base else f'records/{record_id}/'
    return f'{path}#claim-{local_id}'


def _evidence(item):
    return {
        'url': item.get('url'),
        'type': item.get('type'),
        'stance': item.get('stance') or 'informs',
        'summary': item.get('summary'),
        'limitations': item.get('limitations'),
        'revision': item.get('revision'),
        'review_status': item.get('review_status'),
        'visibility': item.get('visibility'),
    }


def build_claims(node, records, base_url='', snapshot=None):
    """One entry per claim in the public export, with its own evidence and review status."""
    claims = []
    for record in records:
        rid = record.get('id')
        if not rid:
            continue
        by_claim = {}
        for item in record.get('evidence') or []:
            if isinstance(item, dict) and item.get('claim'):
                by_claim.setdefault(item['claim'], []).append(_evidence(item))
        for claim in record.get('claims') or []:
            local = claim.get('id')
            if not local:
                continue
            evidence = by_claim.get(local, [])
            claims.append({
                'id': claim_id(node, rid, local),
                'claim': local,
                'record': rid,
                'text': claim.get('text', ''),
                'url': claim_url(base_url, rid, local),
                'record_url': (f'{base_url.rstrip("/")}/records/{rid}/' if base_url
                               else f'records/{rid}/'),
                # Never the record's verification: a claim's support is its own evidence.
                'verification': None,
                'record_verification': record.get('verification'),
                'record_review_status': record.get('review_status'),
                'evidence': evidence,
                'evidence_counts': {stance: sum(1 for item in evidence
                                                if item['stance'] == stance)
                                    for stance in STANCES},
                'has_public_evidence': bool(evidence),
                'reconciliation': claim.get('reconciliation'),
                'snapshot': snapshot,
            })
    record_level = {}
    for record in records:
        entries = [_evidence(item) for item in record.get('evidence') or []
                   if isinstance(item, dict) and not item.get('claim')]
        if entries:
            record_level[record['id']] = entries
    return {
        'schema_version': SCHEMA_VERSION,
        'node': node,
        'snapshot_id': snapshot,
        'claim_count': len(claims),
        'claims': claims,
        'record_level_evidence': record_level,
    }


def terms(query):
    found = []
    for word in re.findall(r'[a-z0-9]+', (query or '').lower()):
        if word in STOPWORDS:
            continue
        if len(word) > 4 and word.endswith('s') and not word.endswith('ss'):
            word = word[:-1]
        found.append(word)
    return found


def search(claims_index, query, limit=10):
    """Deterministic claim search: claim text first, then evidence summaries.

    A term in the claim text scores 2, a term in an evidence summary scores 1. Ties break on the
    claim id, so the same query always returns the same order.
    """
    wanted = terms(query)
    if not wanted:
        return []
    hits = []
    for entry in claims_index.get('claims') or []:
        text = (entry.get('text') or '').lower()
        evidence_text = ' '.join((item.get('summary') or '').lower()
                                 for item in entry.get('evidence') or [])
        text_score = sum(2 for term in wanted if term in text)
        evidence_score = sum(1 for term in wanted if term in evidence_text)
        if not text_score and not evidence_score:
            continue
        hits.append((text_score + evidence_score, text_score, entry['id'], entry))
    hits.sort(key=lambda item: (-item[0], -item[1], item[2]))
    return [entry for _, _, _, entry in hits[:max(0, limit)]]


def by_id(claims_index, identifier):
    for entry in claims_index.get('claims') or []:
        if entry['id'] == identifier:
            return entry
    # Accept `<record>:<claim>` and a bare local claim id when unambiguous.
    matches = [entry for entry in claims_index.get('claims') or []
               if identifier in (f"{entry['record']}:{entry['claim']}", entry['claim'])]
    return matches[0] if len(matches) == 1 else None
