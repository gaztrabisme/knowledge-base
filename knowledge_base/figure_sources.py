"""Read original PDF pages and EPUB spine resources without altering them.

EPUB offsets count Unicode code points in BeautifulSoup.get_text(), with script
and style nodes removed. No whitespace/Unicode normalization or fuzzy matching.
"""
import hashlib
import posixpath
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


def file_hash(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def epub_path(parent, href):
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        raise ValueError('external EPUB resource')
    path = posixpath.normpath(posixpath.join(posixpath.dirname(parent), unquote(parsed.path)))
    if path.startswith(('../', '/')) or path == '..':
        raise ValueError('EPUB resource escapes archive')
    return path


def asset_locator(path):
    """Exact fallback when an asset cannot be opened or its units enumerated."""
    return dict(kind='asset-bytes', start_offset=0, end_offset=Path(path).stat().st_size)


def source_error(on_error, locator, stage, error):
    # A budget exception must never become a successful partial extraction.
    if on_error is None or isinstance(error, TimeoutError):
        raise error
    on_error(locator, stage, error)


def epub_spine(path, *, on_error=None):
    from bs4 import BeautifulSoup
    with zipfile.ZipFile(path) as archive:
        container = ET.fromstring(archive.read('META-INF/container.xml'))
        opf = next(n.attrib['full-path'] for n in container.iter()
                   if n.tag.endswith('rootfile') and n.attrib.get('full-path'))
        package = ET.fromstring(archive.read(opf))
        items = {n.attrib['id']: n.attrib.get('href') for n in package.iter()
                 if n.tag.endswith('}item') and n.attrib.get('id')}
        refs = [n.attrib.get('idref') for n in package.iter() if n.tag.endswith('}itemref')]
        for order, ref in enumerate(refs):
            locator = dict(kind='epub-resource', resource=opf, reading_order=order,
                           start_offset=0, end_offset=0)
            stage = 'epub-spine'
            try:
                href = items[ref]
                if not href:
                    raise ValueError('EPUB spine item lacks a resource')
                resource = epub_path(opf, href)
                locator['resource'] = resource
                stage = 'epub-resource-read'
                raw = archive.read(resource)
                stage = 'epub-resource-parse'
                soup = BeautifulSoup(raw, 'html.parser')
                for node in soup(['script', 'style']):
                    node.decompose()
                text = soup.get_text()
            except Exception as error:
                source_error(on_error, locator, stage, error)
                continue
            yield order, resource, soup, text


def pdf_locator(page, number, rectangle=None):
    # get_text/drawings use unrotated coordinates; keep that same coordinate frame.
    box = page.cropbox
    return dict(kind='pdf-page', page=number, page_label=page.get_label() or None,
                width=box.width, height=box.height, rotation=page.rotation,
                coordinate_system='top-left-points', rectangle=rectangle)


def original_units(path, *, on_error=None):
    path = Path(path)
    if path.suffix.lower() == '.pdf':
        import pymupdf
        stage = 'pdf-open'
        try:
            with pymupdf.open(path) as document:
                stage = 'pdf-pages'
                for number in range(1, len(document) + 1):
                    locator = dict(kind='pdf-page-ref', page=number)
                    try:
                        page = document[number - 1]
                        locator = pdf_locator(page, number)
                        text = page.get_text('text', sort=True)
                    except Exception as error:
                        source_error(on_error, locator, 'pdf-text', error)
                        continue
                    yield locator, text
        except Exception as error:
            source_error(on_error, asset_locator(path), stage, error)
    elif path.suffix.lower() == '.epub':
        try:
            for order, resource, _, text in epub_spine(path, on_error=on_error):
                yield dict(kind='epub-resource', resource=resource, reading_order=order,
                           start_offset=0, end_offset=len(text)), text
        except Exception as error:
            source_error(on_error, asset_locator(path), 'epub-open', error)


def exact_match(text, units):
    """Unique byte-for-byte text occurrence across every original unit."""
    if not text:
        return None
    found = None
    for locator, content in units:
        start = content.find(text)
        if start < 0:
            continue
        if found is not None or content.find(text, start + 1) >= 0:
            return None
        found = dict(locator)
        if locator['kind'] == 'epub-resource':
            found.update(start_offset=start, end_offset=start + len(text))
    return found
