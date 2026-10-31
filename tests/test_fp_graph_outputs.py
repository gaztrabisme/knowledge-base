"""Output durability guard: real Git inventories; no model calls."""
from pathlib import Path
import subprocess

import pytest

from knowledge_base.graph.outputs import guard_output
from knowledge_base.graph.scope import PACKAGE, REPO, load_scope, sha, verify_profile
from test_fp_graph_job import Reader, success, write_scope


@pytest.fixture
def linked_repo(tmp_path):
    main = tmp_path / 'main checkout'
    main.mkdir()
    subprocess.run(['git', 'init', str(main)], check=True, capture_output=True)
    linked = tmp_path / 'linked checkout'
    subprocess.run(['git', '-C', str(main), 'worktree', 'add', '--orphan', '-b', 'fixture', str(linked)], check=True, capture_output=True)
    return main, linked


def test_graph_output_guard_allows_main_external_and_sibling_but_refuses_linked(linked_repo, tmp_path):
    main, linked = linked_repo
    for path in (main / 'data/run', tmp_path / 'external/run', Path(str(linked) + '-other') / 'run'):
        assert guard_output(path) == path.resolve()
    for path in (linked, linked / 'missing/deep/run'):
        with pytest.raises(ValueError, match='inside linked worktree'):
            guard_output(path)
        assert guard_output(path, disposable_worktree=linked) == path.resolve()
    for wrong in (main, linked.parent, linked / 'missing'):
        with pytest.raises(ValueError, match='exact linked worktree'):
            guard_output(linked / 'data/run', disposable_worktree=wrong)
    assert not (linked / 'missing').exists()


def test_graph_output_guard_resolves_symlinks_and_dotdot(linked_repo, tmp_path):
    main, linked = linked_repo
    (main / 'alias').symlink_to(linked, target_is_directory=True)
    with pytest.raises(ValueError, match='inside linked worktree'):
        guard_output(main / 'alias/unknown/run')
    assert guard_output(linked / '../external/run') == (tmp_path / 'external/run').resolve()


def test_graph_real_worktree_refuses_extraction_and_build_before_writes_or_effects(tmp_path, linked_repo):
    from knowledge_base.graph.extract import run
    from knowledge_base.graph.build import build_runs
    path, _ = write_scope(tmp_path)
    directory = linked_repo[1] / 'data/fp/graph/G1-forbidden-test'
    assert not directory.exists()
    with pytest.raises(ValueError, match='inside linked worktree'):
        run(path, sha(path), directory, Reader(), executor=lambda *a: pytest.fail('model effect'))
    with pytest.raises(ValueError, match='inside linked worktree'):
        build_runs([path], [sha(path)], [tmp_path / 'missing-run'], directory / 'graph.duckdb')
    assert not directory.exists()


def test_graph_disposable_override_reaches_real_runner_and_builder(tmp_path, linked_repo):
    from knowledge_base.graph.extract import run
    from knowledge_base.graph.build import build_runs
    path, _ = write_scope(tmp_path)
    _, linked = linked_repo
    directory = linked / 'data/run'
    result = run(path, sha(path), directory, Reader(), executor=success, disposable_worktree=linked)
    assert result['state'] == 'complete'
    # Validation still applies after the explicit exception; it is not a build bypass.
    with pytest.raises(ValueError, match='incomplete|approval|scope|source|evidence|chunk|locator'):
        build_runs([path], ['0' * 64], [directory], linked / 'data/graph.duckdb',
                   reader=Reader(), disposable_worktree=linked)
    assert not (linked / 'data/graph.duckdb').exists()


@pytest.mark.parametrize('asset', ['build.py', 'extract.py', 'cli.py', 'outputs.py'])
def test_graph_v5_safety_replacements_stay_pinned(monkeypatch, asset):
    from knowledge_base.graph import scope
    real_sha = scope.sha
    monkeypatch.setattr(scope, 'sha', lambda p: '0' * 64 if Path(p) == PACKAGE / asset else real_sha(p))
    with pytest.raises(ValueError, match='output safety asset changed'):
        verify_profile(load_scope(REPO / 'research/FP/units/P6q-scope-v5.md'))


def test_graph_output_guard_fails_closed_if_git_inventory_unavailable(tmp_path, monkeypatch):
    from knowledge_base.graph import outputs
    from types import SimpleNamespace
    monkeypatch.setattr(outputs.subprocess, 'run', lambda *a, **k: SimpleNamespace(returncode=1, stdout=b''))
    with pytest.raises(ValueError, match='cannot inspect'):
        guard_output(tmp_path / 'run')


def test_graph_extract_dry_run_checks_cli_pin_and_never_creates_output(tmp_path, monkeypatch, capsys):
    from contextlib import nullcontext
    import knowledge_base.evidence
    from knowledge_base.graph import extract
    path, profile = write_scope(tmp_path)
    pinned = tmp_path / 'pinned-claude'
    stale = tmp_path / 'stale-claude'
    for binary in (pinned, stale): binary.write_text('local test bytes, never executed')
    real_sha = extract.sha
    monkeypatch.setattr(extract, 'sha', lambda p: profile['cli_sha256'] if Path(p) == pinned else real_sha(p))
    monkeypatch.setattr(extract.shutil, 'which', lambda _: str(stale))
    monkeypatch.setattr(knowledge_base.evidence, 'EvidenceReader', lambda _: nullcontext(Reader()))
    monkeypatch.setattr(extract, 'execute', lambda *a, **kw: pytest.fail('model effect'))
    output = tmp_path / 'no-output'
    monkeypatch.setattr('sys.argv', ['extract', '--scope', str(path), '--approved-scope', real_sha(path),
                                    '--output', str(output), '--dry-run'])
    with pytest.raises(ValueError, match='CLI executable changed'):
        extract.main()
    monkeypatch.setattr(extract.shutil, 'which', lambda _: str(pinned))
    assert extract.main() == 0
    assert '"model_calls":0' in capsys.readouterr().out
    assert not output.exists()
