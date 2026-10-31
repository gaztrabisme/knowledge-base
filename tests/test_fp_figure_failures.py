"""Bad originals must produce located failures without losing later occurrences."""
import io
import hashlib
import json
import os
import signal
import sqlite3
import sys
import time
import zipfile
import zlib
from argparse import Namespace
from pathlib import Path

import pymupdf
import pytest
from PIL import Image, PngImagePlugin

from knowledge_base.figure_extract import extract_epub, extract_pdf
from knowledge_base.figure_sources import file_hash

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/fp'))


def png(mode='RGB'):
    output = io.BytesIO()
    Image.new(mode, (100, 100), 'blue').save(output, format='PNG')
    return output.getvalue()


def epub(path, images, members, *, missing_chapter=False):
    with zipfile.ZipFile(path, 'w') as archive:
        archive.writestr('META-INF/container.xml', '<container><rootfile full-path="OPS/book.opf"/></container>')
        archive.writestr('OPS/book.opf', '<package xmlns="urn:opf"><manifest>'
                         '<item id="a" href="a.xhtml"/><item id="b" href="b.xhtml"/>'
                         '</manifest><spine><itemref idref="a"/><itemref idref="b"/></spine></package>')
        if not missing_chapter:
            archive.writestr('OPS/a.xhtml', '<html><body>' + images + '</body></html>')
        archive.writestr('OPS/b.xhtml', '<html><body><img src="good.png"/></body></html>')
        archive.writestr('OPS/good.png', png())
        for name, raw in members.items():
            archive.writestr('OPS/' + name, raw)
    return path


def assert_failed_then_good(rows, reason):
    assert len(rows) == 2
    bad, good = rows
    assert bad['failure']['reason'] == reason
    assert bad['failure']['error_type']
    assert bad['bytes'] is None
    assert good['bytes'].startswith(b'\x89PNG')
    assert not good.get('failure')
    return bad


@pytest.mark.parametrize(('href', 'raw', 'reason'), [
    ('missing.png', None, 'epub-image-read'),
    ('bad.png', b'not an image', 'image-decode'),
    ('bad.png', png()[:45], 'image-decode'),
    ('bad.svg', b'<svg', 'svg-parse'),
    ('bad.svg', b'<svg xmlns="http://www.w3.org/2000/svg"><image href="https://example.org/i.png"/></svg>', 'svg-policy'),
    ('bad.svg', b'<svg xmlns="http://www.w3.org/2000/svg"><style>@import "x.css";</style></svg>', 'svg-policy'),
])
def test_epub_bad_image_retains_exact_node_and_continues(tmp_path, href, raw, reason):
    path = epub(tmp_path/'bad.epub', f'<img src="{href}"/>', {href: raw} if raw is not None else {})
    bad = assert_failed_then_good(list(extract_epub(path)), reason)
    assert bad['locator'] == dict(kind='epub-image', resource='OPS/'+href,
                                  parent_resource='OPS/a.xhtml', reading_order=0, occurrence=0)


def test_epub_pillow_text_limit_is_local_and_run_continues(tmp_path):
    limits = (Image.MAX_IMAGE_PIXELS, PngImagePlugin.MAX_TEXT_CHUNK, PngImagePlugin.MAX_TEXT_MEMORY)
    output = io.BytesIO()
    info = PngImagePlugin.PngInfo()
    info.add_text('large', 'x' * (PngImagePlugin.MAX_TEXT_CHUNK + 1), zip=True)
    Image.new('RGB', (100, 100)).save(output, format='PNG', pnginfo=info)
    path = epub(tmp_path/'text.epub', '<img src="text.png"/>', {'text.png': output.getvalue()})
    assert_failed_then_good(list(extract_epub(path)), 'pillow-text-limit')
    assert limits == (Image.MAX_IMAGE_PIXELS, PngImagePlugin.MAX_TEXT_CHUNK, PngImagePlugin.MAX_TEXT_MEMORY)


@pytest.mark.parametrize('size', [10000, 20000])
def test_epub_pillow_bomb_warning_and_error_are_local(tmp_path, size):
    # A header with huge dimensions trips Pillow before any large allocation.
    import struct
    import zlib
    raw = png()
    header = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)
    raw = raw[:16] + header + struct.pack('>I', zlib.crc32(b'IHDR'+header)) + raw[33:]
    path = epub(tmp_path/'bomb.epub', '<img src="bomb.png"/>', {'bomb.png': raw})
    assert_failed_then_good(list(extract_epub(path)), 'pillow-decompression-limit')


@pytest.mark.parametrize('stage', ['svg-render', 'png-encode', 'png-decode'])
def test_epub_native_and_png_failures_continue(tmp_path, monkeypatch, stage):
    svg = b'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100"/></svg>'
    path = epub(tmp_path/'bad.epub', '<img src="bad.svg"/>' if stage == 'svg-render' else '<img src="bad.png"/>',
                {'bad.svg': svg, 'bad.png': png()})
    if stage == 'svg-render':
        real = pymupdf.Page.get_pixmap
        calls = []
        def render(page, *args, **kwargs):
            calls.append(1)
            if len(calls) == 1:
                raise pymupdf.mupdf.FzErrorArgument('synthetic SVG render failure')
            return real(page, *args, **kwargs)
        monkeypatch.setattr(pymupdf.Page, 'get_pixmap', render)
    else:
        real = Image.Image.save
        calls = []
        def save(image, output, *args, **kwargs):
            calls.append(1)
            if len(calls) == 1:
                if stage == 'png-encode':
                    raise OSError('synthetic PNG encode failure')
                output.write(b'invalid encoded PNG')
                return
            return real(image, output, *args, **kwargs)
        monkeypatch.setattr(Image.Image, 'save', save)
    assert_failed_then_good(list(extract_epub(path)), stage)


