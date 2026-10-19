"""Build a NEW resumable sidecar generation; never update P2's v10 catalog.

Only completed generations may be selected. Blobs are content-addressed per scope;
per-source DB transactions make restart safe. CPU jobs stop at the four-hour budget.
"""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import sqlite3
import sys
import time
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from knowledge_base.figure_sources import asset_locator, exact_match, file_hash, original_units
from knowledge_base.figure_extract import extract_pdf, extract_epub, failed_candidate
from catalog_io import MAIN, ROOT, canonical, connect, data_dir, load, write
from source_process import CpuBudget, SourceTimeout, configure_worker, run_source

M2 = {'understanding-deep-learning', 'designing-data-intensive-applications',
      'fundamentals-data-engineering', 'clean-architecture'}


def inventory(main, registry):
    # Match only exact source slug, never a fuzzy title or guessed edition.
    # SOURCE_DIRS is read as data; importing config would activate text settings.
    import ast
    tree = ast.parse((ROOT/'knowledge_base/config.py').read_text())
    domains = next([ast.literal_eval(k) for k in n.value.keys]
                   for n in tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'SOURCE_DIRS' for t in n.targets))
    by_slug = {s['source_id'].split(':',1)[1]: s for s in registry if s['source_id'].startswith('book:')}
    result = []
    for domain in domains:
        for path in sorted((main/'knowledge-base'/domain).rglob('*')):
            if path.suffix.lower() not in ('.pdf', '.epub'):
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(main.resolve()):
                raise ValueError('original path escapes checkout')
            sha = file_hash(path)
            source = by_slug.get(path.stem)
            result.append(dict(path=str(path.relative_to(main)), sha256=sha,
                source_id=source['source_id'] if source else 'original:'+sha,
                catalog_revision=source['source_revision'] if source else None,
                privacy_scope=source['privacy_scope'] if source else 'owner-private'))
    return result


def chunk_text(row, old):
    if row['text'] is not None:
        return zlib.decompress(row['text']).decode()
    point = old.execute('SELECT payload FROM points WHERE collection=? AND point_id=?',
                        (row['collection'], row['point_id'])).fetchone()
    return json.loads(zlib.decompress(point[0]))['child_text']


def store_blob(home, scope, raw):
    if scope not in ('owner-private','project-private'):
        raise ValueError('invalid blob privacy scope')
    sha = hashlib.sha256(raw).hexdigest()
    relative = Path('figures')/scope/(sha+'.png')
    target = home/relative
    if any(p.is_symlink() for p in (home/'figures',home/'figures'/scope,target)):
        raise ValueError('blob target uses a symlink')
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if file_hash(target) != sha:
            raise ValueError('content-addressed blob corrupt')
    else:
        temp = target.with_suffix('.tmp')
        temp.write_bytes(raw)
        os.replace(temp, target)
    return str(relative), sha


def publish(home, generation, final, record, activate):
    """A durable receipt precedes the DB rename; publication can be retried."""
    receipt=home/(generation+'.receipt.json')
    temp=receipt.with_suffix('.tmp')
    temp.write_bytes(canonical(record)+b'\n');os.replace(temp,receipt)
    pending=home/(generation+'.working.sqlite')
    if pending.exists():os.replace(pending,final)
    write(ROOT/'data/catalog-fp/generations'/(generation+'.json'),record)
    if activate:write(ROOT/'data/catalog-fp/representation.json',record)


def candidates(path, extract, parse_failures):
    """Asset fallback covers parser failures before an individual figure is known.

    Keep this boundary outside blob and DB writes so storage errors roll back.
    Identical failures from text mapping and figure enumeration count once.
    """
    seen = set()
    try:
        for candidate in extract(path):
            if candidate.get('failure'):
                seen.add(canonical([candidate['locator'], candidate['failure']['reason']]))
            yield candidate
    except Exception as error:
        candidate = failed_candidate(asset_locator(path), 'asset-extract', error)
        seen.add(canonical([candidate['locator'], candidate['failure']['reason']]))
        yield candidate
    for candidate in parse_failures:
        key = canonical([candidate['locator'], candidate['failure']['reason']])
        if key not in seen:
            seen.add(key)
            yield candidate


