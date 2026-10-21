"""Real image/SQLite paths with fake Gemma encoding and read-only Qdrant."""
import io
import json
from pathlib import Path
import sqlite3
import sys
from argparse import Namespace

import numpy as np
from PIL import Image
import pymupdf
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/fp'))
from figure_trial_io import sha, write
from figure_trial_tools import FIGURE_COLLECTION, TrialTools
from knowledge_base.embedder import GEMMA2_CHECKPOINT


@pytest.fixture
def tools_fixture(tmp_path, monkeypatch):
    home = tmp_path / 'packet'
    home.mkdir()
    path = tmp_path / 'original.pdf'
    with pymupdf.open() as doc:
        doc.new_page(width=100, height=120).insert_text((10, 20), 'Preserved text')
        doc.save(path)
    digest = sha(path)
    write(home / 'originals.json', [dict(source_id='book:test', sha256=digest, path=str(path))])
    data = tmp_path / 'data'
    data.mkdir()
    records = []
    for i, color in enumerate(('red', 'blue')):
        buf = io.BytesIO()
        Image.new('RGB', (32 + i, 24), color).save(buf, format='PNG')
        from hashlib import sha256
        blob_sha = sha256(buf.getvalue()).hexdigest()
        relative = f'figures/owner-private/{blob_sha}.png'
        (data / relative).parent.mkdir(parents=True, exist_ok=True)
        (data / relative).write_bytes(buf.getvalue())
        records.append(dict(figure_id=f'figure:{i}', source_id='book:test', source_revision='sha256:' + digest,
            blob_path=relative, blob_sha256=blob_sha, privacy_scope='owner-private',
            occurrence=dict(caption='Figure', caption_status='linked', nearby_spans=[],
                            locator=dict(kind='pdf-page', page=1, rectangle=[10, 20, 50, 80]))))
    db = sqlite3.connect(data / 'figures.sqlite')
    db.executescript('CREATE TABLE figures(figure_id,source_id,page_key,privacy_scope,record); CREATE TABLE nearby(figure_id,text);')
    for record in records:
        db.execute('INSERT INTO figures VALUES (?,?,?,?,?)', (record['figure_id'], 'book:test', '1', 'owner-private', json.dumps(record)))
    db.commit()
    db.close()
    manifest = tmp_path / 'manifest.json'
    write(manifest, dict(home=str(data), database='figures.sqlite', sha256=sha(data / 'figures.sqlite'),
                         original_assets=[dict(source_id='book:test', path=str(path), sha256=digest)]))
    state = tmp_path / 'vectors.sqlite'
    db = sqlite3.connect(state)
    db.executescript('CREATE TABLE meta(key PRIMARY KEY,value); CREATE TABLE vectors(scope,sha256,vector,PRIMARY KEY(scope,sha256));')
    db.execute('INSERT INTO meta VALUES (?,?)', ('fingerprint', 'f' * 64))
    for i, record in enumerate(records):
        db.execute('INSERT INTO vectors VALUES (?,?,?)', ('owner-private', record['blob_sha256'], np.eye(2, 768, dtype='<f4')[i].tobytes()))
    db.commit()
    db.close()
    receipt = dict(mode='gpu', state='complete', vision=True, model='google/embeddinggemma-2',
        checkpoint=GEMMA2_CHECKPOINT, dim=768, collection=FIGURE_COLLECTION,
        generation_sha256=sha(data / 'figures.sqlite'), state_sha256=sha(state), fingerprint='f' * 64,
        unique_vectors=2, occurrences=2, gpu_window='fake')
    write(home / 'gpu-receipt.json', receipt)
    gate = tmp_path / 'gate.json'
    write(gate, dict(verdict='PASS', collection='developer_knowledge_v11', points=1, snapshot={'sha256': 's' * 64},
                     embedder={'model': 'google/embeddinggemma-2', 'checkpoint': GEMMA2_CHECKPOINT}))
    loaded = []
    def load_model(*args, **kwargs):
        loaded.append((args, kwargs))
        return object()
    monkeypatch.setattr('knowledge_base.embedder.load_model', load_model)
    monkeypatch.setattr('knowledge_base.embedder.encode_texts', lambda *_a: [np.eye(1, 768, dtype=np.float32)[0].tolist()])
    class Evidence:
        def __init__(self, **_):
            pass
        def read(self, **_):
            return dict(source_id='book:test', source_revision='sha256:catalog', locator={'kind': 'pdf-page', 'page': 1}, content='Preserved text')
        def __exit__(self):
            pass
    monkeypatch.setattr('knowledge_base.evidence.EvidenceReader', Evidence)
    requests = []
    def service(url, body=None, **_):
        requests.append((url, body))
        figure = FIGURE_COLLECTION in url
        if url.endswith('/query'):
            if figure:
                payload = dict(fingerprint='f' * 64, record=records[0])
            else:
                assert body['using'] == 'dense'
                payload = dict(child_id='chunk', child_text='Preserved text')
            return {'result': {'points': [dict(id='point', score=1., payload=payload)]}}
        return {'result': dict(points_count=2 if figure else 1, config={'params': {'vectors': {'size': 768} if figure else {'dense': {'size': 768}}}})}
    monkeypatch.setattr('figure_trial_tools.request_json', service)
    args = Namespace(manifest=manifest, packet_dir=home, original_root=None, text_gate=gate,
        text_qdrant_url='http://fake-text.invalid', figure_qdrant_url=None, figure_state=state)
    return args, records, loaded, requests