def pdf(path, *, mask=False, vector=False, composite=False):
    with pymupdf.open() as doc:
        page = doc.new_page()
        if vector:
            page.draw_rect(pymupdf.Rect(30, 80, 130, 180))
        else:
            page.insert_image(pymupdf.Rect(30, 80, 130, 180), stream=png('RGBA' if mask else 'RGB'))
            if composite:
                page.insert_image(pymupdf.Rect(170, 80, 270, 180), stream=png())
        if vector or composite:
            page.insert_text((30, 230), 'Figure 1.1 Two visual panels in one figure')
        page.set_rotation(90)
        page = doc.new_page()
        page.insert_image(pymupdf.Rect(30, 80, 130, 180), stream=png())
        doc.save(path)
    return path


@pytest.mark.parametrize('stage', ['pdf-raster-decode', 'pdf-mask-combine', 'pdf-png-encode',
                                   'pdf-vector-render', 'pdf-composite-render'])
def test_pdf_native_errors_record_exact_region_and_continue(tmp_path, monkeypatch, stage):
    path = pdf(tmp_path/'bad.pdf', mask=stage == 'pdf-mask-combine',
               vector=stage == 'pdf-vector-render', composite=stage == 'pdf-composite-render')
    if stage in ('pdf-raster-decode', 'pdf-mask-combine'):
        real = pymupdf.Pixmap.__init__
        calls = []
        ready = []
        real_rects = pymupdf.Page.get_image_rects
        def rects(page, *args, **kwargs):
            result = real_rects(page, *args, **kwargs)
            ready.append(1)
            return result
        monkeypatch.setattr(pymupdf.Page, 'get_image_rects', rects)
        def init(pix, *args, **kwargs):
            if stage == 'pdf-raster-decode' and isinstance(args[0], pymupdf.Document) and ready and not calls:
                calls.append(1)
                pix._samples_mv = None
                raise pymupdf.mupdf.FzErrorArgument('synthetic raster failure')
            if stage == 'pdf-mask-combine' and isinstance(args[0], pymupdf.Pixmap):
                pix._samples_mv = None
                raise pymupdf.mupdf.FzErrorArgument('color and mask pixmaps must be the same size')
            real(pix, *args, **kwargs)
        monkeypatch.setattr(pymupdf.Pixmap, '__init__', init)
    elif stage == 'pdf-png-encode':
        real = pymupdf.Pixmap.tobytes
        calls = []
        def encode(pix, *args, **kwargs):
            calls.append(1)
            if len(calls) == 1:
                raise pymupdf.mupdf.FzErrorArgument('pixmap must be grayscale or rgb to write as png')
            return real(pix, *args, **kwargs)
        monkeypatch.setattr(pymupdf.Pixmap, 'tobytes', encode)
    else:
        real = pymupdf.Page.get_pixmap
        def render(page, *args, **kwargs):
            if page.number == 0:
                raise pymupdf.mupdf.FzErrorArgument('synthetic region failure')
            return real(page, *args, **kwargs)
        monkeypatch.setattr(pymupdf.Page, 'get_pixmap', render)
    rows = list(extract_pdf(path))
    # Raster xrefs are deduplicated by MuPDF across pages; inject only once.
    bad = assert_failed_then_good(rows, stage)
    assert bad['locator']['page'] == 1 and bad['locator']['rotation'] == 90
    expected = [18, 68, 142, 192] if stage == 'pdf-vector-render' else [30, 80, 270 if stage == 'pdf-composite-render' else 130, 180]
    assert bad['locator']['rectangle'] == expected


def test_epub_bad_spine_resource_does_not_hide_next_resource(tmp_path):
    path = epub(tmp_path/'missing.epub', '', {}, missing_chapter=True)
    bad = assert_failed_then_good(list(extract_epub(path)), 'epub-resource-read')
    assert bad['locator']['resource'] == 'OPS/a.xhtml'
    assert bad['locator']['reading_order'] == 0


def test_broken_assets_are_located(tmp_path):
    for suffix, extract in [('.pdf', extract_pdf), ('.epub', extract_epub)]:
        path = tmp_path/('broken'+suffix)
        path.write_bytes(b'broken original')
        rows = list(extract(path))
        assert len(rows) == 1 and rows[0]['bytes'] is None
        assert rows[0]['failure']['reason'] == ('pdf-open' if suffix == '.pdf' else 'epub-open')
        assert rows[0]['locator'] == dict(kind='asset-bytes', start_offset=0, end_offset=15)


@pytest.mark.parametrize('tag', ['<img/>', '<img src="https://example.org/x.png"/>', '<img src="../../x.png"/>'])
def test_epub_invalid_image_address_keeps_exact_parent_and_node(tmp_path, tag):
    path = epub(tmp_path/'address.epub', tag, {})
    bad = assert_failed_then_good(list(extract_epub(path)), 'epub-image-locator')
    assert bad['locator'] == dict(kind='epub-image', resource=None, parent_resource='OPS/a.xhtml',
                                  reading_order=0, occurrence=0)


