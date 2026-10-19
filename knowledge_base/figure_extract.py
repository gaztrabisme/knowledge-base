"""CPU-only occurrence extraction, adapted from M2; see NOTICE.P5F.

Heuristic candidates, not a complete figure census. Bad figures retain their
original locators and failure details, with no pixels. Parser/native-library
exceptions are local; budget and database failures remain fatal.
"""
import io
import re
import sqlite3
import warnings
import zipfile

from .figure_sources import asset_locator, epub_path, epub_spine, pdf_locator


def failure_details(stage, error):
    if isinstance(error, (TimeoutError, sqlite3.Error)):
        raise error
    from PIL import Image
    reason = stage
    if isinstance(error, (Image.DecompressionBombError, Image.DecompressionBombWarning)):
        reason = 'pillow-decompression-limit'
    elif 'MAX_TEXT_CHUNK' in str(error) or 'Too much memory used in text chunks' in str(error):
        reason = 'pillow-text-limit'
    return dict(reason=reason, stage=stage, error_type=type(error).__name__, message=str(error))


def failed_candidate(locator, stage, error):
    return dict(locator=locator, bytes=None, format='png', caption='',
                caption_status='not found', nearby=[], failure=failure_details(stage, error))


def checked_png(raw):
    """Force lazy PNG decoding before any blob is published. Limits stay intact."""
    from PIL import Image
    with warnings.catch_warnings():
        warnings.simplefilter('error', Image.DecompressionBombWarning)
        with Image.open(io.BytesIO(raw)) as image:
            if image.format != 'PNG':
                raise ValueError('derivative is not PNG')
            image.load()
    return raw


def extract_pdf(path):
    import pymupdf as fitz
    stage = 'pdf-open'
    try:
        with fitz.open(path) as doc:
            stage = 'pdf-pages'
            for number in range(1, len(doc) + 1):
                locator = dict(kind='pdf-page-ref', page=number)
                try:
                    page = doc[number - 1]
                    locator = pdf_locator(page, number)
                    yield from _pdf_page(doc, page, number)
                except Exception as error:
                    yield failed_candidate(locator, 'pdf-page-extract', error)
    except Exception as error:
        yield failed_candidate(asset_locator(path), stage, error)


def _pdf_page(doc, page, number):
    import pymupdf as fitz
    rotation = page.rotation
    page.set_rotation(0)  # in-memory only; the original is never saved

    def locate(rect=None):
        locator = pdf_locator(page, number, list(rect) if rect is not None else None)
        locator['rotation'] = rotation
        return locator

    try:
        blocks = [b for b in page.get_text('blocks', sort=True) if b[6] == 0]
    except Exception as error:
        yield failed_candidate(locate(), 'pdf-text-blocks', error)
        blocks = []
    captions = [b for b in blocks if re.match(r'^(?:Figure|Fig\.)\s+\d+[.\-]\d+', b[4].strip(), re.I)]
    used = []
    page_rows = []

    def region(rect, pixels=None, caption=None, failure=None, stage='pdf-vector-render'):
        rect = fitz.Rect(rect) & page.rect
        if rect.width < 45 or rect.height < 35:
            return None
        choices = [c for c in captions if 0 <= c[1] - rect.y1 < 100
                   and min(c[2], rect.x1) > max(c[0], rect.x0)]
        if caption is not None:
            choices = [caption]
        status = 'linked' if len(choices) == 1 else 'ambiguous' if choices else 'not found'
        row = dict(locator=locate(rect), bytes=None, format='png', caption_status=status,
                   caption=choices[0][4].strip() if len(choices) == 1 else '',
                   nearby=[dict(locator=locate(b[:4]), text=b[4]) for b in blocks
                           if b[3] >= rect.y0 - 100 and b[1] <= rect.y1 + 150])
        used.append(rect)
        if failure:
            row['failure'] = failure
            return row
        try:
            if pixels is None:
                pixels = page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=rect, alpha=False).tobytes('png')
            stage = 'png-decode'
            row['bytes'] = checked_png(pixels)
        except Exception as error:
            row['failure'] = failure_details(stage, error)
        return row

    try:
        images = page.get_images(full=True)
    except Exception as error:
        yield failed_candidate(locate(), 'pdf-images', error)
        images = []
    seen = set()
    for image in images:
        xref, mask, width, height = image[:4]
        if xref in seen or min(width, height) < 80:
            continue
        seen.add(xref)
        try:
            rects = page.get_image_rects(xref)
        except Exception as error:
            yield failed_candidate(dict(kind='pdf-image-ref', page=number, image_xref=xref), 'pdf-image-rects', error)
            continue
        pixels = failure = None
        stage = 'pdf-raster-decode'
        try:
            pix = fitz.Pixmap(doc, xref)
            if mask:
                stage = 'pdf-mask-combine'
                pix = fitz.Pixmap(pix, fitz.Pixmap(doc, mask))
            stage = 'pdf-colorspace'
            if pix.colorspace is None:
                raise ValueError('image pixmap has no colorspace')
            if pix.n - pix.alpha > 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            stage = 'pdf-png-encode'
            pixels = pix.tobytes('png')
        except Exception as error:
            failure = failure_details(stage, error)
        for rect in rects:
            try:
                row = region(rect, pixels, failure=failure)
            except Exception as error:
                row = failed_candidate(locate(rect), 'pdf-raster-region', error)
            if row:
                page_rows.append(row)
    try:
        drawings = page.get_drawings() if captions else []
    except Exception as error:
        yield failed_candidate(locate(), 'pdf-drawings', error)
        drawings = []
    for caption in captions:
        rect = None
        try:
            cy = caption[1]
            eligible = [fitz.Rect(d['rect']) for d in drawings
                        if cy - 280 <= d['rect'].y1 <= cy + 2 and d['rect'].y0 >= cy - 360
                        and d['rect'].width > 2 and d['rect'].height > 2]
            if not eligible:
                continue
            rect = eligible[0]
            for other in eligible[1:]:
                rect |= other
            if any((rect & other).get_area() / max(1, rect.get_area()) > .5 for other in used):
                continue
            rect = fitz.Rect(rect.x0 - 12, rect.y0 - 12, rect.x1 + 12, min(cy - 2, rect.y1 + 12))
            row = region(rect, caption=caption)
        except Exception as error:
            row = failed_candidate(locate(rect), 'pdf-vector-region', error)
        if row:
            page_rows.append(row)
    # Failed raster occurrences must not vanish into a successful composite.
    groups = {}
    for index, row in enumerate(page_rows):
        key = ('caption', row['caption']) if row['caption_status'] == 'linked' and not row.get('failure') else ('region', index)
        groups.setdefault(key, []).append(row)
    for parts in groups.values():
        if len(parts) == 1:
            yield parts[0]
            continue
        rect = fitz.Rect(parts[0]['locator']['rectangle'])
        try:
            for part in parts[1:]:
                rect |= fitz.Rect(part['locator']['rectangle'])
            caption = next(c for c in captions if c[4].strip() == parts[0]['caption'])
            rect.y1 = min(rect.y1, caption[1] - 2)
            combined = region(rect, caption=caption, stage='pdf-composite-render')
            if combined:
                yield combined
        except Exception as error:
            yield failed_candidate(locate(rect), 'pdf-composite-region', error)


