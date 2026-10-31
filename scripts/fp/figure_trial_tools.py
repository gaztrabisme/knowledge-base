"""Read-only Gemma retrieval and preserved pixels for the answer runner."""
import base64
import hashlib
import io
import json
from pathlib import Path
import sqlite3

from figure_trial_io import load, request_json, sha

TEXT_COLLECTION = 'developer_knowledge_v11'
FIGURE_COLLECTION = 'fp_gemma_images_p5f_978efe96a982'


def image_content(raw):
    """Decode fully inside the timed tool operation; never resize native rasters."""
    from PIL import Image
    with Image.open(io.BytesIO(raw)) as image:
        image.load()
        size = image.size
        output = io.BytesIO()
        image.save(output, format='PNG')
    return {'url': 'data:image/png;base64,' + base64.b64encode(output.getvalue()).decode(),
            'width': size[0], 'height': size[1]}


class TrialTools:
    def __init__(self, args):
        self.figures = self.evidence = self.state = None
        try:
            self._initialize(args)
        except BaseException:
            self.close()
            raise

    def _initialize(self, args):
        from knowledge_base.embedder import GEMMA2_CHECKPOINT, encode_texts, load_model
        from knowledge_base.evidence import EvidenceReader
        from knowledge_base.figures import FigureReader
        from catalog_io import MAIN

        self.figures = FigureReader(args.manifest)
        self.evidence = EvidenceReader(representation=args.manifest)
        self.receipt = load(args.packet_dir / 'gpu-receipt.json')
        r = self.receipt
        if not (r['mode'] == 'gpu' and r['state'] == 'complete' and r['vision'] is True
                and r['collection'] == FIGURE_COLLECTION and r['dim'] == 768
                and r['model'] == 'google/embeddinggemma-2' and r['checkpoint'] == GEMMA2_CHECKPOINT
                and r['generation_sha256'] == self.figures.manifest['sha256']):
            raise ValueError('figure receipt/model/generation differs from frozen collection')
        self.text_url = args.text_qdrant_url.rstrip('/')
        self.figure_url = (args.figure_qdrant_url or '').rstrip('/')
        gate = load(args.text_gate)
        if not (gate['verdict'] == 'PASS' and gate['collection'] == TEXT_COLLECTION
                and gate['embedder']['model'] == 'google/embeddinggemma-2'
                and gate['embedder']['checkpoint'] == GEMMA2_CHECKPOINT):
            raise ValueError('passed Gemma text snapshot required')
        info = self.qdrant(self.text_url, 'collections/' + TEXT_COLLECTION)
        vectors = info['config']['params']['vectors']
        self.text_using = None if 'size' in vectors else 'dense'
        if (vectors if self.text_using is None else vectors['dense'])['size'] != 768 or info['points_count'] != gate['points']:
            raise ValueError('live text count/dimension differs from passed snapshot')
        self.text_snapshot = gate['snapshot']['sha256']
        self.identity = dict(collection=r['collection'], sha256=r['state_sha256'],
                             receipt_sha256=sha(args.packet_dir / 'gpu-receipt.json'),
                             generation_sha256=r['generation_sha256'], fingerprint=r['fingerprint'])
        self.state = None
        if args.figure_state:
            self._load_state(args.figure_state)
            self.identity.update(mode='sqlite', path=str(args.figure_state.resolve()))
        else:
            info = self.qdrant(self.figure_url, 'collections/' + r['collection'])
            if info['points_count'] != r['occurrences'] or info['config']['params']['vectors']['size'] != 768:
                raise ValueError('live figure collection count/dimension differs')
            descriptor = json.dumps(dict(collection=r['collection'], points_count=info['points_count'],
                                         vectors=info['config']['params']['vectors']), sort_keys=True).encode()
            self.identity.update(mode='qdrant', url=self.figure_url,
                                 descriptor_sha256=hashlib.sha256(descriptor).hexdigest())
        self.originals = {}
        root = args.original_root or MAIN
        for asset in self.figures.manifest['original_assets']:
            self.originals.setdefault(asset['source_id'], (root / asset['path'], asset['sha256']))
        for asset in load(args.packet_dir / 'originals.json'):
            self.originals[asset['source_id']] = (Path(asset['path']), asset['sha256'])
        # Warm the identical query encoder outside both timed arms. No answer call.
        self.model = load_model('google/embeddinggemma-2', device='cpu')
        self.encode = lambda query: encode_texts(self.model, 'google/embeddinggemma-2', [query], True)[0]

    @staticmethod
    def qdrant(base, route, body=None, timeout=60):
        return request_json(base + '/' + route, body, timeout=timeout)['result']

    def _load_state(self, path):
        import numpy as np
        if sha(path) != self.receipt['state_sha256']:
            raise ValueError('figure state hash differs from GPU receipt')
        self.state = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)
        if self.state.execute("SELECT value FROM meta WHERE key='fingerprint'").fetchone() != (self.receipt['fingerprint'],):
            raise ValueError('figure state fingerprint differs')
        vectors = {(scope, digest): np.frombuffer(raw, dtype='<f4')
                   for scope, digest, raw in self.state.execute('SELECT scope,sha256,vector FROM vectors')}
        if len(vectors) != self.receipt['unique_vectors']:
            raise ValueError('figure vector count differs')
        for vector in vectors.values():
            if vector.shape != (768,) or not np.isfinite(vector).all() or not np.isclose(np.linalg.norm(vector), 1, atol=1e-5):
                raise ValueError('corrupt figure vector')
        records = [json.loads(row[0]) for row in self.figures.db.execute('SELECT record FROM figures ORDER BY figure_id')]
        records = [r for r in records if not r.get('failure')]
        if len(records) != self.receipt['occurrences']:
            raise ValueError('figure occurrence count differs')
        records = [r for r in records if r['privacy_scope'] == 'owner-private']
        self.summaries = [self.figures.summary(r) for r in records]
        self.matrix = np.stack([vectors[(r['privacy_scope'], r['blob_sha256'])] for r in records])

    def invoke(self, name, arguments, timeout):
        if name in ('text_search', 'figure_search'):
            query, limit = arguments['query'], arguments.get('limit', 10)
            if not isinstance(query, str) or not query.strip() or type(limit) is not int or not 1 <= limit <= 10:
                raise ValueError('nonempty query and integer limit 1..10 required')
            vector = self.encode(query)
            if name == 'figure_search' and self.state is not None:
                import numpy as np
                scores = self.matrix @ np.asarray(vector, dtype=np.float32)
                indices = np.argsort(-scores, kind='stable')[:limit]
                hits = [dict(self.summaries[i], score=float(scores[i])) for i in indices]
            else:
                body = dict(query=vector, limit=limit, with_payload=True)
                base, collection = self.text_url, TEXT_COLLECTION
                if name == 'figure_search':
                    base, collection = self.figure_url, self.receipt['collection']
                    body['filter'] = {'must': [
                        {'key': 'record.privacy_scope', 'match': {'value': 'owner-private'}},
                        {'key': 'fingerprint', 'match': {'value': self.receipt['fingerprint']}},
                    ]}
                elif self.text_using:
                    body['using'] = self.text_using
                points = self.qdrant(base, 'collections/' + collection + '/points/query', body, timeout)['points']
                hits = []
                for point in points:
                    if name == 'figure_search':
                        if point['payload']['fingerprint'] != self.receipt['fingerprint'] or point['payload']['record']['privacy_scope'] != 'owner-private':
                            raise ValueError('image hit outside frozen scope/fingerprint')
                        hit = self.figures.summary(point['payload']['record'])
                    else:
                        payload = point['payload']
                        frozen = self.evidence.read(chunk_id=payload['child_id'])
                        if frozen['content'] != payload['child_text']:
                            raise ValueError('live text bytes differ from frozen evidence')
                        hit = {k: frozen[k] for k in ('source_id', 'source_revision', 'locator', 'content')}
                        hit.update(chunk_id=payload['child_id'], point_id=str(point['id']))
                    hits.append(dict(hit, score=point['score']))
            figures = []
            for hit in hits:
                figures.extend(self.figures.on_page(hit['source_id'], hit['locator']))
            return dict(results=hits, figures=figures)
        if name == 'page_read':
            import pymupdf
            sid, page = arguments['source_id'], arguments['page']
            if type(page) is not int or page < 1:
                raise ValueError('physical 1-based page required')
            path, expected = self.originals[sid]
            if sha(path) != expected:
                raise ValueError('preserved original hash differs')
            with pymupdf.open(path) as doc:
                raw = doc[page - 1].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False).tobytes('png')
            locator = dict(kind='pdf-page', page=page)
            return dict(source_id=sid, locator=locator, source_revision='sha256:' + expected,
                        figures=self.figures.on_page(sid, locator), image=image_content(raw))
        if name == 'figure_read':
            figure = self.figures.read(arguments['figure_occurrence_id'], arguments['source_revision'], 'owner-private')
            if figure.get('failure') or not figure['asset_path']:
                raise ValueError('figure pixels unavailable')
            return dict(figure, image=image_content(Path(figure['asset_path']).read_bytes()))
        raise ValueError('unknown trial tool')

    def close(self):
        if self.figures is not None:
            self.figures.close()
        if self.evidence is not None:
            self.evidence.__exit__()
        if self.state is not None:
            self.state.close()