@pytest.mark.parametrize(('method', 'reason'), [('get_images', 'pdf-images'),
                                              ('get_image_rects', 'pdf-image-rects'),
                                              ('get_drawings', 'pdf-drawings')])
def test_pdf_page_enumeration_failures_continue_to_next_page(tmp_path, monkeypatch, method, reason):
    path = pdf(tmp_path/'page.pdf', vector=method == 'get_drawings')
    real = getattr(pymupdf.Page, method)
    def broken(page, *args, **kwargs):
        if page.number == 0:
            raise pymupdf.mupdf.FzErrorArgument('synthetic enumeration failure')
        return real(page, *args, **kwargs)
    monkeypatch.setattr(pymupdf.Page, method, broken)
    bad = assert_failed_then_good(list(extract_pdf(path)), reason)
    assert bad['locator']['page'] == 1
    if method == 'get_image_rects':
        assert bad['locator']['kind'] == 'pdf-image-ref' and bad['locator']['image_xref'] > 0


def test_pdf_bad_text_blocks_still_extracts_images(tmp_path, monkeypatch):
    path = pdf(tmp_path/'text.pdf')
    real = pymupdf.Page.get_text
    def broken(page, *args, **kwargs):
        if page.number == 0:
            raise pymupdf.mupdf.FzErrorArgument('bad text blocks')
        return real(page, *args, **kwargs)
    monkeypatch.setattr(pymupdf.Page, 'get_text', broken)
    rows = list(extract_pdf(path))
    assert rows[0]['failure']['reason'] == 'pdf-text-blocks'
    assert rows[0]['locator']['page'] == 1 and rows[0]['bytes'] is None
    assert len([r for r in rows if r['bytes']]) == 2


def test_pdf_bad_page_load_retains_page_number_and_later_page(tmp_path, monkeypatch):
    path = pdf(tmp_path/'page.pdf')
    real = pymupdf.Document.load_page
    def broken(doc, number):
        if number == 0:
            raise pymupdf.mupdf.FzErrorArgument('bad page')
        return real(doc, number)
    monkeypatch.setattr(pymupdf.Document, 'load_page', broken)
    bad = assert_failed_then_good(list(extract_pdf(path)), 'pdf-page-extract')
    assert bad['locator'] == dict(kind='pdf-page-ref', page=1)


@pytest.fixture
def build_case(tmp_path, monkeypatch):
    import build_representation as builder
    import trial_packet
    main = tmp_path/'main'
    main.mkdir()
    catalog = tmp_path/'catalog.sqlite'
    with sqlite3.connect(catalog) as old:
        old.execute('CREATE TABLE chunks(source_id)')
    original_catalog = catalog.read_bytes()
    assets = []
    def add(path):
        asset = dict(path=path.name, sha256=file_hash(path), source_id='original:'+path.name,
                     catalog_revision=None, privacy_scope='owner-private')
        assets.append(asset)
        return path
    def connect(*_):
        db = sqlite3.connect(catalog.resolve().as_uri()+'?mode=ro', uri=True)
        db.row_factory = sqlite3.Row
        return db
    monkeypatch.setattr(builder, 'inventory', lambda *_: assets)
    monkeypatch.setattr(builder, 'load', lambda p: [] if Path(p).name == 'registry.json' else json.loads(Path(p).read_text()))
    monkeypatch.setattr(builder, 'connect', connect)
    monkeypatch.setattr(builder, 'data_dir', lambda: tmp_path)
    monkeypatch.setattr(trial_packet, 'validate_frozen', lambda *a, **kw: None)
    monkeypatch.setattr(builder, 'write', lambda *_: None)
    # Operation-level failure injections stay in this process. The timeout
    # integration tests below restore the real spawn supervisor.
    def inline(job, budget):
        builder.extract_source(job, lambda _: None, budget.tick)
    monkeypatch.setattr(builder, 'run_source', inline)
    args = Namespace(generation='synthetic-failures', home=tmp_path/'home', main=main,
                     extract=True, proof_m2=False, max_seconds=14400, activate=False,
                     source_wall_seconds=600, source_cpu_seconds=600, retry_timeouts=False, threads=4)
    yield builder, args, add
    assert catalog.read_bytes() == original_catalog


def timeout_worker(job, progress):
    """Spawn-safe parser fake; the transaction and supervisor are production code."""
    import build_representation as builder
    path = job['main']/job['selected'][0]['path']
    with (job['home']/'attempts.jsonl').open('a') as log:
        log.write(json.dumps(dict(source=path.stem, pid=os.getpid()))+'\n')
    real_extract = builder.extract_pdf
    real_units = builder.original_units
    def stall():
        # A native call need not respond to Python's signal handlers.
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        if path.stem.startswith('spin'):
            while True:
                pass
        time.sleep(60)
    def extract(path):
        if path.stem == 'blocker' and (job['home']/'block').exists():
            raise TimeoutError('injected run-wide interruption')
        for index, candidate in enumerate(real_extract(path)):
            yield candidate
            if job.get('retry_timeout') and (job['home']/'retry-error').exists():
                raise TimeoutError('injected interruption during timeout retry')
            if index == 0 and path.stem.endswith('figures') and not (job['home']/'recover').exists():
                stall()
    def units(path, **kwargs):
        if path.stem.endswith('text') and not (job['home']/'recover').exists():
            stall()
        yield from real_units(path, **kwargs)
    builder.extract_pdf = extract
    builder.original_units = units
    builder.source_worker(job, progress)


