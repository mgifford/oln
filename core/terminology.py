"""Terminology for writing about Indigenous peoples.

Guidance, not terminology policing: a source's own title is quoted as it is, while this node's
summaries and positions use its own wording. These checks flag text for a person to look at.

The default in this node's own voice is "Indigenous". Specific names are better than any
collective term: the Nation, community or people concerned.
"""
import re

# term -> guidance shown to the reviewer
TERMS = {
    'eskimo': 'avoid; use Inuit, and Inuktut or Inuktitut for the language',
    'eskimoan': 'avoid; use Inuit',
    'indian': 'use Indigenous or the specific Nation; keep only inside an official name '
              '(for example Indian Health Service) or where a community uses it',
    'tribal': 'acceptable for US Tribal Nations as legal or political entities '
              '(Tribal sovereignty, self-determination); otherwise use Indigenous',
    'aboriginal': 'prefer Indigenous; the term is legal in Canada but not a general descriptor',
}

PATTERNS = {term: re.compile(rf'\b{re.escape(term)}\b', re.IGNORECASE) for term in TERMS}


def term_hits(text):
    """Return [(term, guidance)] for terms worth a reviewer's attention."""
    if not isinstance(text, str) or not text:
        return []
    found = []
    for term, pattern in PATTERNS.items():
        if pattern.search(text):
            found.append((term, TERMS[term]))
    return found


def describe_hits(hits):
    return '; '.join(f"{term!r}: {guidance}" for term, guidance in hits)
