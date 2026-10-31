"""Fail-closed P5 representation acceptance: PASS, FAIL, or explicit PENDING."""
import json
from collections import Counter
from pathlib import Path
import sqlite3
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from catalog_io import MAIN, ROOT, canonical, connect, data_dir, load, qdrant
from build_representation import chunk_text
from knowledge_base.embedder import GEMMA2_CHECKPOINT
from knowledge_base.figure_sources import exact_match, file_hash, original_units
from knowledge_base.figures import FigureReader
from knowledge_base.evidence import EvidenceReader
from trial_packet import validate_frozen


def require(condition,message):
    if not condition:
        raise ValueError(message)


class Pending(FileNotFoundError):
    """A required external run has not completed; never a passing fallback."""


def text_gate():
    gate=load(ROOT/'data/bench/gate-v11.json')
    require(gate['collection']=='developer_knowledge_v11','unexpected v11 collection')
    if gate['verdict']!='PASS':
        raise Pending('v11 three-condition gate has not passed')
    require(gate['source_collection'] and gate['snapshot']['file'] and len(gate['snapshot']['sha256'])==64,
            'gate source/snapshot record incomplete')
    require(gate['points']>0 and gate['labels']['candidate'] and gate['labels']['control'], 'gate point/label record missing')
    embed=gate['embedder']
    require(embed['model']=='google/embeddinggemma-2' and embed['checkpoint']==GEMMA2_CHECKPOINT and embed['dim']==768,
            'gate embedder differs')
    for name in ('hard','easy','sanity'):
        for metrics in (gate['candidate_metrics'],gate['control']['metrics']):
            require(all(0 <= metrics[name][key] <= 1 for key in ('ndcg','recall10')), 'gate set metrics incomplete')
    conditions=gate['conditions']
    require(set(conditions)=={'hard_ndcg_drop','hard_recall10_drop','sanity_recall10'} and
            all(c['pass'] is True for c in conditions.values()), 'v11 conditions are not all PASS')
    # Recompute from the recorded per-set metrics, allowing their four-digit rounding.
    candidate=gate['candidate_metrics'];control=gate['control']['metrics']
    require(control['hard']['ndcg']-candidate['hard']['ndcg'] <= .01 and
            control['hard']['recall10']-candidate['hard']['recall10'] <= .005 and
            candidate['sanity']['recall10'] >= .8, 'recorded metrics do not pass the three conditions')
    require(gate['alias']['before'] and gate['alias']['after']==gate['collection'], 'gate alias outcome incomplete')
    latency=gate['mac_query_latency_cpu_8_threads']['gemma768']
    require(latency['runs']>0 and latency['median_ms'] and latency['p95_ms'],'Mac latency absent')
    aliases=qdrant('aliases')['aliases']
    require([a['collection_name'] for a in aliases if a['alias_name']=='developer_knowledge']==[gate['collection']],
            'live text alias does not point to the passed Gemma collection')
    live=qdrant('collections/'+gate['collection'])
    dense=live['config']['params']['vectors']
    # Qdrant supports both unnamed and named dense vectors.
    dimension=dense['size'] if 'size' in dense else dense['dense']['size']
    require(dimension==768 and live['points_count']==gate['points'],'live text collection dimension/count differs')
    print('PASS: text v11 gate, three recomputed conditions, live Gemma 768 alias/count')


def validators():
    from jsonschema import Draft202012Validator
    from referencing import Registry, Resource
    schemas=[load(p) for p in (ROOT/'data/catalog-fp/contracts/figures-v1').glob('*.json')]
    registry=Registry().with_resources([(s['$id'],Resource.from_contents(s)) for s in schemas])
    return {s['title']:Draft202012Validator(s,registry=registry) for s in schemas}


def asset_path(asset):
    relative=Path(asset['path']);path=MAIN/relative
    require(not relative.is_absolute() and '..' not in relative.parts and not path.is_symlink()
            and path.resolve().is_relative_to(MAIN.resolve()),'original asset path escapes checkout')
    return path