def committed_worker(job, progress):
    import build_representation as builder
    builder.source_worker(job, progress)
    if job['selected'][0]['path'] == 'committed.pdf':
        # Simulate a deadline racing with commit; the parent must remove even
        # committed figure, asset and completion rows before recording timeout.
        time.sleep(60)


def progress_worker(job, progress):
    while True:
        progress.send(dict(stage='synthetic-progress'))


def fatal_worker(job, progress):
    progress.send(dict(error=sqlite3.DatabaseError('synthetic storage failure')))
    time.sleep(60)


@pytest.mark.parametrize(('name', 'kind', 'stage'), [
    ('sleep-text', 'wall', 'source-text'),
    ('sleep-figures', 'wall', 'figure-extract'),
    ('spin-figures', 'cpu', 'figure-extract'),
])
@pytest.mark.parametrize('retry', [False, True])
def test_source_timeout_kills_child_rolls_back_continues_and_resumes(build_case, monkeypatch, name, kind, stage, retry):
    import source_process
    from source_process import run_source
    import check_representation as checker
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', run_source)
    monkeypatch.setattr(builder, 'source_worker', timeout_worker)
    samples = []
    real_usage = source_process.process_usage
    def usage(pid):
        cpu, rss = real_usage(pid)
        samples.append(rss)
        return cpu, rss
    monkeypatch.setattr(source_process, 'process_usage', usage)
    args.source_wall_seconds = 5 if kind == 'cpu' else 0.8
    args.source_cpu_seconds = 0.6 if kind == 'cpu' else 5
    slow = pdf(args.main/(name+'.pdf'))
    with pymupdf.open(slow) as doc:
        doc[0].insert_text((30, 70), 'Exact source text.')
        doc.saveIncr()
    add(slow)
    add(pdf(args.main/'healthy.pdf'))
    add(pdf(args.main/'blocker.pdf'))
    # A real frozen chunk maps before the figure stall, then must be replaced
    # with the original locator and an explicit not-found result on timeout.
    from catalog_io import connect
    frozen = args.home.parent/'frozen'
    frozen.mkdir()
    catalog = frozen/'catalog.sqlite'
    text = 'Exact source text.\n'
    legacy = json.dumps(dict(kind='legacy-chunk', chunk_id='slow', parent_id='slow', page_mapping='not found'))
    with sqlite3.connect(catalog) as old:
        old.execute('CREATE TABLE chunks(source_id,chunk_id,locator,content_sha256,text)')
        old.execute('INSERT INTO chunks VALUES (?,?,?,?,?)', ('original:'+slow.name,'slow',legacy,
            hashlib.sha256(text.encode()).hexdigest(),zlib.compress(text.encode())))
    frozen_bytes = catalog.read_bytes()
    monkeypatch.setattr(builder, 'data_dir', lambda: frozen)
    monkeypatch.setattr(builder, 'connect', connect)
    args.home.mkdir()
    (args.home/'block').touch()
    before = time.monotonic()
    # A later source interrupts publication so resume exercises durable rows.
    for _ in range(2):
        with pytest.raises(TimeoutError, match='run-wide interruption'):
            builder.build(args)
        with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
            records = [json.loads(r[0]) for r in db.execute('SELECT record FROM figures')]
            failures = [r for r in records if r.get('failure')]
            assert len(failures) == 1
            failure = failures[0]['failure']
            assert failure['reason'] == 'source-timeout'
            assert failure['stage'] == stage and failure['limit_kind'] == kind
            assert failure['limit_seconds'] == getattr(args, 'source_'+kind+'_seconds')
            assert failure['elapsed_seconds'] > 0 and failure['cpu_seconds'] > 0
            assert failures[0]['source_id'] == 'original:'+slow.name
            checker.validators()['image-record'].validate(failures[0])
            assert failures[0]['blob_path'] is failures[0]['blob_sha256'] is None
            assert failures[0]['occurrence']['image_asset_id'] is None
            assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 2
            assert len(records) == 3  # one timeout plus two later healthy figures
            assert db.execute('SELECT locator,status,reason FROM locators').fetchall() == [(legacy,'not found','source-timeout')]
            assert db.execute('SELECT count(*) FROM nearby WHERE figure_id NOT IN (SELECT figure_id FROM figures)').fetchone()[0] == 0
    attempts = [json.loads(line) for line in (args.home/'attempts.jsonl').read_text().splitlines()]
    assert [a['source'] for a in attempts].count(name) == 1
    assert [a['source'] for a in attempts].count('healthy') == 1
    for attempt in attempts:
        with pytest.raises(ProcessLookupError):
            os.kill(attempt['pid'], 0)
    assert time.monotonic()-before < 15
    (args.home/'recover').touch()
    args.retry_timeouts = retry
    if retry:
        (args.home/'retry-error').touch()
        with pytest.raises(TimeoutError, match='interruption during timeout retry'):
            builder.build(args)
        args.retry_timeouts = False
        with pytest.raises(TimeoutError, match='run-wide interruption'):
            builder.build(args)
        with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
            assert db.execute('SELECT status FROM done WHERE source_id=?',('original:'+slow.name,)).fetchone()[0] == 'source-timeout'
        (args.home/'retry-error').unlink()
        args.retry_timeouts = True
    (args.home/'block').unlink()
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['failure_counts'] == ({} if retry else {'source-timeout': 1})
    assert manifest['counts']['failed_figures'] == (0 if retry else 1)
    assert manifest['counts']['figures_with_pixels'] == (6 if retry else 4)
    attempts = [json.loads(line) for line in (args.home/'attempts.jsonl').read_text().splitlines()]
    assert [a['source'] for a in attempts].count(name) == (3 if retry else 1)
    ledger = json.loads((args.home/(args.generation+'.cpu-time.json')).read_text())
    assert ledger['charged_seconds'] >= failure['cpu_seconds']
    assert ledger['active'] is False
    assert catalog.read_bytes() == frozen_bytes
    assert samples and max(samples) < 6*1024**3