def store_candidate(db, home, sid, asset, fingerprint, candidate, index):
    member = 'sha256:'+asset['sha256']
    fid = 'figure:'+hashlib.sha256(canonical([sid,member,candidate['locator'],index])).hexdigest()
    failure = candidate.get('failure')
    relative, sha = (None, None) if failure else store_blob(home,asset['privacy_scope'],candidate['bytes'])
    occurrence = dict(figure_id=fid,member_id=member,asset_id=member,image_asset_id='sha256:'+sha if sha else None,
        locator=candidate['locator'],caption=candidate['caption'],caption_status=candidate['caption_status'],
        nearby_spans=[dict(asset_id=member,locator=n['locator']) for n in candidate['nearby']])
    record = dict(schema_version='archive-image-record/v1',source_id=sid,source_revision=member,
        privacy_scope=asset['privacy_scope'],figure_id=fid,member_id=member,blob_path=relative,
        blob_sha256=sha,occurrence=occurrence,producing_revision='P5F:'+fingerprint)
    if failure:
        record['failure'] = failure
    loc = candidate['locator']
    key = str(loc['page']) if 'page' in loc else loc.get('parent_resource',loc.get('resource','asset'))
    db.execute('INSERT INTO figures VALUES (?,?,?,?,?)',(fid,sid,key,asset['privacy_scope'],canonical(record).decode()))
    db.executemany('INSERT INTO nearby VALUES (?,?,?)',[(fid,canonical(n['locator']).decode(),n['text']) for n in candidate['nearby']])


def extract_source(job, report, tick=lambda: None):
    """All original parsing and source writes share one child-owned transaction."""
    started_cpu = time.process_time()
    sid, selected = job['sid'], job['selected']
    db = sqlite3.connect(job['pending'])
    old = connect(job['catalog'])
    try:
        with db:
            if job.get('retry_timeout'):
                # Replacing a timeout is atomic: an interrupted retry retains
                # the prior marker and remains opt-in on the following resume.
                clear_source(db, sid)
            units = []
            parse_failures = {}
            for asset in selected:
                report('source-hash')
                path = job['main']/asset['path']
                if file_hash(path) != asset['sha256']:
                    raise ValueError('original asset hash differs from inventory')
                failures = parse_failures[asset['path']] = []
                def on_error(locator, stage, error):
                    tick()
                    failures.append(failed_candidate(locator, stage, error))
                report('source-text')
                for locator, text in original_units(path, on_error=on_error if job['extract'] else None):
                    tick()
                    units.append((locator,text))
            complete_text = not any(parse_failures.values())
            for asset in selected:
                db.execute('INSERT INTO assets VALUES (?,?,?,?)',(asset['path'],sid,asset['sha256'],canonical(asset).decode()))
            report('chunk-mapping')
            for row in old.execute('SELECT * FROM chunks WHERE source_id=?',(sid,)):
                tick()
                text = chunk_text(row,old)
                if hashlib.sha256(text.encode()).hexdigest() != row['content_sha256']:
                    raise ValueError('frozen chunk text hash differs')
                locator = exact_match(text, units) if len(selected) == 1 and complete_text else None
                db.execute('INSERT INTO locators VALUES (?,?,?,?,?,?)',
                    (row['chunk_id'],sid,canonical(locator).decode() if locator else row['locator'],
                     'mapped' if locator else 'not found',
                     'unique exact original text' if locator else
                     'original text incomplete after parse failure' if not complete_text else
                     'no exact unique match in one original asset',row['content_sha256']))
            if job['extract']:
                extracted_members = set()
                for asset in selected:
                    identity = (asset['sha256'], asset['privacy_scope'])
                    if identity in extracted_members:
                        continue
                    extracted_members.add(identity)
                    path = job['main']/asset['path']
                    extract = extract_pdf if path.suffix.lower() == '.pdf' else extract_epub
                    report('figure-extract')
                    for index, candidate in enumerate(candidates(path, extract, parse_failures[asset['path']])):
                        tick()
                        report('blob-write')
                        store_candidate(db,job['home'],sid,asset,job['fingerprint'],candidate,index)
                        report('figure-extract')
            report('source-hash-final')
            for asset in selected:
                if file_hash(job['main']/asset['path']) != asset['sha256']:
                    raise ValueError('original asset hash differs after extraction')
            report('source-commit')
            db.execute('INSERT INTO done VALUES (?,?,?)',(sid,time.process_time()-started_cpu,'complete'))
    finally:
        db.close()
        old.close()