def locator_gate(reader):
    db=reader.db;old=connect();count=0
    require(db.execute('PRAGMA integrity_check').fetchone()[0]=='ok','generation SQLite integrity failed')
    require(db.execute('SELECT count(*) FROM locators').fetchone()[0]==old.execute('SELECT count(*) FROM chunks').fetchone()[0],
            'locator generation does not cover every catalog chunk')
    require(db.execute("SELECT count(*) FROM locators WHERE status NOT IN ('mapped','not found')").fetchone()[0]==0,
            'unknown original mapping status')
    check=validators()['locator']
    by_source={}
    for row in db.execute('SELECT record FROM assets'):
        asset=json.loads(row[0]);path=asset_path(asset)
        require(file_hash(path)==asset['sha256'],'original asset hash differs')
        by_source.setdefault(asset['source_id'],[]).append(asset)
    print(f'PASS: {sum(map(len,by_source.values()))} original asset hashes',flush=True)
    sources=db.execute("SELECT DISTINCT source_id FROM locators WHERE status='mapped'").fetchall()
    for index,(sid,) in enumerate(sources,1):
        assets=by_source.get(sid,[])
        units=[]
        for asset in assets:
            path=asset_path(asset)
            units.extend(original_units(path))
        for row in db.execute("SELECT * FROM locators WHERE source_id=? AND status='mapped'",(sid,)):
            locator=json.loads(row['locator']);check.validate(locator)
            require(len(assets)==1,'mapped locator lacks unique original asset')
            frozen=old.execute('SELECT * FROM chunks WHERE chunk_id=?',(row['chunk_id'],)).fetchone()
            require(frozen is not None and frozen['source_id']==sid,'locator chunk source differs')
            text=chunk_text(frozen,old)
            require(row['content_sha256']==frozen['content_sha256'],'locator content hash differs')
            require(exact_match(text,units)==locator,'new locator does not contain unique exact original chunk')
            count+=1
        if index%25==0:print(f'INFO: verified {index}/{len(sources)} mapped sources, {count} exact locators',flush=True)
    old.close()
    print(f'PASS: every new locator opens the original and contains exact unique chunk text ({count} mapped)')


def failed_locator_gate(path, loc):
    """Reopen the known source address without decoding failed image pixels."""
    if loc['kind']=='asset-bytes':
        require(loc==dict(kind='asset-bytes',start_offset=0,end_offset=path.stat().st_size),
                'failed asset byte locator differs')
    elif loc['kind'] in ('pdf-page','pdf-page-ref','pdf-image-ref'):
        import pymupdf
        from knowledge_base.figure_sources import pdf_locator
        with pymupdf.open(path) as doc:
            require(1<=loc['page']<=len(doc),'failed PDF page out of bounds')
            if loc['kind']=='pdf-image-ref':
                require(0<loc['image_xref']<doc.xref_length(),'failed image xref out of bounds')
            elif loc['kind']=='pdf-page':
                expected=pdf_locator(doc[loc['page']-1],loc['page'])
                require(all(loc[k]==expected[k] for k in expected if k!='rectangle'),
                        'failed figure page dimensions/rotation differ')
                if loc['rectangle'] is not None:
                    rect=pymupdf.Rect(loc['rectangle'])
                    require(not rect.is_empty and pymupdf.Rect(0,0,loc['width'],loc['height']).contains(rect),
                            'failed figure rectangle outside page')
    elif loc['kind'] in ('epub-image','epub-resource'):
        from knowledge_base.figure_sources import epub_spine,epub_path
        errors=[];found=False
        for order,resource,soup,text in epub_spine(path,on_error=lambda locator,*_:errors.append(locator)):
            if loc['kind']=='epub-resource':
                found |= loc==dict(kind='epub-resource',resource=resource,reading_order=order,
                                  start_offset=0,end_offset=len(text))
                continue
            if resource!=loc['parent_resource'] or order!=loc['reading_order']:continue
            images=soup.find_all(['img','image'])
            require(0<=loc['occurrence']<len(images),'failed EPUB image occurrence out of bounds')
            image=images[loc['occurrence']]
            href=image.get('src') or image.get('xlink:href') or image.get('href')
            try:expected=epub_path(resource,href) if href else None
            except ValueError:expected=None
            found=expected==loc['resource']
        require(found or loc in errors,'failed EPUB locator differs from original')
    else:
        raise ValueError('unexpected failed figure locator')