def test_cumulative_cpu_budget_counts_and_kills_live_children(build_case, monkeypatch):
    from source_process import run_source
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', run_source)
    monkeypatch.setattr(builder, 'source_worker', timeout_worker)
    args.max_seconds = 0.6
    args.source_wall_seconds = args.source_cpu_seconds = 5
    add(pdf(args.main/'spin-figures.pdf'))
    add(pdf(args.main/'healthy.pdf'))
    for _ in range(2):
        with pytest.raises(TimeoutError, match='cumulative four-hour CPU budget'):
            builder.build(args)
    ledger = json.loads((args.home/(args.generation+'.cpu-time.json')).read_text())
    assert ledger['charged_seconds'] >= 0.6 and not ledger['active']
    attempts = [json.loads(line) for line in (args.home/'attempts.jsonl').read_text().splitlines()]
    assert [a['source'] for a in attempts] == ['spin-figures']
    with pytest.raises(ProcessLookupError):
        os.kill(attempts[0]['pid'], 0)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 0
        assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 0


def test_timeout_replaces_a_child_transaction_committed_at_the_deadline(build_case, monkeypatch):
    from source_process import run_source
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', run_source)
    monkeypatch.setattr(builder, 'source_worker', committed_worker)
    args.source_wall_seconds = 0.8
    add(pdf(args.main/'committed.pdf'))
    add(pdf(args.main/'healthy.pdf'))
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['failure_counts'] == {'source-timeout': 1}
    assert manifest['counts']['figures_with_pixels'] == 2
    with sqlite3.connect(args.home/(args.generation+'.sqlite')) as db:
        assert db.execute("SELECT status FROM done WHERE source_id='original:committed.pdf'").fetchone()[0] == 'source-timeout'
        assert db.execute("SELECT count(*) FROM figures WHERE source_id='original:committed.pdf'").fetchone()[0] == 1


def test_memory_guard_kills_the_source_and_preserves_rollback(build_case, monkeypatch):
    import source_process
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', source_process.run_source)
    monkeypatch.setattr(source_process, 'process_usage', lambda _: (0, 5*1024**3))
    add(pdf(args.main/'memory.pdf'))
    with pytest.raises(MemoryError, match='RSS guard'):
        builder.build(args)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 0


def test_worker_native_threads_and_kernel_cpu_backstop_are_bounded(monkeypatch):
    import source_process
    limits = []
    for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
        monkeypatch.setenv(name, 'unbounded')
    monkeypatch.setattr(source_process.resource, 'setrlimit', lambda key, value: limits.append((key, value)))
    source_process.configure_worker(dict(threads=4,cpu_hard_limit=600))
    assert all(os.environ[name] == '4' for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS',
        'MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'))
    assert (source_process.resource.RLIMIT_CPU,(600,600)) in limits


def test_completed_child_cpu_is_checked_even_between_live_samples(build_case, monkeypatch):
    import source_process
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', source_process.run_source)
    monkeypatch.setattr(source_process, 'process_usage', lambda _: (0, 0))
    args.source_cpu_seconds = 0.001
    add(pdf(args.main/'healthy.pdf'))
    assert builder.build(args) == 0
    with sqlite3.connect(args.home/(args.generation+'.sqlite')) as db:
        records = [json.loads(r[0]) for r in db.execute('SELECT record FROM figures')]
    assert len(records) == 1
    assert records[0]['failure']['reason'] == 'source-timeout'
    assert records[0]['failure']['limit_kind'] == 'cpu'
    assert records[0]['failure']['cpu_seconds'] >= args.source_cpu_seconds


def test_progress_messages_cannot_starve_wall_clock_deadline(build_case, monkeypatch):
    from source_process import run_source
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', run_source)
    monkeypatch.setattr(builder, 'source_worker', progress_worker)
    args.source_wall_seconds = 0.4
    add(pdf(args.main/'progress.pdf'))
    started = time.monotonic()
    assert builder.build(args) == 0
    assert time.monotonic()-started < 5
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['failure_counts'] == {'source-timeout': 1}