def source_worker(job, progress):
    try:
        configure_worker(job)
        def report(stage):
            progress.send(dict(stage=stage))
        extract_source(job, report)
        progress.send(dict(done=True))
    except Exception as error:
        # Fatal hash/storage/budget errors retain their type across the boundary.
        progress.send(dict(error=error))
    finally:
        progress.close()


def clear_source(db, sid):
    db.execute('DELETE FROM nearby WHERE figure_id IN (SELECT figure_id FROM figures WHERE source_id=?)',(sid,))
    for table in ('figures', 'assets', 'locators', 'done'):
        db.execute('DELETE FROM '+table+' WHERE source_id=?',(sid,))


def record_timeout(db, job, failure, seconds):
    # SIGKILL rolls back an open transaction. Explicit cleanup also handles the
    # race where the source committed just as its deadline was reached.
    with db:
        clear_source(db, job['sid'])
        for asset in job['selected']:
            db.execute('INSERT INTO assets VALUES (?,?,?,?)',
                       (asset['path'],job['sid'],asset['sha256'],canonical(asset).decode()))
        with closing(connect(job['catalog'])) as old:
            db.executemany("INSERT INTO locators VALUES (?,?,?,'not found','source-timeout',?)",
                [(r['chunk_id'],job['sid'],r['locator'],r['content_sha256'])
                 for r in old.execute('SELECT * FROM chunks WHERE source_id=?',(job['sid'],))])
        asset = job['selected'][0]
        candidate = dict(locator=asset_locator(job['main']/asset['path']),bytes=None,caption='',
                         caption_status='not found',nearby=[],failure=failure)
        store_candidate(db,job['home'],job['sid'],asset,job['fingerprint'],candidate,'source-timeout')
        db.execute('INSERT INTO done VALUES (?,?,?)',(job['sid'],seconds,'source-timeout'))


def build(args):
    # Preserve programmatic callers from P5F; the CLI always supplies these.
    for name, default in dict(source_wall_seconds=600,source_cpu_seconds=600,retry_timeouts=False,threads=4).items():
        if not hasattr(args, name):
            setattr(args, name, default)
    if not 0 < args.threads <= 4:
        raise ValueError('threads must be between 1 and 4')
    if not 0 < args.max_seconds <= 14400:
        raise ValueError('CPU budget must be between 0 and 14400 seconds')
    if not all(0 < value < float('inf') for value in (args.source_wall_seconds, args.source_cpu_seconds)):
        raise ValueError('source limits must be finite positive seconds')
    if '/' in args.generation or args.generation.startswith('.'):
        raise ValueError('generation must be a simple name')
    home=args.home.resolve();home.mkdir(parents=True,exist_ok=True)
    budget=CpuBudget(home,args.generation,args.max_seconds)
    try:
        budget.tick()
        return _build(args,budget)
    finally:
        budget.finish()


