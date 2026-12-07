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


def _inline_markdown(text):
    """Inline code, bold and http(s) links in already-escaped text."""
    import html
    parts = []
    for token in re.split(r'(`[^`]+`)', html.escape(text, quote=False)):
        if len(token) >= 2 and token.startswith('`') and token.endswith('`'):
            parts.append(f'<code>{token[1:-1]}</code>')
            continue
        token = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', token)
        token = re.sub(
            r'\[([^\]]+)\]\((https?://[^)\s]+)\)',
            lambda m: f'<a href="{m.group(2).replace(chr(34), "&quot;")}">{m.group(1)}</a>',
            token)
        parts.append(token)
    return ''.join(parts)


def markdown_to_html(text):
    """A small Markdown renderer for documentation pages.

    Supports the subset this repository writes: headings, paragraphs, dash lists,
    inline code, bold and http(s) links. The leading ``#`` title is dropped because
    the page template supplies its own ``h1``.
    """
    lines = str(text).replace('\r\n', '\n').replace('\r', '\n').split('\n')
    blocks, current = [], []
    for line in lines:
        if line.strip():
            current.append(line)
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)

    rendered = []
    for block in blocks:
        first = block[0].strip()
        if first.startswith('#'):
            level = len(first) - len(first.lstrip('#'))
            if level == 1:
                continue
            title = _inline_markdown(first[level:].strip())
            rendered.append(f'<h{min(level, 4)}>{title}</h{min(level, 4)}>')
        elif first.startswith('- '):
            items = []
            for line in block:
                if line.lstrip().startswith('- '):
                    items.append(line.lstrip()[2:].strip())
                elif items:
                    items[-1] += ' ' + line.strip()
            rendered.append('<ul>' + ''.join(
                f'<li>{_inline_markdown(item)}</li>' for item in items) + '</ul>')
        else:
            paragraph = ' '.join(line.strip() for line in block)
            rendered.append(f'<p>{_inline_markdown(paragraph)}</p>')
    return '\n'.join(rendered)