def test_reported_storage_failure_stays_fatal_while_child_is_still_alive(build_case, monkeypatch):
    from source_process import run_source
    builder, args, add = build_case
    monkeypatch.setattr(builder, 'run_source', run_source)
    monkeypatch.setattr(builder, 'source_worker', fatal_worker)
    args.source_wall_seconds = 0.8
    add(pdf(args.main/'storage.pdf'))
    with pytest.raises(sqlite3.DatabaseError, match='synthetic storage failure'):
        builder.build(args)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 0
        assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 0


def test_committed_source_retains_cpu_checkpoint_if_parent_is_interrupted(build_case, monkeypatch):
    from source_process import run_source
    builder, args, add = build_case
    add(pdf(args.main/'healthy.pdf'))
    def interrupted(job, budget):
        run_source(job, budget)
        raise TimeoutError('interrupted after source commit')
    monkeypatch.setattr(builder, 'run_source', interrupted)
    with pytest.raises(TimeoutError, match='after source commit'):
        builder.build(args)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT seconds FROM done').fetchone()[0] > 0
    monkeypatch.setattr(builder, 'run_source', lambda *_: pytest.fail('completed source must be skipped'))
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['source_processing_seconds'] > 0


@pytest.mark.parametrize('limit', [0, -1, 14401, float('inf'), float('nan')])
def test_programmatic_build_cannot_bypass_cumulative_cpu_cap(build_case, limit):
    builder, args, _ = build_case
    args.max_seconds = limit
    with pytest.raises(ValueError, match='CPU budget'):
        builder.build(args)
    assert not args.home.exists()


@pytest.mark.parametrize(('flag', 'value'), [('--source-wall-seconds','0'), ('--source-cpu-seconds','-1'),
    ('--source-wall-seconds','nan'), ('--source-cpu-seconds','inf'), ('--threads','5'), ('--threads','0')])
def test_source_limit_flags_reject_invalid_values_without_starting_run(monkeypatch, flag, value):
    import build_representation as builder
    monkeypatch.setattr(sys, 'argv', ['build_representation.py','--generation','invalid',flag,value])
    assert builder.main() == 2


def test_generation_records_bad_assets_and_reason_counts_without_pixels(build_case, monkeypatch):
    from knowledge_base.figures import FigureReader
    import check_representation as checker
    builder, args, add = build_case
    for name in ('bad.pdf', 'bad.epub'):
        path = args.main/name
        path.write_bytes(b'broken original')
        add(path)
    add(epub(args.main/'missing.epub', '', {}, missing_chapter=True))
    output = io.BytesIO()
    info = PngImagePlugin.PngInfo()
    info.add_text('large', 'x'*(PngImagePlugin.MAX_TEXT_CHUNK+1), zip=True)
    Image.new('RGB', (100, 100)).save(output, format='PNG', pnginfo=info)
    add(epub(args.main/'text.epub', '<img src="bad.png"/>', {'bad.png': output.getvalue()}))
    add(epub(args.main/'address.epub', '<img/>', {}))
    add(pdf(args.main/'healthy.pdf'))
    originals = {path: path.read_bytes() for path in args.main.iterdir()}
    assert builder.build(args) == 0
    receipt = args.home/(args.generation+'.receipt.json')
    manifest = json.loads(receipt.read_text())
    assert manifest['failure_counts'] == {'pdf-open': 1, 'epub-open': 1,
        'epub-resource-read': 1, 'pillow-text-limit': 1, 'epub-image-locator': 1}
    assert manifest['counts']['figures'] == 10
    assert manifest['counts']['failed_figures'] == 5
    assert manifest['counts']['figures_with_pixels'] == 5
    reader = FigureReader(receipt)
    try:
        records = [json.loads(r[0]) for r in reader.db.execute('SELECT record FROM figures')]
        validators = checker.validators()
        for record in records:
            validators['image-record'].validate(record)
            if not record.get('failure'):
                continue
            assert record['blob_path'] is record['blob_sha256'] is record['occurrence']['image_asset_id'] is None
            result = reader.read(record['figure_id'], record['source_revision'], record['privacy_scope'])
            assert result['failure'] == record['failure'] and result['asset_path'] is None
            with pytest.raises(KeyError):
                reader.read(record['figure_id'], record['source_revision'], 'project-private')
            with pytest.raises(ValueError, match='revision'):
                reader.read(record['figure_id'], 'sha256:wrong', record['privacy_scope'])
            invalid = dict(record, blob_path='unexpected.png')
            with pytest.raises(Exception):
                validators['image-record'].validate(invalid)
        blob_hashes = {r['blob_sha256'] for r in records if not r.get('failure')}
        assert {p.stem for p in (args.home/'figures').rglob('*.png')} == blob_hashes
        monkeypatch.setattr(checker, 'MAIN', args.main)
        checker.figure_gate(reader)
        from types import SimpleNamespace
        class Evidence:
            def __enter__(self): return SimpleNamespace(figure_read=reader.read)
            def __exit__(self, *_): pass
        monkeypatch.setattr(checker, 'EvidenceReader', lambda **_: Evidence())
        original_load = checker.load
        monkeypatch.setattr(checker, 'load', lambda p: [dict(source_id=r['source_id']) for r in records]
                            if p.name == 'originals.json' else original_load(p))
        checker.delivery_gate(reader)
        manifest['failure_counts']['pdf-open'] += 1
        reader.manifest = manifest
        with pytest.raises(ValueError, match='failure counts'):
            checker.figure_gate(reader)
    finally:
        reader.close()
    assert all(path.read_bytes() == raw for path, raw in originals.items())