def _build(args,budget):
    if '/' in args.generation or args.generation.startswith('.'):
        raise ValueError('generation must be a simple name')
    home = args.home.resolve(); home.mkdir(parents=True, exist_ok=True)
    final = home/(args.generation+'.sqlite')
    registry = load(ROOT/'data/catalog-fp/registry.json')
    assets = inventory(args.main, registry)
    if args.proof_m2:
        assets = [a for a in assets if Path(a['path']).stem in M2]
        if {Path(a['path']).stem for a in assets} != M2:
            raise ValueError('M2 four originals missing')
    if args.extract:
        from trial_packet import validate_frozen
        validate_frozen(ROOT/'research/FP/units/P5F', require_approval=False)
    fingerprint = hashlib.sha256(canonical(dict(assets=assets, extract=args.extract,
        catalog=file_hash(data_dir()/'catalog.sqlite'), implementation=[file_hash(Path(__file__)),
        file_hash(Path(__file__).with_name('source_process.py')),
        file_hash(ROOT/'knowledge_base/figure_sources.py'), file_hash(ROOT/'knowledge_base/figure_extract.py')]))).hexdigest()
    if final.exists():
        receipt=home/(args.generation+'.receipt.json')
        published=ROOT/'data/catalog-fp/generations'/(args.generation+'.json')
        if not receipt.exists() or (published.exists() and not args.activate):
            raise ValueError('completed generation is immutable; choose a new generation')
        record=load(receipt)
        if record['fingerprint']!=fingerprint or record['sha256']!=file_hash(final):
            raise ValueError('completed generation recovery receipt differs')
        publish(home,args.generation,final,record,args.activate)
        print('PASS: recovered generation publication without modifying database',flush=True)
        return 0
    pending = home/(args.generation+'.working.sqlite')
    db = sqlite3.connect(pending)
    db.executescript('''CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT);
      CREATE TABLE IF NOT EXISTS assets(path TEXT PRIMARY KEY,source_id TEXT,sha256 TEXT,record TEXT);
      CREATE TABLE IF NOT EXISTS locators(chunk_id TEXT PRIMARY KEY,source_id TEXT,locator TEXT,status TEXT,reason TEXT,content_sha256 TEXT);
      CREATE INDEX IF NOT EXISTS locator_source ON locators(source_id,locator);
      CREATE TABLE IF NOT EXISTS figures(figure_id TEXT PRIMARY KEY,source_id TEXT,page_key TEXT,privacy_scope TEXT,record TEXT);
      CREATE INDEX IF NOT EXISTS figure_page ON figures(source_id,page_key,privacy_scope);
      CREATE TABLE IF NOT EXISTS nearby(figure_id TEXT,locator TEXT,text TEXT);
      CREATE TABLE IF NOT EXISTS done(source_id TEXT PRIMARY KEY,seconds REAL,status TEXT);''')
    existing = db.execute("SELECT value FROM metadata WHERE key='fingerprint'").fetchone()
    if existing and existing[0] != fingerprint:
        raise ValueError('resume input/implementation differs; choose a new generation')
    db.execute('INSERT OR IGNORE INTO metadata VALUES (?,?)', ('fingerprint',fingerprint)); db.commit()
    groups = {s['source_id']:[] for s in registry}
    for asset in assets:
        groups.setdefault(asset['source_id'], []).append(asset)
    for sid, selected in groups.items():
        done = db.execute('SELECT status FROM done WHERE source_id=?',(sid,)).fetchone()
        if done:
            if done[0] != 'source-timeout' or not args.retry_timeouts:
                continue
        budget.tick();elapsed = budget.elapsed
        previous = [r[0] for r in db.execute('SELECT seconds FROM done WHERE seconds>0')]
        remaining = len(groups)-db.execute('SELECT count(*) FROM done').fetchone()[0]
        forecast = sum(previous)/len(previous)*remaining if previous else 0
        if elapsed > args.max_seconds or (len(previous) >= 4 and elapsed+forecast > args.max_seconds):
            print(json.dumps(dict(state='PENDING',reason='four-hour CPU budget forecast',elapsed_seconds=elapsed,remaining_seconds_forecast=forecast)),flush=True)
            db.close(); return 2
        source_start = time.monotonic()
        source_cpu_start = budget.elapsed
        job = dict(sid=sid,selected=selected,main=args.main,home=home,pending=pending,
                   catalog=data_dir()/'catalog.sqlite',extract=args.extract,fingerprint=fingerprint,
                   retry_timeout=bool(done),
                   wall_seconds=args.source_wall_seconds,cpu_seconds=args.source_cpu_seconds,threads=args.threads)
        failure = None
        try:
            if selected:
                run_source(job, budget)
            else:
                # No original bytes or native parser calls for catalog-only sources.
                extract_source(job, lambda _: None, budget.tick)
        except SourceTimeout as error:
            budget.tick()  # global CPU exhaustion remains fatal, even on timeout
            failure = error.failure
            record_timeout(db, job, failure, budget.elapsed-source_cpu_start)
        seconds = time.monotonic()-source_start
        with db:
            db.execute('UPDATE done SET seconds=? WHERE source_id=?',(budget.elapsed-source_cpu_start,sid))
        print(json.dumps(dict(source_id=sid,assets=len(selected),seconds=round(seconds,3),
                              **({'failure': failure} if failure else {}))),flush=True)
    counts = {table:db.execute('SELECT count(*) FROM '+table).fetchone()[0] for table in ('assets','locators','figures')}
    counts['mapped'] = db.execute("SELECT count(*) FROM locators WHERE status='mapped'").fetchone()[0]
    failure_counts = Counter()
    for (encoded,) in db.execute('SELECT record FROM figures'):
        failure = json.loads(encoded).get('failure')
        if failure:
            failure_counts[failure['reason']] += 1
    counts['failed_figures'] = sum(failure_counts.values())
    counts['figures_with_pixels'] = counts['figures'] - counts['failed_figures']
    total_source_seconds=db.execute('SELECT COALESCE(sum(seconds),0) FROM done').fetchone()[0]
    db.close()
    record = dict(schema_version='fp/representation-generation@1',generation=args.generation,home=str(home),
        permanent_home=str(args.main/'data/fp'),database=final.name,sha256=file_hash(pending),fingerprint=fingerprint,
        counts=counts,failure_counts=dict(sorted(failure_counts.items())),
        extraction='complete' if args.extract else 'pending frozen trial packet',
        proof_m2=args.proof_m2,elapsed_seconds=budget.elapsed,
        source_processing_seconds=total_source_seconds,original_assets=assets,
        time_limits=dict(source_wall_seconds=args.source_wall_seconds,source_cpu_seconds=args.source_cpu_seconds,
                         cumulative_cpu_seconds=args.max_seconds),threads=args.threads,
        runtime=dict(python=sys.version.split()[0],packages={name:importlib.metadata.version(name)
                     for name in ('pymupdf','beautifulsoup4','pillow')}))
    publish(home,args.generation,final,record,args.activate)
    print(json.dumps(record | {'original_assets':len(assets)}),flush=True)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--generation',required=True)
    ap.add_argument('--main',type=Path,default=MAIN)
    ap.add_argument('--home',type=Path,default=ROOT/'data/fp')
    ap.add_argument('--extract',action='store_true')
    ap.add_argument('--proof-m2',action='store_true')
    ap.add_argument('--activate',action='store_true')
    ap.add_argument('--max-seconds',type=float,default=14400)
    ap.add_argument('--source-wall-seconds',type=float,default=600,help='wall-clock limit per source (default: 600 s)')
    ap.add_argument('--source-cpu-seconds',type=float,default=600,help='CPU-time limit per source (default: 600 CPU-s)')
    ap.add_argument('--retry-timeouts',action='store_true',help='retry timed-out sources in an unfinished generation')
    ap.add_argument('--threads',type=int,default=4,help='native thread limit, 1 to 4; one source worker at a time')
    args = ap.parse_args()
    if not 0 < args.max_seconds <= 14400:
        ap.error('CPU budget must be between 0 and 14400 seconds')
    try:
        return build(args)
    except (ValueError,FileNotFoundError,TimeoutError) as error:
        print('PENDING: '+str(error),file=sys.stderr); return 2


if __name__ == '__main__':
    sys.exit(main())
