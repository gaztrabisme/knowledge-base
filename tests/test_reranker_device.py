"""Device and recovery contracts with fake models: never acquire the Mac GPU."""
import importlib.util
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier, Event
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load_source(monkeypatch, name, relative_path):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize('available,override,expected', [
    (True, None, 'mps'), (False, None, 'cpu'),
    (True, 'cpu', 'cpu'), (False, 'mps', 'mps'),
])
def test_reranker_device_selection_is_independent_of_embedding(monkeypatch, available, override, expected):
    torch = ModuleType('torch')
    torch.backends = SimpleNamespace(mps=SimpleNamespace(is_available=lambda: available))
    monkeypatch.setitem(sys.modules, 'torch', torch)
    monkeypatch.setenv('KB_DEVICE', 'cpu')
    monkeypatch.delenv('KB_RERANK_DEVICE', raising=False)
    if override is not None:
        monkeypatch.setenv('KB_RERANK_DEVICE', override)
    config = load_source(monkeypatch, 'knowledge_base._device_test_config', 'knowledge_base/config.py')
    assert config.RERANKER_DEVICE == expected
    assert config.RERANKER_MODEL == 'cross-encoder/ettin-reranker-150m-v1'
    assert __import__('os').environ['KB_DEVICE'] == 'cpu'


@pytest.fixture
def search(monkeypatch):
    config = ModuleType('knowledge_base.config')
    config.COLLECTION_NAME = 'developer_knowledge'
    config.QDRANT_DIR = ROOT / 'data/qdrant'
    config.RERANKER_MODEL = 'cross-encoder/ettin-reranker-150m-v1'
    config.RERANKER_DEVICE = 'mps'
    config.RERANKER_MIN_RESULTS = 3
    config.RERANKER_SCORE_FLOOR = 4.0
    index = ModuleType('knowledge_base.index')
    index.embed_texts = Mock(return_value=[[1]])
    index.text_to_sparse_vector = Mock(return_value=SimpleNamespace(indices=[1], values=[1]))
    qdrant = ModuleType('qdrant_client')
    qdrant.QdrantClient = type('FakeQdrantClient', (), {})
    qdrant.models = SimpleNamespace(Prefetch=Mock(), SparseVector=Mock(),
                                    FusionQuery=Mock(), Fusion=SimpleNamespace(DBSF='dbsf'))
    transformers = ModuleType('sentence_transformers')
    transformers.CrossEncoder = type('FakeCrossEncoder', (), {})
    for name, module in [('knowledge_base.config', config), ('knowledge_base.index', index),
                         ('qdrant_client', qdrant), ('sentence_transformers', transformers)]:
        monkeypatch.setitem(sys.modules, name, module)
    module = load_source(monkeypatch, 'knowledge_base._device_test_search', 'knowledge_base/search.py')
    module.CrossEncoder = Mock()
    return module


def ranker(device='cpu'):
    return SimpleNamespace(device=device, rank=Mock(return_value=[
        {'corpus_id': 1, 'score': 10.0}, {'corpus_id': 0, 'score': 9.0}]))


def candidates():
    return [{'payload': {'child_text': f'passage {i}', 'parent_id': str(i)}, 'score': 1}
            for i in range(50)]


def test_successful_mps_keeps_model_documents_and_scores(search, caplog):
    model = ranker('mps')
    search.CrossEncoder.return_value = model
    results = search._rerank('q', candidates(), 10)
    assert [r['score'] for r in results] == [10, 9]
    assert [r['payload']['child_text'] for r in results] == ['passage 1', 'passage 0']
    assert model.rank.call_args.args == ('q', [f'passage {i}' for i in range(50)])
    assert search.get_ranker() is model
    search.CrossEncoder.assert_called_once_with(search.RERANKER_MODEL, trust_remote_code=True, device='mps')
    assert not caplog.records


@pytest.mark.parametrize('error', [RuntimeError('busy'), RuntimeError('MPS unavailable'), MemoryError('OOM')])
@pytest.mark.parametrize('stage', ['load', 'inference'])
def test_mps_failure_retries_cpu_and_stays_cpu_with_one_warning(search, caplog, error, stage):
    cpu, mps = ranker(), ranker('mps')
    if stage == 'load':
        search.CrossEncoder.side_effect = [error, cpu]
    else:
        mps.rank.side_effect = error
        search.CrossEncoder.side_effect = [mps, cpu]
    first = search._rerank('q', candidates(), 10)
    second = search._rerank('q', candidates(), 10)
    assert first == second
    assert search.get_ranker() is cpu
    assert search._reranker_device == 'cpu'
    assert [call.kwargs['device'] for call in search.CrossEncoder.call_args_list] == ['mps', 'cpu']
    assert cpu.rank.call_count == 2
    assert len(cpu.rank.call_args.args[1]) == 50
    assert len(caplog.records) == 1
    assert 'using CPU for this process' in caplog.text


def test_hybrid_search_preserves_fifty_candidates_through_fallback(search):
    cpu = ranker()
    search.CrossEncoder.side_effect = [RuntimeError('MPS unavailable'), cpu]
    client = SimpleNamespace(query_points=Mock(return_value=SimpleNamespace(points=[
        SimpleNamespace(id=i, payload=row['payload'], score=1) for i, row in enumerate(candidates())])))
    results = search.hybrid_search('q', client)
    assert len(results) == 2
    assert client.query_points.call_args.kwargs['limit'] == 50
    assert len(cpu.rank.call_args.args[1]) == 50


def test_explicit_cpu_never_attempts_mps(search, caplog):
    search._reranker_device = 'cpu'
    search.CrossEncoder.return_value = ranker()
    search._rerank('q', candidates(), 10)
    assert search.CrossEncoder.call_args.kwargs['device'] == 'cpu'
    assert not caplog.records


def test_unrelated_cpu_failure_is_not_retried_or_misreported_as_mps(search, caplog):
    search._reranker_device = 'cpu'
    model = ranker()
    model.rank.side_effect = ValueError('invalid inputs')
    search.CrossEncoder.return_value = model
    with pytest.raises(ValueError, match='invalid inputs'):
        search._rerank('q', candidates(), 10)
    assert model.rank.call_count == 1
    assert not caplog.records


def test_concurrent_mps_failures_both_retry_one_shared_cpu_model(search, caplog):
    ready = Barrier(2)
    switched = Event()
    mps, cpu = ranker('mps'), ranker()
    def fail(query, documents):
        ready.wait(timeout=3)
        if query == 'second':
            assert switched.wait(timeout=3)
        raise RuntimeError('MPS busy')
    mps.rank.side_effect = fail
    search.CrossEncoder.side_effect = [mps, cpu]
    search.get_ranker()  # Both queries use the same already-loaded MPS model.
    def query(text):
        result = search._rerank(text, candidates(), 10)
        switched.set()
        return result
    with ThreadPoolExecutor(max_workers=2) as pool:
        first = pool.submit(query, 'first')
        second = pool.submit(query, 'second')
        assert first.result(timeout=5) == second.result(timeout=5)
    assert cpu.rank.call_count == 2
    assert search.CrossEncoder.call_count == 2
    assert len(caplog.records) == 1


def test_concurrent_initial_load_failure_latches_cpu_once(search, caplog):
    cpu = ranker()
    search.CrossEncoder.side_effect = [RuntimeError('MPS unavailable'), cpu]
    with ThreadPoolExecutor(max_workers=4) as pool:
        models = list(pool.map(lambda _: search.get_ranker(), range(8)))
    assert all(model is cpu for model in models)
    assert search.CrossEncoder.call_count == 2
    assert len(caplog.records) == 1