def test_unknown_asset_exception_is_recorded_and_later_assets_continue(build_case, monkeypatch):
    builder, args, add = build_case
    add(pdf(args.main/'first.pdf'))
    add(pdf(args.main/'next.pdf'))
    real = builder.extract_pdf
    def broken(path):
        if path.stem == 'first':
            raise pymupdf.mupdf.FzErrorArgument('unexpected asset error')
        yield from real(path)
    monkeypatch.setattr(builder, 'extract_pdf', broken)
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['failure_counts'] == {'asset-extract': 1}
    assert manifest['counts']['figures_with_pixels'] == 2


@pytest.mark.parametrize('error', [TimeoutError('CPU cap'), sqlite3.DatabaseError('database corrupt')])
def test_run_wide_errors_escape_and_roll_back(build_case, monkeypatch, error):
    builder, args, add = build_case
    add(pdf(args.main/'bad.pdf'))
    def broken(_):
        raise error
        yield
    monkeypatch.setattr(builder, 'extract_pdf', broken)
    with pytest.raises(type(error)):
        builder.build(args)
    assert not (args.home/(args.generation+'.sqlite')).exists()
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 0
        assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 0


def test_changed_original_hash_stops_run(build_case):
    builder, args, add = build_case
    path = add(pdf(args.main/'changed.pdf'))
    path.write_bytes(b'changed after inventory')
    with pytest.raises(ValueError, match='hash differs'):
        builder.build(args)
    assert not (args.home/(args.generation+'.sqlite')).exists()


def test_original_changed_during_extraction_rolls_back(build_case, monkeypatch):
    builder, args, add = build_case
    path = add(pdf(args.main/'changed.pdf'))
    real = builder.extract_pdf
    def changed(path):
        yield from real(path)
        path.write_bytes(b'changed during extraction')
    monkeypatch.setattr(builder, 'extract_pdf', changed)
    with pytest.raises(ValueError, match='hash differs after extraction'):
        builder.build(args)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 0


def test_blob_storage_integrity_failure_is_fatal(build_case, monkeypatch):
    builder, args, add = build_case
    add(pdf(args.main/'healthy.pdf'))
    def corrupt(*_):
        raise ValueError('content-addressed blob corrupt')
    monkeypatch.setattr(builder, 'store_blob', corrupt)
    with pytest.raises(ValueError, match='blob corrupt'):
        builder.build(args)
    with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
        assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 0


def test_failure_counts_survive_interrupted_run_and_resume(build_case, monkeypatch):
    builder, args, add = build_case
    path = args.main/'broken.pdf'
    path.write_bytes(b'broken original')
    add(path)
    add(pdf(args.main/'healthy.pdf'))
    real = builder.extract_pdf
    def interrupt(path):
        if path.stem == 'healthy':
            raise TimeoutError('injected CPU cap')
        yield from real(path)
    monkeypatch.setattr(builder, 'extract_pdf', interrupt)
    for _ in range(2):
        with pytest.raises(TimeoutError):
            builder.build(args)
        with sqlite3.connect(args.home/(args.generation+'.working.sqlite')) as db:
            assert db.execute('SELECT count(*) FROM figures').fetchone()[0] == 1
            assert db.execute('SELECT count(*) FROM done').fetchone()[0] == 1
    monkeypatch.setattr(builder, 'extract_pdf', real)
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['failure_counts'] == {'pdf-open': 1}
    assert manifest['counts']['failed_figures'] == 1
    assert manifest['counts']['figures_with_pixels'] == 2


@pytest.mark.parametrize('malformed', ['<item id="unused"/>', '<item/>'])
def test_unreferenced_bad_epub_manifest_entry_does_not_hide_valid_spine(tmp_path, malformed):
    path = tmp_path/'manifest.epub'
    with zipfile.ZipFile(path, 'w') as archive:
        archive.writestr('META-INF/container.xml', '<container><rootfile full-path="book.opf"/></container>')
        archive.writestr('book.opf', '<package xmlns="urn:opf"><manifest>'+malformed+
                         '<item id="good" href="good.xhtml"/></manifest><spine><itemref idref="good"/></spine></package>')
        archive.writestr('good.xhtml', '<img src="good.png"/>')
        archive.writestr('good.png', png())
    rows = list(extract_epub(path))
    assert len(rows) == 1 and rows[0]['bytes'] and not rows[0].get('failure')


@pytest.mark.parametrize('malformed', ['<itemref/>', '<itemref idref="bad"/>'])
def test_bad_epub_spine_entry_records_failure_and_keeps_next_chapter(tmp_path, malformed):
    path = tmp_path/'spine.epub'
    with zipfile.ZipFile(path, 'w') as archive:
        archive.writestr('META-INF/container.xml', '<container><rootfile full-path="book.opf"/></container>')
        archive.writestr('book.opf', '<package xmlns="urn:opf"><manifest><item id="bad"/>'
                         '<item id="good" href="good.xhtml"/></manifest><spine>'+malformed+
                         '<itemref idref="good"/></spine></package>')
        archive.writestr('good.xhtml', '<img src="good.png"/>')
        archive.writestr('good.png', png())
    bad = assert_failed_then_good(list(extract_epub(path)), 'epub-spine')
    assert bad['locator']['resource'] == 'book.opf' and bad['locator']['reading_order'] == 0


