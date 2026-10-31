"""Release exclusion is verifiable, fails closed, and never passes the trial."""
import ast
import copy
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts/fp'))


def test_required_stage_uses_exclusion_instead_of_trial():
    tree = ast.parse((ROOT / 'scripts/fp/check_representation.py').read_text())
    main = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'main')
    assert not any(isinstance(n, ast.ImportFrom) and n.module == 'score_figure_trial'
                   for n in ast.walk(main))
    assert any(isinstance(n, ast.Name) and n.id == 'figure_search_exclusion_gate'
               for n in ast.walk(main))


def record():
    import figure_search_exclusion as exclusion
    return json.loads((ROOT / 'data/baseline' / exclusion.EXCLUSION_NAME).read_text())


def test_valid_record_passes():
    from figure_search_exclusion import verify_record
    verify_record(record())


@pytest.mark.parametrize('field', ['decision', 'approved_by', 'frozen_rule', 'attempts',
                                  'chunk_mapping'])
@pytest.mark.parametrize('rebind', [False, True])
def test_tampered_record_fails_even_with_recomputed_binding(field, rebind):
    from figure_search_exclusion import verify_record
    from serving_amendment import approval_binding
    changed = copy.deepcopy(record())
    changed[field] = 'tampered'
    if rebind:
        changed['approval_binding_sha256'] = approval_binding(changed)
    with pytest.raises(ValueError, match='approval binding|approved record'):
        verify_record(changed)


def test_tampered_approval_binding_fails():
    from figure_search_exclusion import verify_record
    changed = record()
    changed['approval_binding_sha256'] = 'tampered'
    with pytest.raises(ValueError, match='approval binding'):
        verify_record(changed)


def test_changed_status_evidence_fails(tmp_path):
    from figure_search_exclusion import verify_record
    approved = record()
    attempt = approved['attempts'][0]
    directory = tmp_path / attempt['directory']
    directory.mkdir(parents=True)
    (directory / 'answer-status.jsonl').write_text('{}\n')
    with pytest.raises(ValueError, match='answer-status'):
        verify_record(approved, root=tmp_path)


def test_missing_record_fails_instead_of_becoming_pending(monkeypatch, tmp_path):
    import check_representation as checker
    monkeypatch.setattr(checker, 'ROOT', tmp_path)
    with pytest.raises(ValueError, match='cannot be verified'):
        checker.figure_search_exclusion_gate()


def test_exclusion_line_is_printed(monkeypatch, capsys):
    import check_representation as checker
    import figure_search_exposure as exposure
    monkeypatch.setattr(exposure, 'verify_default_exposure', lambda _: None)
    checker.figure_search_exclusion_gate()
    assert 'figure search: EXCLUDED, trial did not pass' in capsys.readouterr().out


def test_exposed_default_propagates_failure(monkeypatch, capsys):
    import check_representation as checker
    import figure_search_exposure as exposure
    def exposed(_):
        raise ValueError('figure search exposed by default')
    monkeypatch.setattr(exposure, 'verify_default_exposure', exposed)
    with pytest.raises(ValueError, match='exposed by default'):
        checker.figure_search_exclusion_gate()
    assert 'figure search: EXCLUDED' not in capsys.readouterr().out


@pytest.mark.parametrize('live', [False, True])
def test_real_default_probe_passes_without_models(live):
    from catalog_io import MAIN
    from figure_search_exposure import verify_default_exposure
    verify_default_exposure(MAIN if live else ROOT)


def test_mcp_figure_search_registration_fails():
    import asyncio
    from fastmcp import FastMCP
    from figure_search_exposure import verify_tools
    mcp = FastMCP('exposed')
    @mcp.tool()
    def search(query: str) -> list:
        return []
    @mcp.tool()
    def search_book(book: str, query: str) -> list:
        return []
    @mcp.tool()
    def figure_search(query: str) -> list:
        return []
    with pytest.raises(ValueError, match='unreviewed MCP tools: figure_search'):
        asyncio.run(verify_tools(mcp))


def test_mcp_search_default_figure_option_fails():
    import asyncio
    from fastmcp import FastMCP
    from figure_search_exposure import verify_tools
    mcp = FastMCP('exposed')
    @mcp.tool()
    def search(query: str, include_figures: bool = True) -> list:
        return []
    @mcp.tool()
    def search_book(book: str, query: str) -> list:
        return []
    with pytest.raises(ValueError, match='search.include_figures'):
        asyncio.run(verify_tools(mcp))


def test_hybrid_figure_query_fails():
    from figure_search_exposure import verify_hybrid
    def exposed(query, client):
        return client.query_points(collection_name='fp_gemma_images_p5f_bad').points
    with pytest.raises(ValueError, match='exposed by default'):
        verify_hybrid(exposed)


def test_explicit_opt_in_option_is_allowed_when_default_is_false():
    import asyncio
    from fastmcp import FastMCP
    from figure_search_exposure import verify_tools
    mcp = FastMCP('opt-in')
    @mcp.tool()
    def search(query: str, include_figures: bool = False) -> list:
        return []
    @mcp.tool()
    def search_book(book: str, query: str) -> list:
        return []
    assert asyncio.run(verify_tools(mcp)) == ['search', 'search_book']


def test_changed_catalog_mapping_counts_fail(monkeypatch):
    import sqlite3
    import figure_search_exclusion as exclusion
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE chunks(status,locator)')
    db.execute('INSERT INTO chunks VALUES (?,?)', ('mapped', '{"kind":"legacy-chunk"}'))
    monkeypatch.setattr(exclusion, 'connect', lambda: db)
    with pytest.raises(ValueError, match='catalog mapping counts'):
        exclusion.verify_record(record())


def stub_other_stages(monkeypatch):
    """Isolate main's verdict handling from costly original-asset verification."""
    from types import SimpleNamespace
    import check_representation as checker
    for name in ('text_gate', 'locator_gate', 'figure_gate', 'delivery_gate',
                 'cpu_proof_gate', 'validate_frozen'):
        monkeypatch.setattr(checker, name, lambda *args: None)
    monkeypatch.setattr(checker, 'FigureReader', lambda _: SimpleNamespace(
        manifest={'extraction': 'complete'}, database=checker.MAIN/'data/fp/probe.sqlite',
        close=lambda: None))
    return checker


def test_main_reports_exposed_default_as_fail(monkeypatch, capsys):
    import figure_search_exposure as exposure
    checker = stub_other_stages(monkeypatch)
    def exposed(_):
        raise ValueError('figure search exposed by default')
    monkeypatch.setattr(exposure, 'verify_default_exposure', exposed)
    assert checker.main() == 1
    output = capsys.readouterr().out
    assert 'FAIL: figure search release exclusion:' in output
    assert 'exposed by default' in output and 'REPRESENTATION: FAIL' in output
    assert 'figure search: EXCLUDED' not in output


def test_exclusion_does_not_soften_another_required_stage(monkeypatch, capsys):
    import figure_search_exposure as exposure
    checker = stub_other_stages(monkeypatch)
    def bad_text_gate():
        raise ValueError('text metrics do not pass')
    monkeypatch.setattr(checker, 'text_gate', bad_text_gate)
    monkeypatch.setattr(exposure, 'verify_default_exposure', lambda _: None)
    assert checker.main() == 1
    output = capsys.readouterr().out
    assert 'figure search: EXCLUDED, trial did not pass' in output
    assert 'FAIL: text live gate: ValueError: text metrics do not pass' in output
    assert 'REPRESENTATION: FAIL' in output