@pytest.mark.parametrize('mode', ['sqlite', 'qdrant'])
def test_real_pixels_and_both_figure_indexes_match_frozen_receipt(tools_fixture, mode):
    args, records, loaded, requests = tools_fixture
    if mode == 'qdrant':
        args.figure_state, args.figure_qdrant_url = None, 'http://fake-figures.invalid'
    backend = TrialTools(args)
    try:
        assert backend.identity['mode'] == mode
        assert backend.identity['sha256'] == json.loads((args.packet_dir / 'gpu-receipt.json').read_text())['state_sha256']
        assert len(loaded) == 1
        hits = backend.invoke('figure_search', {'query': 'visible', 'limit': 1}, 1)['results']
        assert hits[0]['figure_occurrence_id'] == 'figure:0' and hits[0]['source_revision'] == records[0]['source_revision']
        text = backend.invoke('text_search', {'query': 'visible', 'limit': 1}, 1)
        assert text['results'][0]['point_id'] == 'point' and text['results'][0]['chunk_id'] == 'chunk'
        page = backend.invoke('page_read', {'source_id': 'book:test', 'page': 1}, 1)
        assert (page['image']['width'], page['image']['height']) == (200, 240)
        figure = backend.invoke('figure_read', {'figure_occurrence_id': 'figure:0', 'source_revision': records[0]['source_revision']}, 1)
        assert (figure['image']['width'], figure['image']['height']) == (32, 24)
        assert all(body is None or url.endswith('/query') for url, body in requests)
    finally:
        backend.close()


@pytest.mark.parametrize('corruption', ['bytes', 'fingerprint', 'vector'])
def test_state_hash_fingerprint_and_vector_validation(tools_fixture, corruption):
    args, _, loaded, _ = tools_fixture
    receipt_path = args.packet_dir / 'gpu-receipt.json'
    receipt = json.loads(receipt_path.read_text())
    if corruption == 'bytes':
        with args.figure_state.open('ab') as stream:
            stream.write(b'altered')
    else:
        with sqlite3.connect(args.figure_state) as db:
            if corruption == 'fingerprint':
                db.execute("UPDATE meta SET value='wrong'")
            else:
                db.execute('UPDATE vectors SET vector=?', (np.full(768, np.nan, dtype='<f4').tobytes(),))
        receipt['state_sha256'] = sha(args.figure_state)
        write(receipt_path, receipt)
    with pytest.raises(ValueError, match='hash|fingerprint|vector'):
        TrialTools(args)
    assert loaded == []


def test_text_hit_rejects_live_content_drift(tools_fixture):
    args, _, _, _ = tools_fixture
    backend = TrialTools(args)
    original = backend.qdrant
    def changed(base, route, body=None, timeout=60):
        response = original(base, route, body, timeout)
        response['points'][0]['payload']['child_text'] = 'Changed'
        return response
    backend.qdrant = changed
    try:
        with pytest.raises(ValueError, match='live text bytes'):
            backend.invoke('text_search', {'query': 'x'}, 1)
    finally:
        backend.close()
