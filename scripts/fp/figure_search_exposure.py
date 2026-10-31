"""Probe actual MCP registration and default hybrid routing without model calls."""
import asyncio
from contextlib import nullcontext
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

TEXT_COLLECTIONS = {'developer_knowledge', 'developer_knowledge_v11'}
TOOLS = {'search', 'search_book', 'read_chunk', 'get_chapter', 'list_books', 'grep_books',
         'search_philosophy', 'list_philosophy', 'wiki_search', 'wiki_read'}


def require(condition, message):
    if not condition:
        raise ValueError('figure search exposed by default: ' + message)


async def verify_tools(mcp):
    from fastmcp import Client
    # MCP list_tools executes the real server registry, without server.main's
    # Qdrant boot or any search/model operation.
    async with Client(mcp) as client:
        tools = await client.list_tools()
    names = {tool.name for tool in tools}
    require({'search', 'search_book'} <= names, 'text MCP search tools missing')
    require(names <= TOOLS, 'unreviewed MCP tools: ' + ', '.join(sorted(names - TOOLS)))
    for tool in tools:
        schema = tool.input_schema
        for name, field in schema.get('properties', {}).items():
            if any(word in name.lower() for word in ('figure', 'image', 'vision')):
                require(field.get('default') in (None, False, ''), tool.name + '.' + name)
            default = str(field.get('default', '')).lower()
            require(not any(word in default for word in ('figure', 'image', 'vision')),
                    tool.name + '.' + name + ' default')
    return sorted(names)


class TextProbeClient:
    def __init__(self, populated):
        self.populated = populated
        self.collections = []

    def query_points(self, *, collection_name, **kwargs):
        require(collection_name in TEXT_COLLECTIONS, 'queried ' + collection_name)
        self.collections.append(collection_name)
        points = [SimpleNamespace(id='text-probe', score=10., payload={
            'book': 'probe', 'book_title': 'Probe', 'parent_id': 'probe-p1',
            'child_id': 'probe-p1-c0', 'child_text': 'Probe', 'parent_text': 'Probe'})]
        return SimpleNamespace(points=points if self.populated else [])


def verify_hybrid(search):
    """Exercise both empty and populated text results with all options omitted."""

    for populated in (False, True):
        client = TextProbeClient(populated)
        search('figure search exclusion probe', client=client)
        require(bool(client.collections), 'normal hybrid search did not query text')


async def verify_server_routes(server):
    from fastmcp import Client
    from unittest.mock import patch
    for populated in (False, True):
        fake = TextProbeClient(populated)
        with patch.object(server, 'get_client', lambda: fake):
            async with Client(server.mcp) as client:
                await client.call_tool('search', {'query': 'figure search exclusion probe'})
                await client.call_tool('search_book', {'book': next(iter(server.BOOKS)),
                                                      'query': 'figure search exclusion probe'})
        require(len(fake.collections) >= 2, 'MCP search routes did not query text')


def probe(checkout):
    """Run in a fresh process so MAIN and the worktree cannot share import state."""
    from unittest.mock import patch
    # Tool logging is optional and must not write into the live checkout.
    os.environ.pop('KB_CALL_LOG', None)
    sys.path.insert(0, str(Path(checkout).resolve()))
    from knowledge_base import embedder

    def forbidden(*args, **kwargs):
        raise ValueError('figure search exposed by default: figure/model path invoked')

    # Guard the actual model entry points before importing search or the server.
    with patch.object(embedder, 'load_model', forbidden), \
         patch.object(embedder, 'encode_texts', forbidden):
        from knowledge_base import search, server
        # The live checkout can predate the optional figure callable entirely.
        figure_guard = nullcontext()
        if importlib.util.find_spec('knowledge_base.figure_search') is not None:
            from knowledge_base import figure_search
            figure_guard = patch.object(figure_search, 'figure_search', forbidden)
        require(Path(server.__file__).resolve().is_relative_to(Path(checkout).resolve()),
                'server import escaped checkout')
        with patch.object(search, 'embed_texts', lambda texts, **kw: [[0.] * 768 for _ in texts]), \
             patch.object(search, 'text_to_sparse_vector', lambda _: SimpleNamespace(indices=[1], values=[1.])), \
             patch.object(search, '_rerank', lambda query, rows, top_k: rows[:top_k]), \
             figure_guard:
            tools = asyncio.run(verify_tools(server.mcp))
            verify_hybrid(search.hybrid_search)
            # Also exercise the server's actual routing wrapper with a fake client.
            verify_hybrid(server.hybrid_search)
            asyncio.run(verify_server_routes(server))
    print(json.dumps(dict(checkout=str(Path(checkout).resolve()), tools=tools,
                          default_figure_search=False, model_calls=0)))


def verify_default_exposure(checkout):
    result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), '--probe-defaults', str(checkout)],
        cwd=checkout, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1',
                           'HF_HUB_OFFLINE': '1', 'TRANSFORMERS_OFFLINE': '1'},
        capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise ValueError('figure search default exposure could not be verified for '
                         + str(checkout) + ': ' + result.stdout + result.stderr)
    result_record = json.loads(result.stdout)
    require(result_record['default_figure_search'] is False, 'probe did not confirm exclusion')
    print('PASS: default MCP tools and hybrid_search have no figure search: ' + str(checkout))


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] != '--probe-defaults':
        raise SystemExit('usage: figure_search_exposure.py --probe-defaults CHECKOUT')
    probe(sys.argv[2])