def figure_gate(reader):
    checks=validators();count=0;failures=Counter()
    assets={(r['source_id'],r['sha256']):json.loads(r['record']) for r in reader.db.execute('SELECT * FROM assets')}
    units={};pdfs={};pdf_blocks={}
    for row in reader.db.execute('SELECT * FROM figures'):
        record=json.loads(row['record']);checks['image-record'].validate(record)
        require(record['figure_id']==row['figure_id'] and record['source_id']==row['source_id']
                and record['privacy_scope']==row['privacy_scope'],'figure index differs from archive record')
        asset=assets[(record['source_id'],record['source_revision'].removeprefix('sha256:'))]
        require(asset['source_id']==record['source_id'] and asset['privacy_scope']==record['privacy_scope'],
                'figure original identity differs')
        failure=record.get('failure')
        require(record['member_id']==record['source_revision']==record['occurrence']['asset_id']
                and record['occurrence']['figure_id']==record['figure_id']
                and record['occurrence']['image_asset_id']==(None if failure else 'sha256:'+record['blob_sha256']), 'figure occurrence binding differs')
        path=asset_path(asset);loc=record['occurrence']['locator']
        if failure:
            require(file_hash(path)==asset['sha256'],'failed figure original hash differs')
            failed_locator_gate(path,loc)
            result=reader.read(record['figure_id'],record['source_revision'],record['privacy_scope'])
            require(result['failure']==failure and result['asset_path'] is None,'failed figure exposed pixels')
            failures[failure['reason']]+=1
            count+=1
            continue
        if asset['sha256'] not in units:
            require(file_hash(path)==asset['sha256'],'figure original hash differs')
            units[asset['sha256']]=list(original_units(path,on_error=lambda *_:None))
        original=units[asset['sha256']]
        if loc['kind']=='pdf-page':
            import pymupdf
            pdfs.setdefault(str(path),{})
            pdf_blocks.setdefault(str(path),{})
            if loc['page'] not in pdfs[str(path)]:
                with pymupdf.open(path) as doc:
                    from knowledge_base.figure_sources import pdf_locator
                    require(1<=loc['page']<=len(doc),'figure PDF page out of bounds')
                    pdfs[str(path)][loc['page']]=pdf_locator(doc[loc['page']-1],loc['page'])
            expected=pdfs[str(path)][loc['page']]
            require(all(loc[k]==expected[k] for k in expected if k!='rectangle'),'figure page dimensions/rotation differ')
            # PyMuPDF float32 rounding: 42 full-page figures overhang by 0.00003 point.
            box=pymupdf.Rect(0,0,loc['width'],loc['height'])+(-.001,-.001,.001,.001);rect=pymupdf.Rect(loc['rectangle'])
            require(not rect.is_empty and box.contains(rect),'figure rectangle outside original page')
        elif loc['kind']=='epub-image':
            from knowledge_base.figure_sources import epub_spine,epub_path
            found=False
            for order,resource,soup,_ in epub_spine(path,on_error=lambda *_:None):
                if resource!=loc['parent_resource'] or order!=loc['reading_order']:continue
                images=soup.find_all(['img','image'])
                require(0<=loc['occurrence']<len(images),'EPUB occurrence out of bounds')
                image=images[loc['occurrence']];href=image.get('src') or image.get('xlink:href') or image.get('href')
                found=epub_path(resource,href)==loc['resource']
            require(found,'EPUB figure resource/occurrence differs')
        else:
            raise ValueError('unexpected book figure locator')
        nearby=reader.db.execute('SELECT locator,text FROM nearby WHERE figure_id=? ORDER BY rowid',(record['figure_id'],)).fetchall()
        require(len(nearby)==len(record['occurrence']['nearby_spans']),'nearby source-span count differs')
        for span,(encoded,text) in zip(record['occurrence']['nearby_spans'],nearby):
            selector=json.loads(encoded)
            require(span['asset_id']==record['member_id'] and span['locator']==selector,'nearby source span binding differs')
            if selector['kind']=='pdf-page':
                if selector['page'] not in pdf_blocks[str(path)]:
                    with pymupdf.open(path) as doc:
                        page=doc[selector['page']-1];page.set_rotation(0)
                        pdf_blocks[str(path)][selector['page']]=[b for b in page.get_text('blocks',sort=True) if b[6]==0]
                blocks=pdf_blocks[str(path)][selector['page']]
                require(any(list(b[:4])==selector['rectangle'] and b[4]==text for b in blocks),
                        'nearby text/rectangle not an exact original PDF block')
            else:
                matches=[content for unit,content in original if unit['resource']==selector['resource']]
                require(len(matches)==1 and matches[0][selector['start_offset']:selector['end_offset']]==text,'nearby EPUB span differs')
        reader.read(record['figure_id'],record['source_revision'],record['privacy_scope'])
        count+=1
    require(reader.manifest['extraction']=='complete','original figure extraction pending frozen trial packet')
    require(count>0,'figure extraction has no occurrences')
    if failures or 'failure_counts' in reader.manifest:
        require(reader.manifest.get('failure_counts')==dict(failures),'manifest failure counts differ')
        require(reader.manifest['counts']['failed_figures']==sum(failures.values())
                and reader.manifest['counts']['figures_with_pixels']==count-sum(failures.values())
                and reader.manifest['counts']['figures']==count,'manifest figure counts differ')
    print(f'PASS: all {count} archive occurrences, {sum(failures.values())} located failures; scoped blob hashes verified')


