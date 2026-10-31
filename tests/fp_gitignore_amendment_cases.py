"""Exact reviewed approvals and failure discrimination; no SSH, Qdrant or models."""
import contextlib
import copy
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/fp'))
from baseline_io import BASE, ROOT, fingerprint, load
from check_baseline import check
from gitignore_amendment import (AMENDMENT_NAME, CHECKER_AMENDMENT_NAME,
                                REVIEWED_AMENDMENT_NAME, REVIEWED_PATHS,
                                verify_reviewed_amendment,
                                verify_checker_amendment, verify_gitignore_amendment)
from serving_amendment import approval_binding


class LocalChecksComplete(Exception):
    pass


class GitignoreAmendmentTests(unittest.TestCase):
    def setUp(self):
        self.record = load(BASE / AMENDMENT_NAME)
        self.checker_record = load(BASE / CHECKER_AMENDMENT_NAME)
        self.reviewed_record = load(BASE / REVIEWED_AMENDMENT_NAME)
        self.lock = load(BASE / 'contracts-lock.json')
        self.artifacts = {item['location']['path']: item for item in self.lock['artifacts']}

    def verify(self, record=None):
        with contextlib.redirect_stdout(io.StringIO()):
            verify_gitignore_amendment(self.artifacts['.gitignore'],
                                      self.record if record is None else record)

    def local_check(self, error=LocalChecksComplete, regex=None):
        # Leave real lock traversal, exact verifiers and the existing reranker
        # verifier intact. Only external source/approval/target reads are stubbed.
        output = io.StringIO()
        with patch('check_baseline.verify_source'), patch('check_baseline.verify_pi_copies'), \
             patch('check_baseline.verify_approval'), \
             patch('check_baseline.local_target', side_effect=LocalChecksComplete), \
             patch('check_baseline.remote_target', side_effect=AssertionError('unexpected SSH')), \
             contextlib.redirect_stdout(output):
            assertion = self.assertRaises(error) if regex is None else self.assertRaisesRegex(error, regex)
            with assertion:
                check()
        return output.getvalue()

    def test_exact_committed_gitignore_passes_without_mutating_inputs(self):
        original = copy.deepcopy(self.record)
        frozen = {name: fingerprint(BASE / name) for name in ['baseline.json', 'contracts-lock.json']}
        self.verify()
        self.assertEqual(self.record, original)
        self.assertEqual(frozen, {name: fingerprint(BASE / name) for name in frozen})
        approved = subprocess.check_output(['git', 'show', 'a88491a:.gitignore'], cwd=ROOT)
        self.assertEqual((ROOT / '.gitignore').read_bytes(), approved)

    def test_exact_checker_passes_and_is_bound_separately(self):
        self.assertEqual(self.checker_record['file']['location']['path'], 'scripts/fp/check_baseline.py')
        self.assertEqual(self.record['file']['location']['path'], '.gitignore')
        with contextlib.redirect_stdout(io.StringIO()):
            verify_checker_amendment(self.artifacts['scripts/fp/check_baseline.py'], self.checker_record)

    def test_other_gitignore_content_including_same_size_and_intermediate_commit_fails(self):
        approved = (ROOT / '.gitignore').read_bytes()
        variants = [b'', approved + b'\n', approved[:-1], approved.replace(b'.cache/', b'.cachX/'),
                    approved.replace(b'\n', b'\r\n'),
                    subprocess.check_output(['git', 'show', 'aec5a58:.gitignore'], cwd=ROOT),
                    subprocess.check_output(['git', 'show', 'aec5a58^:.gitignore'], cwd=ROOT)]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / '.gitignore'
            with patch('gitignore_amendment.ROOT', Path(folder)):
                path.write_bytes(approved)
                self.verify()
                for content in variants:
                    with self.subTest(size=len(content)):
                        path.write_bytes(content)
                        with self.assertRaisesRegex(ValueError, 'gitignore amendment approved .gitignore'):
                            self.verify()

    def test_missing_gitignore_fails(self):
        with tempfile.TemporaryDirectory() as folder, patch('gitignore_amendment.ROOT', Path(folder)):
            with self.assertRaises(FileNotFoundError):
                self.verify()

    def test_gitignore_symlink_cannot_escape_repository_even_with_approved_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / 'repo'
            root.mkdir()
            target = Path(folder) / 'outside'
            target.write_bytes((ROOT / '.gitignore').read_bytes())
            (root / '.gitignore').symlink_to(target)
            with patch('gitignore_amendment.ROOT', root):
                with self.assertRaisesRegex(ValueError, 'symlink escapes configured root'):
                    self.verify()

    def test_every_record_leaf_tamper_fails_with_and_without_rebinding(self):
        def leaves(value, path=()):
            if isinstance(value, (dict, list)):
                items = value.items() if isinstance(value, dict) else enumerate(value)
                for key, child in items:
                    yield from leaves(child, path + (key,))
            else:
                yield path

        for original, verifier, artifact in [
            (self.record, verify_gitignore_amendment, self.artifacts['.gitignore']),
            (self.checker_record, verify_checker_amendment, self.artifacts['scripts/fp/check_baseline.py']),
            (self.reviewed_record, verify_reviewed_amendment, self.artifacts[REVIEWED_PATHS[0]]),
        ]:
            for path in leaves(original):
                for rebound in [False, True]:
                    with self.subTest(file=artifact['location']['path'], field=path, rebound=rebound):
                        record = copy.deepcopy(original)
                        parent = record
                        for key in path[:-1]:
                            parent = parent[key]
                        value = parent[path[-1]]
                        parent[path[-1]] = value + 1 if isinstance(value, int) else value + 'tampered'
                        if rebound and path != ('approval_binding_sha256',):
                            record['approval_binding_sha256'] = approval_binding(record)
                        with self.assertRaisesRegex(ValueError, 'amendment.*(binding|record)'):
                            verifier(artifact, record)

    def test_missing_extra_and_expanded_record_scope_fail_even_when_rebound(self):
        variants = [{key: value for key, value in self.record.items() if key != 'file'},
                    {**self.record, 'extra': 'unapproved'},
                    {**self.record, 'files': [self.checker_record['file']]}]
        for record in variants:
            with self.subTest(record=record):
                record['approval_binding_sha256'] = approval_binding(record)
                with self.assertRaisesRegex(ValueError, 'approval binding'):
                    self.verify(record)

    def test_tampered_record_cannot_approve_matching_unapproved_content(self):
        content = (ROOT / '.gitignore').read_bytes() + b'\n# arbitrary new exception\n'
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / '.gitignore'
            path.write_bytes(content)
            record = copy.deepcopy(self.record)
            record['file']['after'] = fingerprint(path)
            record['approval_binding_sha256'] = approval_binding(record)
            with patch('gitignore_amendment.ROOT', Path(folder)):
                with self.assertRaisesRegex(ValueError, 'approval binding'):
                    self.verify(record)

    def test_different_locked_before_hash_bytes_or_location_fails(self):
        original = self.artifacts['.gitignore']
        for field, value in [('sha256', '0' * 64), ('bytes', original['bytes'] + 1),
                             ('location', {'backend': 'main-checkout', 'path': '.gitignore'}),
                             ('location', {'backend': 'repo', 'path': 'other'})]:
            with self.subTest(field=field, value=value):
                with self.assertRaisesRegex(ValueError, 'gitignore amendment (original|location)'):
                    verify_gitignore_amendment({**original, field: value}, self.record)

    def test_other_checker_bytes_fail(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'scripts/fp/check_baseline.py'
            path.parent.mkdir(parents=True)
            path.write_bytes((ROOT / 'scripts/fp/check_baseline.py').read_bytes() + b'\n')
            with patch('gitignore_amendment.ROOT', root):
                with self.assertRaisesRegex(ValueError, 'P1g6 checker amendment approved scripts/fp/check_baseline.py'):
                    verify_checker_amendment(self.artifacts['scripts/fp/check_baseline.py'], self.checker_record)

    def test_changed_frozen_baseline_or_inventory_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            for name in ['baseline.json', 'contracts-lock.json']:
                (base / name).write_bytes((BASE / name).read_bytes())
            with patch('gitignore_amendment.BASE', base), patch('serving_amendment.BASE', base):
                for name in ['baseline.json', 'contracts-lock.json']:
                    with self.subTest(name=name):
                        original = (base / name).read_bytes()
                        (base / name).write_bytes(original + b'\n')
                        with self.assertRaisesRegex(ValueError, 'frozen (baseline|inventory)'):
                            self.verify()
                        for artifact_path in REVIEWED_PATHS:
                            with self.assertRaisesRegex(ValueError, 'frozen (baseline|inventory)'):
                                verify_reviewed_amendment(self.artifacts[artifact_path], self.reviewed_record)
                        (base / name).write_bytes(original)

    def test_integrated_checker_accepts_all_records_and_existing_reranker_hashes(self):
        output = self.local_check()
        self.assertIn('gitignore amendment approved by coordinator on Huy', output)
        self.assertIn('P1g6 checker amendment approved by coordinator on Huy', output)
        self.assertEqual(output.count('reviewed artifacts amendment approved by coordinator on Huy'),
                         len(REVIEWED_PATHS))
        self.assertIn('reranker-device amendment approved', output)
        self.assertIn('local source/release hashes', output)

    def test_integrated_checker_rejects_other_gitignore_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / '.gitignore').write_bytes((ROOT / '.gitignore').read_bytes() + b'\n')
            with patch('gitignore_amendment.ROOT', root):
                self.local_check(ValueError, 'gitignore amendment approved .gitignore')

    def test_integrated_checker_rejects_missing_gitignore_record(self):
        with patch('check_baseline.GITIGNORE_AMENDMENT_NAME', 'not-approved.json'):
            self.local_check(ValueError, 'missing/changed artifact: repo:.gitignore')

    def test_integrated_checker_rejects_missing_checker_record(self):
        with patch('check_baseline.CHECKER_AMENDMENT_NAME', 'not-approved.json'):
            self.local_check(ValueError, 'missing/changed artifact: repo:scripts/fp/check_baseline.py')

    def test_integrated_checker_rejects_rebound_record(self):
        record = copy.deepcopy(self.record)
        record['approved_by'] = 'unapproved'
        record['approval_binding_sha256'] = approval_binding(record)

        def altered_load(path):
            return record if path == BASE / AMENDMENT_NAME else load(path)

        with patch('check_baseline.load', side_effect=altered_load):
            self.local_check(ValueError, 'gitignore amendment approval binding')

    def test_integrated_checker_keeps_every_other_locked_artifact_strict(self):
        # Every locked before hash remains strict, including amended artifacts.
        # Unrelated artifacts must reach the ordinary strict verifier.
        for original in self.lock['artifacts']:
            path = original['location']['path']
            if path in ['.gitignore', 'scripts/fp/check_baseline.py']:
                continue
            with self.subTest(path=path):
                lock = copy.deepcopy(self.lock)
                item = next(item for item in lock['artifacts'] if item['location']['path'] == path)
                item['sha256'] = '0' * 64

                def altered_load(location):
                    return lock if location == BASE / 'contracts-lock.json' else load(location)

                with patch('check_baseline.load', side_effect=altered_load):
                    reason = ('reviewed artifacts amendment original' if path in REVIEWED_PATHS
                              else 'missing/changed artifact: repo:')
                    self.local_check(ValueError, reason)

    def test_exact_reviewed_files_pass_without_mutating_inputs(self):
        original = copy.deepcopy(self.reviewed_record)
        frozen = {name: fingerprint(BASE / name) for name in ['baseline.json', 'contracts-lock.json']}
        self.assertEqual(tuple(item['location']['path'] for item in original['files']), REVIEWED_PATHS)
        self.assertEqual(original['approved_revision'], 'd2c2bf3f0d6e45edb0ef1b04032467b989c80ff6')
        self.assertEqual(original['approved_by'], "coordinator on Huy's delegation (2026-10-31)")
        for path in REVIEWED_PATHS:
            with self.subTest(path=path), contextlib.redirect_stdout(io.StringIO()):
                verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)
                approved = subprocess.check_output(['git', 'show', original['approved_revision'] + ':' + path],
                                                   cwd=ROOT)
                self.assertEqual((ROOT / path).read_bytes(), approved)
        self.assertEqual(original, self.reviewed_record)
        self.assertEqual(frozen, {name: fingerprint(BASE / name) for name in frozen})

    def test_reviewed_other_content_including_same_size_and_original_commit_fails(self):
        for path in REVIEWED_PATHS:
            approved = (ROOT / path).read_bytes()
            before = subprocess.check_output(['git', 'show', self.reviewed_record['source_revision'] + ':' + path],
                                             cwd=ROOT)
            variants = [b'', approved + b'\n', approved[:-1],
                        bytes([approved[0] ^ 1]) + approved[1:], approved.replace(b'\n', b'\r\n'), before]
            with tempfile.TemporaryDirectory() as folder:
                target = Path(folder) / path
                target.parent.mkdir(parents=True)
                with patch('gitignore_amendment.ROOT', Path(folder)), contextlib.redirect_stdout(io.StringIO()):
                    target.write_bytes(approved)
                    verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)
                    for content in variants:
                        with self.subTest(path=path, size=len(content)):
                            target.write_bytes(content)
                            with self.assertRaisesRegex(ValueError, 'reviewed artifacts amendment approved '):
                                verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)
                    target.unlink()
                    with self.assertRaises(FileNotFoundError):
                        verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)

    def test_reviewed_symlinks_cannot_escape_even_with_approved_bytes(self):
        for path in REVIEWED_PATHS:
            with self.subTest(path=path), tempfile.TemporaryDirectory() as folder:
                root = Path(folder) / 'repo'
                target = root / path
                target.parent.mkdir(parents=True)
                outside = Path(folder) / 'outside'
                outside.write_bytes((ROOT / path).read_bytes())
                target.symlink_to(outside)
                with patch('gitignore_amendment.ROOT', root):
                    with self.assertRaisesRegex(ValueError, 'symlink escapes configured root'):
                        verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)

    def test_reviewed_missing_extra_reordered_and_expanded_scope_fail_when_rebound(self):
        original = self.reviewed_record
        variants = [{key: value for key, value in original.items() if key != 'files'},
                    {**original, 'extra': 'unapproved'}, {**original, 'files': []},
                    {**original, 'files': original['files'][:-1]},
                    {**original, 'files': list(reversed(original['files']))},
                    {**original, 'files': original['files'] + [self.record['file']]}]
        for record in variants:
            record['approval_binding_sha256'] = approval_binding(record)
            with self.subTest(record=record), self.assertRaisesRegex(ValueError, 'approval binding'):
                verify_reviewed_amendment(self.artifacts[REVIEWED_PATHS[0]], record)

    def test_reviewed_rebound_record_cannot_approve_matching_unapproved_content(self):
        for index, path in enumerate(REVIEWED_PATHS):
            with self.subTest(path=path), tempfile.TemporaryDirectory() as folder:
                target = Path(folder) / path
                target.parent.mkdir(parents=True)
                target.write_bytes((ROOT / path).read_bytes() + b'\n# unapproved\n')
                record = copy.deepcopy(self.reviewed_record)
                record['files'][index]['after'] = fingerprint(target)
                record['approval_binding_sha256'] = approval_binding(record)
                with patch('gitignore_amendment.ROOT', Path(folder)):
                    with self.assertRaisesRegex(ValueError, 'approval binding'):
                        verify_reviewed_amendment(self.artifacts[path], record)

    def test_reviewed_different_locked_before_or_backend_fails(self):
        for path in REVIEWED_PATHS:
            original = self.artifacts[path]
            for field, value in [('sha256', '0' * 64), ('bytes', original['bytes'] + 1),
                                 ('location', {'backend': 'main-checkout', 'path': path})]:
                with self.subTest(path=path, field=field):
                    with self.assertRaisesRegex(ValueError, 'reviewed artifacts amendment (original|location)'):
                        verify_reviewed_amendment({**original, field: value}, self.reviewed_record)

    def test_reviewed_unlisted_paths_fail(self):
        for path in ['.gitignore', 'scripts/fp/remote_probe.py', 'data/catalog-fp/representation.json',
                     '../scripts/fp/check_latency.py', '/scripts/fp/check_latency.py']:
            artifact = {**self.artifacts[REVIEWED_PATHS[0]], 'location': {'backend': 'repo', 'path': path}}
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'path scope'):
                verify_reviewed_amendment(artifact, self.reviewed_record)

    def test_reviewed_checks_both_committed_hash_and_byte_count(self):
        # Change the Git reader's result, never the approved record or its digest.
        from baseline_io import git_fingerprint
        for path in REVIEWED_PATHS:
            for state in ['original', 'approved']:
                revision = self.reviewed_record['source_revision' if state == 'original' else 'approved_revision']
                for field in ['sha256', 'bytes']:
                    def altered_git(location, locations, commit):
                        observed = git_fingerprint(location, locations, commit)
                        if commit == revision:
                            observed[field] = '0' * 64 if field == 'sha256' else observed[field] + 1
                        return observed
                    with self.subTest(path=path, state=state, field=field), \
                         patch('gitignore_amendment.git_fingerprint', side_effect=altered_git):
                        with self.assertRaisesRegex(ValueError, 'amendment ' + state + ' commit'):
                            verify_reviewed_amendment(self.artifacts[path], self.reviewed_record)

    def test_integrated_checker_rejects_missing_reviewed_record(self):
        with patch('check_baseline.REVIEWED_AMENDMENT_NAME', 'not-approved.json'):
            self.local_check(ValueError, 'missing/changed artifact: repo:scripts/fp/check_latency.py')

    def test_integrated_checker_rejects_rebound_reviewed_record(self):
        record = copy.deepcopy(self.reviewed_record)
        record['source_commits'][0]['revision'] = '0' * 40
        record['approval_binding_sha256'] = approval_binding(record)

        def altered_load(path):
            return record if path == BASE / REVIEWED_AMENDMENT_NAME else load(path)

        with patch('check_baseline.load', side_effect=altered_load):
            self.local_check(ValueError, 'reviewed artifacts amendment approval binding')

    def test_integrated_checker_rejects_each_changed_reviewed_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for path in ['.gitignore', 'scripts/fp/check_baseline.py', *REVIEWED_PATHS]:
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / path).read_bytes())
            with patch('gitignore_amendment.ROOT', root):
                for path in REVIEWED_PATHS:
                    with self.subTest(path=path):
                        target = root / path
                        target.write_bytes((ROOT / path).read_bytes() + b'\n')
                        self.local_check(ValueError, 'reviewed artifacts amendment approved ' + path)
                        target.write_bytes((ROOT / path).read_bytes())

    def test_previous_approval_records_are_preserved_and_old_checker_cannot_pass(self):
        for name in [AMENDMENT_NAME, 'baseline-checker-amendment-2026-10-30.json']:
            committed = subprocess.check_output(['git', 'show', '47ac41d:' + 'data/baseline/' + name], cwd=ROOT)
            self.assertEqual((BASE / name).read_bytes(), committed)
        old_record = load(BASE / 'baseline-checker-amendment-2026-10-30.json')
        with self.assertRaisesRegex(ValueError, 'approval binding'):
            verify_checker_amendment(self.artifacts['scripts/fp/check_baseline.py'], old_record)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            target = root / 'scripts/fp/check_baseline.py'
            target.parent.mkdir(parents=True)
            target.write_bytes(subprocess.check_output(['git', 'show', '47ac41d:scripts/fp/check_baseline.py'], cwd=ROOT))
            with patch('gitignore_amendment.ROOT', root):
                with self.assertRaisesRegex(ValueError, 'P1g6 checker amendment approved '):
                    verify_checker_amendment(self.artifacts['scripts/fp/check_baseline.py'], self.checker_record)


if __name__ == '__main__':
    unittest.main()
