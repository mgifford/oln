"""Image helpers for screenshots attached to records.

No image library: dimensions are read from the file header so the generated markup can
carry width and height, which stops the page jumping while an image loads.
"""
import re
from pathlib import Path


def safe_name(text, limit=40):
    value = re.sub(r'[^a-z0-9]+', '-', str(text).lower()).strip('-')
    return value[:limit].rstrip('-') or 'image'


def image_size(path):
    """Return (width, height) or (None, None) when the format is not recognised."""
    try:
        data = Path(path).read_bytes()[:65536]
    except OSError:
        return None, None

    if data[:8] == b'\x89PNG\r\n\x1a\n' and len(data) >= 24:
        return (int.from_bytes(data[16:20], 'big'),
                int.from_bytes(data[20:24], 'big'))

    if data[:6] in (b'GIF87a', b'GIF89a') and len(data) >= 10:
        return (int.from_bytes(data[6:8], 'little'),
                int.from_bytes(data[8:10], 'little'))

    if data[:2] == b'\xff\xd8':
        index = 2
        while index < len(data) - 9:
            if data[index] != 0xFF:
                index += 1
                continue
            marker = data[index + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                          0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                height = int.from_bytes(data[index + 5:index + 7], 'big')
                width = int.from_bytes(data[index + 7:index + 9], 'big')
                return width, height
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                index += 2
                continue
            length = int.from_bytes(data[index + 2:index + 4], 'big')
            index += 2 + length
        return None, None

    if data[:4] == b'RIFF' and data[8:12] == b'WEBP' and len(data) >= 30:
        if data[12:16] == b'VP8X':
            width = int.from_bytes(data[24:27], 'little') + 1
            height = int.from_bytes(data[27:30], 'little') + 1
            return width, height
        if data[12:16] == b'VP8 ' and len(data) >= 30:
            width = int.from_bytes(data[26:28], 'little') & 0x3FFF
            height = int.from_bytes(data[28:30], 'little') & 0x3FFF
            return width, height
        if data[12:16] == b'VP8L' and len(data) >= 25:
            bits = int.from_bytes(data[21:25], 'little')
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1

    return None, None
