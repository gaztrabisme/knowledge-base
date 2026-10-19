"""Resumable isolated Gemma image collection job. No text writes or aliases.

GPU execution requires both --gpu-window and a coordinator-supplied booking record.
CPU proof mode accepts only the M2 four and does not contact Qdrant.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import socket
import sqlite3
import sys
import time
import uuid

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from knowledge_base.figures import FigureReader
from knowledge_base.figure_sources import file_hash
from knowledge_base.embedder import GEMMA2_CHECKPOINT, encode_figure, load_model
from catalog_io import ROOT, canonical, qdrant, write
from build_representation import M2
from trial_packet import validate_frozen

COLLECTION = 'fp_gemma_images_p5f'
MODEL = 'google/embeddinggemma-2'


def check_window(window_id, record_path):
    if not window_id:
        raise ValueError('GPU job refuses to start without --gpu-window <id>')
    if not record_path:
        raise ValueError('GPU job also requires --window-record with the actual booking')
    record = json.loads(Path(record_path).read_text())
    now = datetime.now(timezone.utc)
    start = datetime.fromisoformat(record['starts_at'])
    end = datetime.fromisoformat(record['ends_at'])
    if not (record['id'] == window_id and record['booked_with'] == 'Bob'
            and record['coordinator_approved'] is True and record['host'] == 'bppc'
            and start.tzinfo and end.tzinfo and start <= now < end
            and socket.gethostname().split('.')[0].lower().split('-')[0] == 'bppc'):
        raise ValueError('GPU window is unbooked, expired or for another host')
    return record


def run(args):
    if args.cpu_proof_m2:
        if args.gpu_window:
            raise ValueError('CPU proof and GPU window modes are exclusive')
        os.environ.update(KB_DEVICE='cpu',CUDA_VISIBLE_DEVICES='')
    else:
        check_window(args.gpu_window,args.window_record)
        os.environ['KB_DEVICE']='cuda'
    validate_frozen(ROOT/'research/FP/units/P5F', require_approval=not args.cpu_proof_m2,
                    verify_originals=args.cpu_proof_m2)
    reader = FigureReader(args.manifest)
    manifest = reader.manifest
    if manifest['extraction'] != 'complete':
        raise ValueError('figure extraction is pending')
    if args.cpu_proof_m2 and (not manifest['proof_m2'] or
            {Path(a['path']).stem for a in manifest['original_assets']} != M2):
        raise ValueError('CPU correctness run is restricted to the M2 four')
    rows = [record for (encoded,) in reader.db.execute('SELECT record FROM figures ORDER BY figure_id')
            if not (record := json.loads(encoded)).get('failure')]
    if not rows:
        raise ValueError('no figures to embed')
    fingerprint = hashlib.sha256(canonical(dict(generation=manifest['sha256'],model=MODEL,
        checkpoint=GEMMA2_CHECKPOINT,dim=768,dtype='float32',vision=True,
        implementation=[file_hash(Path(__file__)),file_hash(ROOT/'knowledge_base/embedder.py')],
        packages={name:importlib.metadata.version(name) for name in ('sentence-transformers','transformers','torch','pillow','numpy')},
        collection=COLLECTION,mode='cpu-proof' if args.cpu_proof_m2 else 'gpu'))).hexdigest()
    args.state.parent.mkdir(parents=True,exist_ok=True)
    state = sqlite3.connect(args.state)
    state.executescript('CREATE TABLE IF NOT EXISTS meta(key PRIMARY KEY,value); CREATE TABLE IF NOT EXISTS vectors(scope,sha256,vector,PRIMARY KEY(scope,sha256));')
    prior=state.execute("SELECT value FROM meta WHERE key='fingerprint'").fetchone()
    if prior and prior[0] != fingerprint:
        raise ValueError('resume model/generation differs')
    state.execute('INSERT OR IGNORE INTO meta VALUES (?,?)',('fingerprint',fingerprint));state.commit()
    import numpy as np
    from PIL import Image
    import torch
    torch.set_num_threads(8)
    if not args.cpu_proof_m2 and not torch.cuda.is_available():
        raise ValueError('booked GPU is unavailable; no CPU fallback for the full run')
    start=time.monotonic()
    if not args.cpu_proof_m2:
        check_window(args.gpu_window,args.window_record)
    model=load_model(MODEL,vision=True,device='cpu' if args.cpu_proof_m2 else 'cuda')
    for row in rows:
        if not args.cpu_proof_m2:
            check_window(args.gpu_window,args.window_record)
        reader.read(row['figure_id'],row['source_revision'],row['privacy_scope'])
        key=(row['privacy_scope'],row['blob_sha256'])
        previous=state.execute('SELECT vector FROM vectors WHERE scope=? AND sha256=?',key).fetchone()
        if previous:
            vec=np.frombuffer(previous[0],dtype='<f4')
            if vec.shape != (768,) or not np.isfinite(vec).all() or not np.isclose(np.linalg.norm(vec),1,atol=1e-5):
                raise ValueError('corrupt resumed vector')
            continue
        with Image.open(reader.home/row['blob_path']) as image:
            vec=encode_figure(model,image.convert('RGB'))
        with state:
            state.execute('INSERT INTO vectors VALUES (?,?,?)',(*key,vec.astype('<f4').tobytes()))
    if not args.cpu_proof_m2:
        from urllib.error import HTTPError
        # Immutable fingerprinted collection name prevents resuming into another run.
        collection=COLLECTION+'_'+fingerprint[:12]
        try:
            info=qdrant('collections/'+collection)
            vectors=info['config']['params']['vectors']
            if vectors['size'] != 768 or vectors['distance'] != 'Cosine':
                raise ValueError('image collection config differs')
        except HTTPError as error:
            if error.code != 404: raise
            put('collections/'+collection,dict(vectors=dict(size=768,distance='Cosine')))
        for start_index in range(0,len(rows),64):
            check_window(args.gpu_window,args.window_record)
            points=[]
            for row in rows[start_index:start_index+64]:
                raw=state.execute('SELECT vector FROM vectors WHERE scope=? AND sha256=?',
                    (row['privacy_scope'],row['blob_sha256'])).fetchone()[0]
                points.append(dict(id=str(uuid.uuid5(uuid.NAMESPACE_URL,row['figure_id'])),
                    vector=np.frombuffer(raw,dtype='<f4').tolist(),payload=dict(record=row,fingerprint=fingerprint)))
            put('collections/'+collection+'/points?wait=true',dict(points=points))
        if qdrant('collections/'+collection)['points_count'] != len(rows):
            raise ValueError('image collection point count differs')
    else:
        collection=None
    result=dict(schema_version='fp/image-collection@1',state='complete',model=MODEL,
        checkpoint=GEMMA2_CHECKPOINT,dim=768,dtype='float32',vision=True,collection=collection,
        generation_sha256=manifest['sha256'],fingerprint=fingerprint,occurrences=len(rows),
        unique_vectors=state.execute('SELECT count(*) FROM vectors').fetchone()[0],
        gpu_window=args.gpu_window,mode='cpu-proof-m2' if args.cpu_proof_m2 else 'gpu',
        generation_manifest=str(args.manifest.resolve()),state_file=str(args.state.resolve()),
        elapsed_seconds=time.monotonic()-start,state_sha256=None)
    state.close();reader.close();result['state_sha256']=file_hash(args.state)
    write(args.receipt,result)
    return result


def put(route,body):
    import urllib.request
    base=os.environ.get('FP_QDRANT_URL','http://127.0.0.1:6333')
    if not route.startswith('collections/'+COLLECTION+'_'):
        raise ValueError('refusing write outside the isolated image collection')
    request=urllib.request.Request(base.rstrip('/')+'/'+route,data=canonical(body),
                                  headers={'Content-Type':'application/json'},method='PUT')
    with urllib.request.urlopen(request,timeout=60) as response:
        return json.load(response)['result']


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--state',type=Path,required=True)
    ap.add_argument('--receipt',type=Path,required=True)
    ap.add_argument('--gpu-window')
    ap.add_argument('--window-record',type=Path)
    ap.add_argument('--cpu-proof-m2',action='store_true')
    args=ap.parse_args()
    try:
        print(json.dumps(run(args)))
    except (OSError,ValueError,KeyError,TypeError) as error:
        ap.exit(2,'PENDING: '+str(error)+'\n')
