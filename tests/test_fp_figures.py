"""Original-source, occurrence, privacy and recovery contract probes."""
import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path
import sys

import pymupdf
import pytest

from knowledge_base.figure_sources import exact_match, original_units
from knowledge_base.figures import FigureReader
from knowledge_base.figure_extract import extract_pdf, extract_epub

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts/fp'))


def test_exact_mapping_rejects_duplicate_and_altered_text():
    loc = {'kind':'pdf-page', 'page':1}
    assert exact_match('a  b', [(loc, 'a b')]) is None
    assert exact_match('same', [(loc, 'same same')]) is None
    assert exact_match('same', [(loc, 'same'), ({**loc, 'page':2}, 'same')]) is None
    assert exact_match('exact', [(loc, 'prefix exact suffix')]) == loc


def test_epub_spine_offset_and_repeated_image_occurrences(tmp_path):
    path = tmp_path/'book.epub'
    import io
    from PIL import Image
    buf = io.BytesIO(); Image.new('RGB', (100, 100), 'red').save(buf, format='PNG')
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('META-INF/container.xml', '<container><rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
        z.writestr('OPS/book.opf', '<package xmlns="urn:opf"><manifest><item id="a" href="a.xhtml"/></manifest><spine><itemref idref="a"/></spine></package>')
        z.writestr('OPS/a.xhtml', '<html><body>Before<figure><img src="i.png"/><figcaption>Figure 1.1 pixels</figcaption></figure><img src="i.png"/>After</body></html>')
        z.writestr('OPS/i.png', buf.getvalue())
    units = list(original_units(path))
    loc = exact_match('Before', units)
    assert units[0][1][loc['start_offset']:loc['end_offset']] == 'Before'
    rows = list(extract_epub(path))
    assert len(rows) == 2
    assert rows[0]['locator']['occurrence'] != rows[1]['locator']['occurrence']
    assert rows[0]['bytes'] == rows[1]['bytes']
    assert rows[0]['caption_status'] == 'linked'


def test_pdf_reused_pixels_retain_both_rotated_occurrences(tmp_path):
    import io
    from PIL import Image
    buf = io.BytesIO(); Image.new('RGB', (100, 100), 'blue').save(buf, format='PNG')
    path = tmp_path/'book.pdf'
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((20, 20), 'Exact source text')
        xref = page.insert_image(pymupdf.Rect(30, 40, 130, 140), stream=buf.getvalue())
        page.insert_image(pymupdf.Rect(180, 40, 280, 140), xref=xref)
        page.set_rotation(90)
        doc.save(path)
    rows = list(extract_pdf(path))
    assert len(rows) == 2
    assert rows[0]['locator']['rotation'] == 90
    assert rows[0]['locator']['rectangle'] != rows[1]['locator']['rectangle']
    assert rows[0]['bytes'] == rows[1]['bytes']
    assert rows[0]['caption_status'] == 'not found'


def test_reader_hash_and_privacy_guards(tmp_path):
    home = tmp_path
    blob = b'pixels'; sha = hashlib.sha256(blob).hexdigest()
    rel = f'figures/owner-private/{sha}.png'
    (home/rel).parent.mkdir(parents=True); (home/rel).write_bytes(blob)
    record = dict(figure_id='f', source_id='s', source_revision='sha256:a',
                  privacy_scope='owner-private', blob_path=rel, blob_sha256=sha,
                  occurrence=dict(caption='', caption_status='not found', locator={'kind':'pdf-page', 'page':1}, nearby_spans=[]))
    db = sqlite3.connect(home/'g.sqlite')
    db.execute('CREATE TABLE figures(figure_id,source_id,page_key,privacy_scope,record)')
    db.execute('INSERT INTO figures VALUES (?,?,?,?,?)', ('f','s','1','owner-private',json.dumps(record)))
    db.commit(); db.close()
    manifest = home/'manifest.json'
    manifest.write_text(json.dumps(dict(home=str(home), database='g.sqlite',sha256=hashlib.sha256((home/'g.sqlite').read_bytes()).hexdigest())))
    reader = FigureReader(manifest)
    assert reader.on_page('s',{'kind':'pdf-page','page':1})[0]['blob_sha256'] == sha
    with pytest.raises(KeyError): reader.read('f','sha256:a','project-private')
    with pytest.raises(ValueError, match='revision'): reader.read('f','sha256:b','owner-private')
    (home/rel).write_bytes(b'corrupt')
    with pytest.raises(ValueError, match='hash'): reader.read('f','sha256:a','owner-private')
    reader.close()


def test_gpu_job_refuses_without_window_before_creating_state(tmp_path):
    from argparse import Namespace
    from embed_figures import run
    args=Namespace(cpu_proof_m2=False,gpu_window=None,window_record=None,state=tmp_path/'state.sqlite')
    with pytest.raises(ValueError,match='--gpu-window'):
        run(args)
    assert not args.state.exists()


def test_disagreement_cannot_be_resolved_by_averaging():
    from score_figure_trial import reconciled_score
    assert [reconciled_score(a,b) for a,b in [(1,0),(0,1),(0,0),(1,1)]] == [0,0,0,1]


def test_blob_resume_reuses_bytes_and_detects_corruption(tmp_path):
    from build_representation import store_blob
    path,sha=store_blob(tmp_path,'owner-private',b'pixels')
    before=(tmp_path/path).stat().st_mtime_ns
    assert store_blob(tmp_path,'owner-private',b'pixels') == (path,sha)
    assert (tmp_path/path).stat().st_mtime_ns == before
    other,_=store_blob(tmp_path,'project-private',b'pixels')
    assert path != other
    (tmp_path/path).write_bytes(b'corrupt')
    with pytest.raises(ValueError,match='corrupt'):
        store_blob(tmp_path,'owner-private',b'pixels')


def test_new_generation_rolls_back_interrupted_asset_and_resumes(tmp_path,monkeypatch):
    import zlib
    from argparse import Namespace
    import build_representation as builder
    import trial_packet
    source=dict(source_id='book:test',source_revision='sha256:frozen',privacy_scope='owner-private')
    main=tmp_path/'main';path=main/'knowledge-base/advanced-ml/test.pdf';path.parent.mkdir(parents=True)
    with pymupdf.open() as doc:
        page=doc.new_page();page.insert_text((20,20),'Exact text');doc.save(path)
    text=list(original_units(path))[0][1]
    old=tmp_path/'catalog.sqlite';db=sqlite3.connect(old)
    db.execute('CREATE TABLE chunks(chunk_id,source_id,role,parent_id,collection,point_id,content_sha256,locator,status,reason,text,source_revision,source_hash)')
    db.execute('INSERT INTO chunks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',('c','book:test','parent','c','v10',None,
        hashlib.sha256(text.encode()).hexdigest(),json.dumps(dict(kind='legacy-chunk',chunk_id='c',parent_id='c',page_mapping='not found')),
        'not found','none',zlib.compress(text.encode()),'sha256:frozen','frozen'))
    db.commit();db.close();original=old.read_bytes()
    def connect(*_):
        result=sqlite3.connect(old.resolve().as_uri()+'?mode=ro',uri=True);result.row_factory=sqlite3.Row;return result
    monkeypatch.setattr(builder,'connect',connect)
    monkeypatch.setattr(builder,'data_dir',lambda:tmp_path)
    monkeypatch.setattr(builder,'load',lambda p: [source] if Path(p).name=='registry.json' else json.loads(Path(p).read_text()))
    monkeypatch.setattr(trial_packet,'validate_frozen',lambda *a,**kw:None)
    published=[];monkeypatch.setattr(builder,'write',lambda p,v:published.append(v))
    monkeypatch.setattr(builder,'run_source',lambda job,budget:builder.extract_source(job,lambda _:None,budget.tick))
    def interrupted(_):
        raise TimeoutError('injected asset interruption')
        yield
    monkeypatch.setattr(builder,'extract_pdf',interrupted)
    args=Namespace(generation='new',home=tmp_path/'home',main=main,extract=True,proof_m2=False,max_seconds=14400,activate=False)
    for _ in range(2):
        with pytest.raises(TimeoutError):builder.build(args)
        state=sqlite3.connect(args.home/'new.working.sqlite')
        assert state.execute('SELECT count(*) FROM done').fetchone()[0]==0
        assert state.execute('SELECT count(*) FROM locators').fetchone()[0]==0
        state.close();assert old.read_bytes()==original
    monkeypatch.setattr(builder,'extract_pdf',lambda _:iter([]))
    assert builder.build(args)==0
    assert published[-1]['counts']['mapped']==1
    assert old.read_bytes()==original
    # Simulate the missing versioned manifest (write was captured above), then
    # recover publication from the receipt without modifying the completed DB.
    completed=(args.home/'new.sqlite').read_bytes()
    assert builder.build(args)==0
    assert (args.home/'new.sqlite').read_bytes()==completed


def test_gate_rechecks_metrics_and_live_alias(monkeypatch):
    import check_representation as checker
    gate=json.loads((checker.ROOT/'data/bench/gate-v11.json').read_text())
    monkeypatch.setattr(checker,'load',lambda _:gate)
    def service(route):
        if route=='aliases':return dict(aliases=[dict(alias_name='developer_knowledge',collection_name='developer_knowledge_v11')])
        return dict(points_count=gate['points'],config=dict(params=dict(vectors=dict(dense=dict(size=768)))))
    monkeypatch.setattr(checker,'qdrant',service)
    checker.text_gate()
    gate['candidate_metrics']['hard']['ndcg']=0
    with pytest.raises(ValueError,match='metrics'):checker.text_gate()
    gate['verdict']='FAIL'
    with pytest.raises(checker.Pending):checker.text_gate()


def test_pdf_nearby_blocks_preserve_multicolumn_layout(tmp_path,monkeypatch):
    import io
    from PIL import Image
    import check_representation as checker
    from build_representation import store_blob
    from knowledge_base.figure_sources import file_hash
    buf=io.BytesIO();Image.new('RGB',(100,100),'green').save(buf,format='PNG')
    path=tmp_path/'book.pdf'
    with pymupdf.open() as doc:
        page=doc.new_page()
        page.insert_textbox(pymupdf.Rect(20,20,150,80),'left column\nnext line',fontsize=12)
        page.insert_textbox(pymupdf.Rect(200,20,350,80),'right column\nnext line',fontsize=12)
        page.insert_image(pymupdf.Rect(30,90,130,190),stream=buf.getvalue());doc.save(path)
    candidate=next(extract_pdf(path));member='sha256:'+file_hash(path)
    relative,sha=store_blob(tmp_path,'owner-private',candidate['bytes'])
    record=dict(schema_version='archive-image-record/v1',source_id='book:test',source_revision=member,
        privacy_scope='owner-private',figure_id='f',member_id=member,blob_path=relative,blob_sha256=sha,
        producing_revision='test',occurrence=dict(figure_id='f',member_id=member,asset_id=member,image_asset_id='sha256:'+sha,
            locator=candidate['locator'],caption=candidate['caption'],caption_status=candidate['caption_status'],
            nearby_spans=[dict(asset_id=member,locator=s['locator']) for s in candidate['nearby']]))
    db=sqlite3.connect(tmp_path/'g.sqlite')
    db.executescript('CREATE TABLE assets(path,source_id,sha256,record);CREATE TABLE figures(figure_id,source_id,page_key,privacy_scope,record);CREATE TABLE nearby(figure_id,locator,text);')
    monkeypatch.setattr(checker,'MAIN',tmp_path)
    asset=dict(path=path.name,source_id='book:test',sha256=member[7:],privacy_scope='owner-private')
    db.execute('INSERT INTO assets VALUES (?,?,?,?)',(str(path),'book:test',member[7:],json.dumps(asset)))
    db.execute('INSERT INTO figures VALUES (?,?,?,?,?)',('f','book:test','1','owner-private',json.dumps(record)))
    db.executemany('INSERT INTO nearby VALUES (?,?,?)',[('f',json.dumps(n['locator']),n['text']) for n in candidate['nearby']])
    db.commit();db.close()
    pointer=tmp_path/'m.json';pointer.write_text(json.dumps(dict(home=str(tmp_path),database='g.sqlite',sha256=file_hash(tmp_path/'g.sqlite'),extraction='complete')))
    reader=FigureReader(pointer)
    try:checker.figure_gate(reader)
    finally:reader.close()


def test_storage_manifest_cannot_disguise_an_external_database(tmp_path):
    pointer=tmp_path/'m.json'
    pointer.write_text(json.dumps(dict(home=str(tmp_path/'permanent'),database=str(tmp_path/'outside.sqlite'),sha256='a'*64)))
    with pytest.raises(ValueError,match='escapes'):FigureReader(pointer)


def test_cpu_budget_charges_failed_and_resumed_invocations(tmp_path,monkeypatch):
    import build_representation as builder
    import source_process
    now=[0.0];monkeypatch.setattr(source_process,'cpu_seconds',lambda:now[0])
    first=builder.CpuBudget(tmp_path,'g',10);first.tick();now[0]=4;first.finish()
    second=builder.CpuBudget(tmp_path,'g',10);second.tick();now[0]=10
    with pytest.raises(TimeoutError):second.tick()
    second.finish()
    assert json.loads((tmp_path/'g.cpu-time.json').read_text())['charged_seconds']==10


def test_expired_booking_during_setup_never_loads_cuda(tmp_path,monkeypatch):
    from argparse import Namespace
    from types import SimpleNamespace
    import embed_figures as job
    monkeypatch.setenv('KB_DEVICE','cpu')
    checks=[];loaded=[]
    def window(*args):
        checks.append(1)
        if len(checks)>1:raise ValueError('expired during setup')
    monkeypatch.setattr(job,'check_window',window)
    monkeypatch.setattr(job,'validate_frozen',lambda *a,**kw:None)
    fake=SimpleNamespace(manifest={'extraction':'complete','sha256':'generation'},
        db=SimpleNamespace(execute=lambda _: [(json.dumps({'figure_id':'f'}),)]))
    monkeypatch.setattr(job,'FigureReader',lambda _:fake)
    monkeypatch.setattr(job,'load_model',lambda *a,**kw:loaded.append(True))
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace(set_num_threads=lambda _:None,cuda=SimpleNamespace(is_available=lambda:True)))
    args=Namespace(cpu_proof_m2=False,gpu_window='booked',window_record=tmp_path/'w.json',
                   manifest=tmp_path/'m.json',state=tmp_path/'vectors.sqlite',receipt=tmp_path/'receipt.json')
    with pytest.raises(ValueError,match='expired during setup'):job.run(args)
    assert checks==[1,1] and loaded==[]


