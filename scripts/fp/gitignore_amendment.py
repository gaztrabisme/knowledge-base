"""P1g5 exact approvals; the frozen inventory and all other checks stay strict."""
from baseline_io import BASE, ROOT, compare, fingerprint, git_fingerprint, resolve
from serving_amendment import approval_binding, verify_frozen_baseline

AMENDMENT_NAME = 'gitignore-amendment-2026-10-30.json'
CHECKER_AMENDMENT_NAME = 'baseline-checker-amendment-2026-10-30.json'
# These approval digests pin every record field, including hashes, byte counts,
# provenance and scope. Recomputing a tampered record's binding cannot approve it.
GITIGNORE_BINDING = 'def1563c9f5116a636d564bae6df0ad76b5fe67131eeab69c80e8fe7d49bc3a3'
CHECKER_BINDING = 'bc130738ef9d6668542b08da439527f5d2a7f53ed565804f021834a6d7019ce4'


def _verify(artifact, record, path, label, binding):
    compare(label + ' approval binding', binding, record['approval_binding_sha256'])
    compare(label + ' approved record', binding, approval_binding(record))
    compare(label + ' location', {'backend': 'repo', 'path': path}, artifact['location'])
    compare(label + ' file scope', artifact['location'], record['file']['location'])
    compare(label + ' original', record['file']['before'],
            {key: artifact[key] for key in ['sha256', 'bytes']})
    verify_frozen_baseline(record)
    compare(label + ' frozen inventory', record['contracts_lock'],
            fingerprint(BASE / 'contracts-lock.json'))
    committed = git_fingerprint(artifact['location'], {'roots': {}}, record['source_revision'])
    compare(label + ' original commit', record['file']['before'],
            {key: committed[key] for key in ['sha256', 'bytes']})
    if 'approved_revision' in record:
        committed = git_fingerprint(artifact['location'], {'roots': {}}, record['approved_revision'])
        compare(label + ' approved commit', record['file']['after'],
                {key: committed[key] for key in ['sha256', 'bytes']})
    target = resolve(artifact['location'], {'roots': {'repo': str(ROOT)}})
    compare(label + ' approved ' + path, record['file']['after'], fingerprint(target))
    print('INFO: ' + label + ' approved by ' + record['approved_by']
          + '; exact SHA-256 and bytes for ' + path, flush=True)


def verify_gitignore_amendment(artifact, record):
    _verify(artifact, record, '.gitignore', 'gitignore amendment', GITIGNORE_BINDING)


def verify_checker_amendment(artifact, record):
    _verify(artifact, record, 'scripts/fp/check_baseline.py', 'P1g5 checker amendment',
            CHECKER_BINDING)