def cpu_proof_gate():
    receipt=load(ROOT/'research/FP/units/P5F/cpu-proof-receipt.json')
    require(receipt['mode']=='cpu-proof-m2' and receipt['state']=='complete' and receipt['collection'] is None
            and receipt['model']=='google/embeddinggemma-2' and receipt['checkpoint']==GEMMA2_CHECKPOINT
            and receipt['dim']==768 and receipt['vision'] is True and receipt['occurrences']>0,
            'M2-four CPU embedding proof differs')
    from build_representation import M2
    proof=FigureReader(receipt['generation_manifest'])
    try:
        require(proof.manifest['proof_m2'] and proof.manifest['sha256']==receipt['generation_sha256'] and
                {Path(a['path']).stem for a in proof.manifest['original_assets']}==M2,'CPU proof did not use the M2 four')
        records=[json.loads(r[0]) for r in proof.db.execute('SELECT record FROM figures')]
        records=[r for r in records if not r.get('failure')]
        require(len(records)==receipt['occurrences'],'CPU proof occurrence count differs')
        require(file_hash(receipt['state_file'])==receipt['state_sha256'],'CPU vector-state hash differs')
        vectors=sqlite3.connect(Path(receipt['state_file']).resolve().as_uri()+'?mode=ro',uri=True)
        try:
            import numpy as np
            expected={(r['privacy_scope'],r['blob_sha256']) for r in records}
            rows=vectors.execute('SELECT scope,sha256,vector FROM vectors').fetchall()
            require(len(rows)==receipt['unique_vectors'] and {(r[0],r[1]) for r in rows}==expected,'CPU vectors do not cover unique scope/blob inputs')
            for _,_,raw in rows:
                vector=np.frombuffer(raw,dtype='<f4')
                require(vector.shape==(768,) and np.isfinite(vector).all() and np.isclose(np.linalg.norm(vector),1,atol=1e-5),
                        'CPU proof vector is not finite normalized 768 float32')
        finally:vectors.close()
    finally:proof.close()
    print('PASS: M2-four CPU image-embedding correctness proof')


