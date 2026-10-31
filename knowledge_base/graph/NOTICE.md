# Copied and adapted sources

LitGraph, copyright (c) 2026 gaztrabisme, MIT license, read-only source:
`/Users/GaryT/Documents/Work/products/litgraph`, commit
`1820290682cf1e4f424deea2ba2843b51a84d772`.
`schema.sql` adapts `src/litgraph/db.py`'s documents, immutable raw extractions,
mentions, canonical nodes and aliases. `tools.py` adapts `src/litgraph/tools.py`'s
source-linked edge reads, bounded results and explicit omitted counts.
Entity resolution was inspected in `src/litgraph/resolve.py`; its cosine merging
is deliberately replaced by identifier/version matching and recorded review.
Working files may contain another session's changes; the copied design was
compared to the source checkout, whose commit is recorded above.

MIT license: Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the "Software"), to
deal in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions: The above copyright notice and this
permission notice shall be included in all copies or substantial portions of the
Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

M6C: `/Users/GaryT/Documents/Work/tools/kbu-2026-10-07/M6C`.
`vendor/m6c_adapter.py` is a byte-for-byte copy of `cli_adapters.py`.
`vendor/prompt.txt` is the unchanged M3 prompt. `vendor/m3_validator.py` contains
verbatim M3 NODE_TYPES, EDGE_TYPES and validate(), without the request code.
`vendor/provenance.json` records M6C's unborn HEAD and copied byte hashes;
the adapter working bytes, rather than a clean-commit assumption, are the pin.
No M3 or M6C model requests execute on import. The adapter is used only for Haiku.
