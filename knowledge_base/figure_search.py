"""Explicit figure-search callable. Ordinary search/index modules never import it."""
import json
import os
from pathlib import Path
import urllib.request

from .embedder import GEMMA2_CHECKPOINT, encode_texts, load_model


def figure_search(query: str, *, collection_receipt: str, privacy_scope: str,
                  limit: int = 10) -> list[dict]:
    """Opt-in separate image retrieval; caller supplies authenticated scope.

    The coordinator chooses a GPU-built receipt, never the text alias. This function
    only queries Qdrant. It neither builds collections nor updates their aliases.
    """
    if not query or not 1 <= limit <= 10 or privacy_scope not in ('owner-private','project-private'):
        raise ValueError('invalid figure query, scope or limit')
    record=json.loads(Path(collection_receipt).read_text())
    collection=record.get('collection','')
    if not (record['mode']=='gpu' and record['state']=='complete'
            and collection and collection.startswith('fp_gemma_images_p5f_')
            and record['model']=='google/embeddinggemma-2' and record['checkpoint']==GEMMA2_CHECKPOINT
            and record['dim']==768 and record['vision'] is True and record['gpu_window']):
        raise ValueError('a completed GPU image collection receipt is required')
    model=load_model('google/embeddinggemma-2', device='cpu')  # no GPU query side effect
    vector=encode_texts(model,'google/embeddinggemma-2',[query],True)[0]
    body=dict(query=vector,limit=limit,with_payload=True,
              filter=dict(must=[dict(key='record.privacy_scope',match=dict(value=privacy_scope)),
                                dict(key='fingerprint',match=dict(value=record['fingerprint']))]))
    base=os.environ.get('FP_QDRANT_URL','http://127.0.0.1:6333')
    request=urllib.request.Request(base.rstrip('/')+'/collections/'+collection+'/points/query',
        data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=60) as response:
        points=json.load(response)['result']['points']
    from .figures import FigureReader
    return [dict(score=p['score'],**FigureReader.summary(p['payload']['record'])) for p in points]