def delivery_gate(reader):
    originals=load(ROOT/'research/FP/units/P5F/originals.json')
    required={o['source_id'] for o in originals}
    count=0;pages=0
    with EvidenceReader(representation=ROOT/'data/catalog-fp/representation.json') as evidence:
        for sid in sorted(required):
            rows=reader.db.execute('SELECT DISTINCT page_key FROM figures WHERE source_id=?',(sid,)).fetchall()
            require(rows,'trial source figure extraction is pending: '+sid)
            for key, in rows:
                records=[json.loads(r[0]) for r in reader.db.execute('SELECT record FROM figures WHERE source_id=? AND page_key=?',(sid,key))]
                first=records[0]['occurrence']['locator']
                for record in records:
                    evidence.figure_read(record['figure_id'],record['source_revision'],record['privacy_scope']);count+=1
                if first['kind']=='asset-bytes':continue
                locator = dict(kind='pdf-page',page=first['page']) if 'page' in first else dict(
                    kind='epub-resource',resource=first.get('parent_resource',first.get('resource')))
                delivered=reader.on_page(sid,locator)
                require({r['figure_occurrence_id'] for r in delivered}=={r['figure_id'] for r in records},'page delivery omitted occurrences')
                # Check every mapped text hit/read on that figure page.
                for mapping in reader.db.execute("SELECT * FROM locators WHERE source_id=? AND status='mapped'",(sid,)):
                    loc=json.loads(mapping['locator'])
                    mapped_key=str(loc['page']) if 'page' in loc else loc.get('resource')
                    if mapped_key != key: continue
                    result=evidence.read(chunk_id=mapping['chunk_id'])
                    hit=reader.enrich_hit({},chunk_id=mapping['chunk_id'],source_id=sid,
                                          content_sha256=mapping['content_sha256'],privacy_scope='owner-private')
                    require(result['figures']==delivered and hit['figures']==delivered,'text hit/evidence page delivery differs')
                pages+=1
    print(f'PASS: page delivery/read route for every trial-subject figure page ({pages} pages, {count} occurrences)')


def figure_search_exclusion_gate():
    from figure_search_exclusion import EXCLUSION_NAME, verify_record
    from figure_search_exposure import verify_default_exposure
    try:
        path=ROOT/'data/baseline'/EXCLUSION_NAME
        record=load(path)
        verify_record(record,root=ROOT)
        print('INFO: figure search exclusion record: '+str(path),flush=True)
        for checkout in dict.fromkeys((ROOT.resolve(),MAIN.resolve())):
            verify_default_exposure(checkout)
    except Exception as e:
        # A missing/malformed approval or an unavailable exposure probe is a FAIL,
        # never the generic runner's FileNotFoundError -> PENDING fallback.
        raise ValueError('figure search exclusion cannot be verified: '+str(e)) from e
    print('figure search: EXCLUDED, trial did not pass')


def main():
    failures=[];pending=[]
    def run(name,fn):
        try: fn()
        except FileNotFoundError as e:
            pending.append(name); print(f'PENDING: {name}: {e}')
        except (ConnectionError,TimeoutError,OSError) as e:
            pending.append(name); print(f'PENDING: {name}: {type(e).__name__}: {e}')
        except Exception as e:
            failures.append(name);print(f'FAIL: {name}: {type(e).__name__}: {e}')
    run('text live gate',text_gate)
    pointer=ROOT/'data/catalog-fp/representation.json'
    if not pointer.exists():
        pending.extend(['locators','occurrences','page delivery','permanent storage'])
        print('PENDING: new locator/figure generation and permanent storage')
    else:
        reader=None
        try:
            reader=FigureReader(pointer)
            run('original page/resource locators',lambda:locator_gate(reader))
            if reader.manifest['extraction']!='complete':
                pending.extend(['occurrences','page delivery']); print('PENDING: original occurrence extraction and trial-subject page delivery (frozen labels missing)')
            else:
                run('occurrences and blob hashes',lambda:figure_gate(reader))
                run('trial-subject page delivery',lambda:delivery_gate(reader))
            if reader.database.resolve().parent != (MAIN/'data/fp').resolve():
                pending.append('permanent storage');print('PENDING: generated database/blobs must be transferred and reverified in main data/fp')
            else:
                print('PASS: permanent generation/blob home')
        except Exception as e:
            failures.append('generation');print('FAIL: generation: '+str(e))
        finally:
            if reader:reader.close()
    run('frozen trial and Gary approval',lambda:validate_frozen(ROOT/'research/FP/units/P5F'))
    run('M2-four CPU image proof',cpu_proof_gate)
    run('figure search release exclusion',figure_search_exclusion_gate)
    print(f'REPRESENTATION: {"FAIL" if failures else "PENDING" if pending else "PASS"}; failed={failures}; pending={pending}')
    return 1 if failures else 2 if pending else 0


if __name__=='__main__':
    sys.exit(main())