def _svg_pixels(raw, set_stage):
    import pymupdf
    from xml.etree import ElementTree as ET
    set_stage('svg-parse')
    tree = ET.fromstring(raw)
    set_stage('svg-policy')
    for node in tree.iter():
        for key, value in node.attrib.items():
            if key.endswith('href') and not value.startswith(('#', 'data:')):
                raise ValueError('SVG references an external resource')
        for value in [node.text or '', *node.attrib.values()]:
            targets = re.findall(r'url\s*\(([^)]*)\)', value, re.I)
            if re.search(r'@import', value, re.I) or any(not t.strip().strip('\'"').startswith(('#', 'data:')) for t in targets):
                raise ValueError('SVG CSS references an external resource')
    set_stage('svg-render')
    with pymupdf.open(stream=raw, filetype='svg') as svg:
        return svg[0].get_pixmap(alpha=True).tobytes('png')


def extract_epub(path):
    from PIL import Image
    errors = []
    def on_error(locator, stage, error):
        errors.append(failed_candidate(locator, stage, error))
    stage = 'epub-open'
    try:
        with zipfile.ZipFile(path) as archive:
            for order, resource, soup, text in epub_spine(path, on_error=on_error):
                yield from errors
                errors.clear()
                for index, image in enumerate(soup.find_all(['img', 'image'])):
                    locator = dict(kind='epub-image', resource=None, parent_resource=resource,
                                   reading_order=order, occurrence=index)
                    row = dict(locator=locator, bytes=None, format='png', caption_status='not found', caption='', nearby=[])
                    stage = 'epub-image-locator'
                    def set_stage(value):
                        nonlocal stage
                        stage = value
                    try:
                        href = image.get('src') or image.get('xlink:href') or image.get('href')
                        if not href:
                            raise ValueError('EPUB image lacks a resource')
                        asset = epub_path(resource, href)
                        locator['resource'] = asset
                        container = image.find_parent('figure')
                        captions = container.find_all('figcaption') if container else []
                        row.update(caption_status='linked' if len(captions) == 1 else 'ambiguous' if captions else 'not found',
                                   caption=captions[0].get_text() if len(captions) == 1 else '',
                                   nearby=[dict(locator=dict(kind='epub-resource', resource=resource, reading_order=order,
                                                             start_offset=0, end_offset=len(text)), text=text)])
                        stage = 'epub-image-read'
                        raw = archive.read(asset)
                        if asset.lower().endswith('.svg'):
                            raw = _svg_pixels(raw, set_stage)
                        output = io.BytesIO()
                        stage = 'image-decode'
                        with warnings.catch_warnings():
                            warnings.simplefilter('error', Image.DecompressionBombWarning)
                            with Image.open(io.BytesIO(raw)) as img:
                                img.load()
                                converted = img.convert('RGBA')
                            with converted:
                                stage = 'png-encode'
                                converted.save(output, format='PNG')
                        stage = 'png-decode'
                        row['bytes'] = checked_png(output.getvalue())
                    except Exception as error:
                        row['failure'] = failure_details(stage, error)
                    yield row
                stage = 'epub-open'
            yield from errors
    except Exception as error:
        yield failed_candidate(asset_locator(path), stage, error)
