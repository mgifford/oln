"""Image helpers for screenshots attached to records.

No image library: dimensions are read from the file header so the generated markup can
carry width and height, which stops the page jumping while an image loads.

Metadata is removed before an image enters the repository, because a phone photo can carry
its location, device and capture time, and git keeps whatever is committed.
"""
import re
from pathlib import Path

PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
# JPEG segments and PNG chunks that describe the camera, place, author or editing history
# rather than the pixels.
JPEG_METADATA = {0xE1: 'EXIF/XMP', 0xED: 'IPTC', 0xFE: 'comment'}
PNG_METADATA = {b'eXIf', b'tEXt', b'iTXt', b'zTXt', b'tIME'}
ROTATED = ('it is rotated by its EXIF orientation, so removing the metadata would turn it '
           'sideways; rotate it and save a copy without metadata, then attach that')


def _tiff_orientation(tiff):
    """Orientation tag (0x0112) from an EXIF TIFF block, or None."""
    order = {b'II': 'little', b'MM': 'big'}.get(tiff[:2])
    if order is None:
        return None
    offset = int.from_bytes(tiff[4:8], order)
    count = int.from_bytes(tiff[offset:offset + 2], order)
    tag = (0x0112).to_bytes(2, order)
    for entry in range(offset + 2, offset + 2 + 12 * count, 12):
        if tiff[entry:entry + 2] == tag:
            return int.from_bytes(tiff[entry + 8:entry + 10], order)
    return None


def _strip_jpeg(data):
    out, removed, index = bytearray(data[:2]), set(), 2
    while index + 4 <= len(data) and data[index] == 0xFF:
        marker = data[index + 1]
        if marker == 0xFF:  # fill byte before a marker
            out.append(0xFF)
            index += 1
            continue
        if marker == 0xDA:  # start of scan: everything after is image data
            break
        end = index + 2 + int.from_bytes(data[index + 2:index + 4], 'big')
        if marker in JPEG_METADATA:
            payload = data[index + 4:end]
            if payload.startswith(b'Exif\x00\x00') and \
                    _tiff_orientation(payload[6:]) not in (None, 1):
                raise ValueError(ROTATED)
            removed.add(JPEG_METADATA[marker])
        else:
            out += data[index:end]
        index = end
    out += data[index:]
    return bytes(out), sorted(removed)


def _strip_png(data):
    out, removed, index = bytearray(data[:8]), set(), 8
    while index + 8 <= len(data):
        kind = data[index + 4:index + 8]
        end = index + 12 + int.from_bytes(data[index:index + 4], 'big')
        if kind in PNG_METADATA:
            if kind == b'eXIf' and _tiff_orientation(data[index + 8:end - 4]) not in (None, 1):
                raise ValueError(ROTATED)
            removed.add(kind.decode('ascii'))
        else:
            out += data[index:end]
        index = end
    out += data[index:]
    return bytes(out), sorted(removed)


def _webp_has_metadata(data):
    index = 12
    while index + 8 <= len(data):
        if data[index:index + 4] in (b'EXIF', b'XMP '):
            return True
        size = int.from_bytes(data[index + 4:index + 8], 'little')
        index += 8 + size + (size % 2)
    return False


def strip_metadata(data):
    """Return (image bytes without metadata, names of what was removed).

    JPEG and PNG are cleaned. Raises ValueError when cleaning would change how the image
    looks (an EXIF rotation) or is not supported here (a WebP carrying EXIF or XMP).
    GIF is returned unchanged; it rarely carries camera or location data.
    """
    if data[:2] == b'\xff\xd8':
        return _strip_jpeg(data)
    if data[:8] == PNG_SIGNATURE:
        return _strip_png(data)
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP' and _webp_has_metadata(data):
        raise ValueError('it is a WebP image with EXIF or XMP metadata; export it again '
                         'without metadata, or as PNG or JPEG, then attach that')
    return data, []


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
