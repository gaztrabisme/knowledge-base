"""P5Lf approval for exactly the two reviewed reranker-device source files."""
from baseline_io import ROOT, compare, fingerprint, git_fingerprint
from serving_amendment import approval_binding, verify_frozen_baseline

AMENDMENT_NAME = 'reranker-device-amendment-2026-10-21.json'
SOURCE_REVISION = 'c848985146390dafc962815802b5c528801e50c4'
SOURCE_PATHS = ['knowledge_base/config.py', 'knowledge_base/search.py']
DEVICE_CHANGE = {
    'reranker_model': 'cross-encoder/ettin-reranker-150m-v1',
    'candidates': 50,
    'device_before': 'CrossEncoder auto-selection, overridden by KB_DEVICE',
    'device_after': 'mps when torch.backends.mps.is_available(), else cpu',
    'override': 'KB_RERANK_DEVICE',
    'fallback': 'MPS load or inference failure: CPU for process lifetime, one warning',
    'embedding_device': 'unchanged',
}


def verify_reranker_amendment(record):
    compare('reranker amendment schema', 'fp/reranker-device-amendment@1', record['schema_version'])
    compare('reranker amendment approver', "coordinator on Gary's delegation (2026-10-21)",
            record['approved_by'])
    compare('reranker amendment date', '2026-10-21', record['approved_at'])
    compare('reranker amendment binding', record['approval_binding_sha256'], approval_binding(record))
    verify_frozen_baseline(record)
    compare('reranker amendment change scope', DEVICE_CHANGE, record['changes'])
    compare('reranker amendment source revision', SOURCE_REVISION, record['source_revision'])
    compare('reranker amendment file scope', SOURCE_PATHS,
            [item['location']['path'] for item in record['files']])
    for item in record['files']:
        location = item['location']
        compare('reranker amendment backend', 'repo', location['backend'])
        compare('reranker amendment original ' + location['path'], item['before'],
                git_fingerprint(location, {'roots': {}}, SOURCE_REVISION))
        compare('reranker amendment approved ' + location['path'], item['after'],
                fingerprint(ROOT / location['path']))
    print('INFO: reranker-device amendment approved by ' + record['approved_by']
          + '; exact config.py/search.py hashes; Ettin/50 candidates unchanged; MPS with CPU fallback',
          flush=True)
