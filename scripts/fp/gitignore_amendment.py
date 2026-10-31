"""Exact reviewed approvals; the frozen inventory and other checks stay strict."""
from baseline_io import BASE, ROOT, compare, fingerprint, git_fingerprint, resolve
from serving_amendment import approval_binding, verify_frozen_baseline

AMENDMENT_NAME = 'gitignore-amendment-2026-10-30.json'
CHECKER_AMENDMENT_NAME = 'baseline-checker-amendment-2026-10-31.json'
REVIEWED_AMENDMENT_NAME = 'reviewed-artifacts-amendment-2026-10-31.json'
REVIEWED_PATHS = ('scripts/fp/check_latency.py', 'scripts/fp/latency_health.py',
                  'tests/test_fp_latency.py')
# These approval digests pin every record field, including hashes, byte counts,
# provenance and scope. Recomputing a tampered record's binding cannot approve it.
GITIGNORE_BINDING = 'def1563c9f5116a636d564bae6df0ad76b5fe67131eeab69c80e8fe7d49bc3a3'
CHECKER_BINDING = '7c746767de504df83e1369450c14a73d72b94fb37666ac42d0aadedc2bb6db32'
REVIEWED_BINDING = '9f4596383855c3051ab0161541f33ac0b46913c2575577edaddb0cf365a3bf2c'


def _verify(artifact, record, path, label, binding, file_index=None):
    compare(label + ' approval binding', binding, record['approval_binding_sha256'])
    compare(label + ' approved record', binding, approval_binding(record))
    file = record['file'] if file_index is None else record['files'][file_index]
    compare(label + ' location', {'backend': 'repo', 'path': path}, artifact['location'])
    compare(label + ' file scope', artifact['location'], file['location'])
    compare(label + ' original', file['before'],
            {key: artifact[key] for key in ['sha256', 'bytes']})
    verify_frozen_baseline(record)
    compare(label + ' frozen inventory', record['contracts_lock'],
            fingerprint(BASE / 'contracts-lock.json'))
    committed = git_fingerprint(artifact['location'], {'roots': {}}, record['source_revision'])
    compare(label + ' original commit', file['before'],
            {key: committed[key] for key in ['sha256', 'bytes']})
    if 'approved_revision' in record:
        committed = git_fingerprint(artifact['location'], {'roots': {}}, record['approved_revision'])
        compare(label + ' approved commit', file['after'],
                {key: committed[key] for key in ['sha256', 'bytes']})
    target = resolve(artifact['location'], {'roots': {'repo': str(ROOT)}})
    compare(label + ' approved ' + path, file['after'], fingerprint(target))
    print('INFO: ' + label + ' approved by ' + record['approved_by']
          + '; exact SHA-256 and bytes for ' + path, flush=True)


def verify_gitignore_amendment(artifact, record):
    _verify(artifact, record, '.gitignore', 'gitignore amendment', GITIGNORE_BINDING)


def verify_checker_amendment(artifact, record):
    _verify(artifact, record, 'scripts/fp/check_baseline.py', 'P1g6 checker amendment',
            CHECKER_BINDING)


def verify_reviewed_amendment(artifact, record):
    path = artifact['location']['path']
    compare('reviewed artifacts amendment path scope', True, path in REVIEWED_PATHS)
    _verify(artifact, record, path, 'reviewed artifacts amendment', REVIEWED_BINDING,
            file_index=REVIEWED_PATHS.index(path))