@pytest.mark.parametrize('operation', ['get_text', 'load_page'])
def test_generation_verifier_does_not_reparse_failed_pdf_pages(build_case, monkeypatch, operation):
    from knowledge_base.figures import FigureReader
    import check_representation as checker
    builder, args, add = build_case
    add(pdf(args.main/'failed-page.pdf'))
    if operation == 'get_text':
        real = pymupdf.Page.get_text
        def text(page, *a, **kw):
            if page.number == 0 and a[0] == 'blocks':
                raise pymupdf.mupdf.FzErrorArgument('persistent bad text blocks')
            return real(page, *a, **kw)
        monkeypatch.setattr(pymupdf.Page, 'get_text', text)
    else:
        real = pymupdf.Document.load_page
        def page(doc, number):
            if number == 0:
                raise pymupdf.mupdf.FzErrorArgument('persistent bad page')
            return real(doc, number)
        monkeypatch.setattr(pymupdf.Document, 'load_page', page)
    assert builder.build(args) == 0
    reader = FigureReader(args.home/(args.generation+'.receipt.json'))
    monkeypatch.setattr(checker, 'MAIN', args.main)
    try:
        checker.figure_gate(reader)
    finally:
        reader.close()


def test_failed_source_units_check_cpu_budget_without_successful_yields(build_case, monkeypatch):
    import source_process
    builder, args, add = build_case
    path = add(pdf(args.main/'budget.pdf'))
    now = [0.0]
    attempts = []
    monkeypatch.setattr(source_process, 'cpu_seconds', lambda: now[0])
    def units(path, *, on_error):
        for _ in range(5):
            now[0] += 4
            attempts.append(1)
            on_error(dict(kind='pdf-page-ref', page=len(attempts)), 'pdf-text', ValueError('bad text'))
        yield from ()
    monkeypatch.setattr(builder, 'original_units', units)
    args.max_seconds = 10
    with pytest.raises(TimeoutError):
        builder.build(args)
    assert len(attempts) == 3
    assert not (args.home/(args.generation+'.sqlite')).exists()


@pytest.mark.parametrize('error', [TimeoutError('CPU cap'), sqlite3.DatabaseError('database corrupt')])
@pytest.mark.parametrize('suffix', ['.pdf', '.epub'])
def test_native_image_handlers_never_swallow_run_wide_errors(tmp_path, monkeypatch, error, suffix):
    import knowledge_base.figure_extract as extraction
    path = pdf(tmp_path/'book.pdf') if suffix == '.pdf' else epub(tmp_path/'book.epub', '<img src="good.png"/>', {})
    def checked(_):
        raise error
    monkeypatch.setattr(extraction, 'checked_png', checked)
    with pytest.raises(type(error)):
        list((extract_pdf if suffix == '.pdf' else extract_epub)(path))


def test_embedding_excludes_failed_records_before_model_or_state_creation(tmp_path, monkeypatch):
    from types import SimpleNamespace
    import embed_figures as job
    failure = dict(figure_id='failed', failure=dict(reason='image-decode'), blob_path=None, blob_sha256=None)
    reader = SimpleNamespace(manifest=dict(extraction='complete', proof_m2=True, sha256='synthetic',
        original_assets=[dict(path=name+'.pdf') for name in job.M2]),
        db=SimpleNamespace(execute=lambda _: [(json.dumps(failure),)]))
    monkeypatch.setattr(job, 'FigureReader', lambda _: reader)
    monkeypatch.setattr(job, 'validate_frozen', lambda *a, **kw: None)
    def forbidden(*a, **kw):
        pytest.fail('failed images must not load a model')
    monkeypatch.setattr(job, 'load_model', forbidden)
    monkeypatch.setenv('KB_DEVICE', 'cpu')
    monkeypatch.setenv('CUDA_VISIBLE_DEVICES', '')
    args = Namespace(cpu_proof_m2=True, gpu_window=None, manifest=tmp_path/'manifest.json',
                     state=tmp_path/'state.sqlite', receipt=tmp_path/'receipt.json')
    with pytest.raises(ValueError, match='no figures to embed'):
        job.run(args)
    assert not args.state.exists() and not args.receipt.exists()


@pytest.mark.parametrize('broken', [True, False])
def test_identical_asset_copies_keep_inventory_without_duplicate_figure_ids(build_case, broken):
    builder, args, add = build_case
    first = args.main/'first.pdf'
    if broken:
        first.write_bytes(b'broken original')
    else:
        pdf(first)
    add(first)
    second = args.main/'copy.pdf'
    second.write_bytes(first.read_bytes())
    add(second)
    assets = builder.inventory(None, None)
    assets[1]['source_id'] = assets[0]['source_id']
    assert builder.build(args) == 0
    manifest = json.loads((args.home/(args.generation+'.receipt.json')).read_text())
    assert manifest['counts']['assets'] == 2
    assert manifest['counts']['figures'] == (1 if broken else 2)
    assert manifest['failure_counts'] == ({'pdf-open': 1} if broken else {})
