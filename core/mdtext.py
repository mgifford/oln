"""Markdown primitives for generated documents.

Generated Markdown is read by people and by tools, so text from a record is escaped
rather than trusted. Kept separate from build so the skill sheets can use the same
escaping without importing the whole static site builder.
"""
import re


def md_escape(value):
    """Escape text that is inserted into a generated Markdown document."""
    text = str(value).replace('\\', '\\\\')
    for character in '`*_{}[]<>#|!':
        text = text.replace(character, '\\' + character)
    # A marker that ends the text ("+", "1.") still opens an empty list, so "$" counts.
    text = re.sub(r'^(\s*)(#{1,6}(?:\s|$)|[-+*>](?:\s|$))', r'\1\\\2', text,
                  flags=re.MULTILINE)
    # A line of only "=" or only "-" makes the line above it a heading, and three
    # "-" (spaces allowed) make a rule. "*" and "_" are escaped above, so "***" is safe.
    text = re.sub(r'^([ \t]*)(?=(?:=+[ \t]*|-[- \t]*)\r?$)', r'\1\\', text, flags=re.MULTILINE)
    # Only punctuation can be escaped, so the backslash goes before "." or ")":
    # "\1. " would show its backslash, "1\. " shows "1. ".
    return re.sub(r'^(\s*\d+)([.)](?:\s|$))', r'\1\\\2', text, flags=re.MULTILINE)


def md_url(url):
    return str(url).replace(' ', '%20').replace('<', '%3C').replace('>', '%3E')


def md_link(label, url):
    return f'[{md_escape(label)}](<{md_url(url)}>)'