def test_vision_is_explicit_and_figure_queries_can_force_cpu(monkeypatch):
    from types import SimpleNamespace
    from knowledge_base.embedder import load_model
    calls=[]
    class FakeModel:
        prompts={'SearchQuery':'task: search result | query: ','Document':'title: none | text: '}
        def eval(self):return self
    def constructor(*a,**kw):calls.append(kw);return FakeModel()
    monkeypatch.setitem(sys.modules,'sentence_transformers',SimpleNamespace(SentenceTransformer=constructor))
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace(float32='float32',cuda=SimpleNamespace(is_available=lambda:True)))
    monkeypatch.setenv('KB_DEVICE','cuda')
    load_model('google/embeddinggemma-2',device='cpu')
    load_model('google/embeddinggemma-2',vision=True,device='cpu')
    assert calls[0]['device']==calls[1]['device']=='cpu'
    assert calls[0]['config_kwargs']=={'audio_config':None,'vision_config':None}
    assert calls[1]['config_kwargs']=={'audio_config':None}


def test_captioned_pdf_fragments_are_rendered_as_one_composite(tmp_path):
    import io
    from PIL import Image
    pixels=io.BytesIO();Image.new('RGB',(100,100),'orange').save(pixels,format='PNG')
    path=tmp_path/'composite.pdf'
    with pymupdf.open() as doc:
        page=doc.new_page()
        page.insert_image(pymupdf.Rect(30,80,130,180),stream=pixels.getvalue())
        page.insert_image(pymupdf.Rect(170,80,270,180),stream=pixels.getvalue())
        page.insert_text((30,230),'Figure 1.1 Two visual panels in one figure',fontsize=12)
        doc.save(path)
    rows=list(extract_pdf(path))
    assert len(rows)==1 and rows[0]['caption_status']=='linked'
    assert rows[0]['locator']['rectangle']==[30,80,270,180]
    with Image.open(io.BytesIO(rows[0]['bytes'])) as image:assert image.size==(480,200)
