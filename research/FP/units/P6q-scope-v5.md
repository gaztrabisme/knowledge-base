# P6 — frozen bounded cloud extraction scope

Frozen M3 source tokens: 215,505; total provider-token cap: 2,155,532.

Coordinator: put this exact file before Gary before extraction. Approval is its SHA-256. Any edit invalidates approval.

Token cap counts all provider input (including cache reads/writes) and output. Each invocation reserves 2 x (this unit's admitted input byte-token upper bound including CLI overhead/margin + 64,000). Every wire body, including continuations, is bounded by that same unit admission. Stop when the remainder cannot cover the next unit reservation; unknown usage retains the whole reservation and stops the job.

```json
{
  "scope_id": "fp-P6q/quote-strict-v5",
  "snapshot": "fp-P6q/v5",
  "context": {
    "owner_scope": "gary",
    "project_scope": "fp",
    "privacy_scope": "owner-private"
  },
  "profile_file": "profile-v5.json",
  "approved_token_cap": 2155532,
  "sources": [
    {
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:build-reasoning-model",
      "source_revision": "sha256:9cd4d35b94cac84db7802ad5433f3438f1e56b32de79a686da9d78a9ee240cbc",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:domain-specific-small-language-models",
      "source_revision": "sha256:43a0e8274fbcbca8977aca39e6dacc0a541f8bd92a3d11f6b9aecc30c489ea02",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:hands-on-rag-production",
      "source_revision": "sha256:ce76d04177d82a39684aeca8fc08d5875a9c0237b17195688c14173aa8d2c857",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:designing-llm-applications",
      "source_revision": "sha256:ded4eb27614f44357da7d74e5b0641a99903c16b7740e612255e7b11b80d1fb5",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "role": "figure-trial"
    },
    {
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "role": "figure-trial"
    },
    {
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "role": "figure-trial"
    }
  ],
  "units": [
    {
      "unit_id": "natural-language-processing-transformers-p34",
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "medium": "book",
      "locator": {
        "end_line": 2302,
        "kind": "markdown-lines",
        "path": "data/markdown/natural-language-processing-transformers.md",
        "start_line": 2202
      },
      "ordinal": 34,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c583ce07e8c6df15722fbdbfee4e22943ef750e4a9557f486c828124a9a1a560",
      "source_tokens": 1233
    },
    {
      "unit_id": "natural-language-processing-transformers-p82",
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "medium": "book",
      "locator": {
        "end_line": 6286,
        "kind": "markdown-lines",
        "path": "data/markdown/natural-language-processing-transformers.md",
        "start_line": 6212
      },
      "ordinal": 82,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8cb0e614ae52f024dd5a21c2f2aa82e7021698a436bffe418393695fef111aae",
      "source_tokens": 1044
    },
    {
      "unit_id": "natural-language-processing-transformers-p122",
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "medium": "book",
      "locator": {
        "end_line": 9299,
        "kind": "markdown-lines",
        "path": "data/markdown/natural-language-processing-transformers.md",
        "start_line": 9194
      },
      "ordinal": 122,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2a8d54a962830e9129aa3b6a170681ea109a423cba69b453fb6f6c17793584fc",
      "source_tokens": 1342
    },
    {
      "unit_id": "build-reasoning-model-p107",
      "source_id": "book:build-reasoning-model",
      "source_revision": "sha256:9cd4d35b94cac84db7802ad5433f3438f1e56b32de79a686da9d78a9ee240cbc",
      "medium": "book",
      "locator": {
        "end_line": 13518,
        "kind": "markdown-lines",
        "path": "data/markdown/build-reasoning-model.md",
        "start_line": 13452
      },
      "ordinal": 107,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0b9018e354e590d63f04195f9108027a0c9d5e9faf3e930ae9f2715a3eb6e606",
      "source_tokens": 516
    },
    {
      "unit_id": "domain-specific-small-language-models-p20",
      "source_id": "book:domain-specific-small-language-models",
      "source_revision": "sha256:43a0e8274fbcbca8977aca39e6dacc0a541f8bd92a3d11f6b9aecc30c489ea02",
      "medium": "book",
      "locator": {
        "end_line": 1468,
        "kind": "markdown-lines",
        "path": "data/markdown/domain-specific-small-language-models.md",
        "start_line": 1330
      },
      "ordinal": 20,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fb1c9f0c278fc0b291227c113242e3bbffa6494058749abd1dc146bf133ec943",
      "source_tokens": 1402
    },
    {
      "unit_id": "domain-specific-small-language-models-p32",
      "source_id": "book:domain-specific-small-language-models",
      "source_revision": "sha256:43a0e8274fbcbca8977aca39e6dacc0a541f8bd92a3d11f6b9aecc30c489ea02",
      "medium": "book",
      "locator": {
        "end_line": 2472,
        "kind": "markdown-lines",
        "path": "data/markdown/domain-specific-small-language-models.md",
        "start_line": 2369
      },
      "ordinal": 32,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "391b6b66ba3993b8ad9ab412614f812e678405e729fe2611a82cd4db1ba41bcc",
      "source_tokens": 1159
    },
    {
      "unit_id": "domain-specific-small-language-models-p127",
      "source_id": "book:domain-specific-small-language-models",
      "source_revision": "sha256:43a0e8274fbcbca8977aca39e6dacc0a541f8bd92a3d11f6b9aecc30c489ea02",
      "medium": "book",
      "locator": {
        "end_line": 10206,
        "kind": "markdown-lines",
        "path": "data/markdown/domain-specific-small-language-models.md",
        "start_line": 10136
      },
      "ordinal": 127,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1917a907dfc5d4a9d5786bbc68f7d0195b783ed687340e2779ef2cedb4b16d3f",
      "source_tokens": 1020
    },
    {
      "unit_id": "hands-on-rag-production-p91",
      "source_id": "book:hands-on-rag-production",
      "source_revision": "sha256:ce76d04177d82a39684aeca8fc08d5875a9c0237b17195688c14173aa8d2c857",
      "medium": "book",
      "locator": {
        "end_line": 5926,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-rag-production.md",
        "start_line": 5820
      },
      "ordinal": 91,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c661ece167b524455608406e9cdf2b80979dd6d751f4d6b7c7c472c777196aaa",
      "source_tokens": 1173
    },
    {
      "unit_id": "hands-on-rag-production-p103",
      "source_id": "book:hands-on-rag-production",
      "source_revision": "sha256:ce76d04177d82a39684aeca8fc08d5875a9c0237b17195688c14173aa8d2c857",
      "medium": "book",
      "locator": {
        "end_line": 6679,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-rag-production.md",
        "start_line": 6586
      },
      "ordinal": 103,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9f4e060e307da577430a4419a965b5fed0f852a1053f31094fbaf4468629ba2c",
      "source_tokens": 1198
    },
    {
      "unit_id": "designing-llm-applications-p35",
      "source_id": "book:designing-llm-applications",
      "source_revision": "sha256:ded4eb27614f44357da7d74e5b0641a99903c16b7740e612255e7b11b80d1fb5",
      "medium": "book",
      "locator": {
        "end_line": 2376,
        "kind": "markdown-lines",
        "path": "data/markdown/designing-llm-applications.md",
        "start_line": 2266
      },
      "ordinal": 35,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8e9340a2a5ef770790d56f70b7fa731a1af43be3664190ad174ce89c79dd86d1",
      "source_tokens": 1017
    },
    {
      "unit_id": "building-applications-ai-agents-p167",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "chunk_id": "building-applications-ai-agents-p167",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "building-applications-ai-agents-p167"
      },
      "ordinal": 167,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "af19a924eadc0b43f0fdb0d923e35b7ed8280e38ffb50da42bfc087f5651d4b8",
      "source_tokens": 667
    },
    {
      "unit_id": "llmops-p37",
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "medium": "book",
      "locator": {
        "end_line": 2992,
        "kind": "markdown-lines",
        "path": "data/markdown/llmops.md",
        "start_line": 2893
      },
      "ordinal": 37,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9078de9bc232d757c983000ccc0fc823dcafd354b587223857d110a1197aef4b",
      "source_tokens": 1229
    },
    {
      "unit_id": "llmops-p111",
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "medium": "book",
      "locator": {
        "end_line": 6281,
        "kind": "markdown-lines",
        "path": "data/markdown/llmops.md",
        "start_line": 6189
      },
      "ordinal": 111,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "725e107657fa5239cc3f4abed8c0ce47a866734c9c4da1e4e2de3417b1dd12f8",
      "source_tokens": 996
    },
    {
      "unit_id": "llmops-p135",
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "medium": "book",
      "locator": {
        "end_line": 8188,
        "kind": "markdown-lines",
        "path": "data/markdown/llmops.md",
        "start_line": 8093
      },
      "ordinal": 135,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a68a0e46d53d0900fce8e0a991dcfcc8c4f2305ba0d677dcf6a471df5adb8db3",
      "source_tokens": 1125
    },
    {
      "unit_id": "llmops-p136",
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "medium": "book",
      "locator": {
        "end_line": 8230,
        "kind": "markdown-lines",
        "path": "data/markdown/llmops.md",
        "start_line": 8183
      },
      "ordinal": 136,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4ae610a416534c3a8c32486756fb7d8027fac27414b367a571bf2120ce7fbe02",
      "source_tokens": 524
    },
    {
      "unit_id": "understanding-deep-learning-p11",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 942,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 766
      },
      "ordinal": 11,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "23df4ab2729cdba0119471fde0d62e5b83910ffe591e0d76d6ee86986088f9e5",
      "source_tokens": 1926
    },
    {
      "unit_id": "understanding-deep-learning-p12",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1051,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 941
      },
      "ordinal": 12,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1d766f6ac65cd1c1c741392abcf057c7932cafa6b6969aed9e5d8757e600bf1a",
      "source_tokens": 1618
    },
    {
      "unit_id": "understanding-deep-learning-p14",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p14",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p14"
      },
      "ordinal": 14,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b3121461976800706c575285dc3bc5962d8d0b7df37c0c7d257c7d03d057bbeb",
      "source_tokens": 605
    },
    {
      "unit_id": "understanding-deep-learning-p15",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1333,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1237
      },
      "ordinal": 15,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0cd1f4b53122f94e2fe93819bf2d035715c12cafd78e9b1cd1eba7c8e2399ce2",
      "source_tokens": 1177
    },
    {
      "unit_id": "understanding-deep-learning-p23",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 2181,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2063
      },
      "ordinal": 23,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ab3273138606de392a54f7b1aa093203a20d841c26263f4d02019fd1c1a82d5e",
      "source_tokens": 680
    },
    {
      "unit_id": "understanding-deep-learning-p24",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p24",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p24"
      },
      "ordinal": 24,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "dd6a5eab1268cad7aefebb6cb17d7fe85d007daf3cc34dcc238d4c9c1280a9cc",
      "source_tokens": 2124
    },
    {
      "unit_id": "understanding-deep-learning-p27",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 2708,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2527
      },
      "ordinal": 27,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a2d4cb7ef80fd012c0a0c5e4cd4046b42fe4de66c6cf881a079e94c7adc4ab9d",
      "source_tokens": 1910
    },
    {
      "unit_id": "understanding-deep-learning-p28",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 2790,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2705
      },
      "ordinal": 28,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e836e4cf9088efaebb2b5feb25a349245047178ee98429ae7c0eae1e5cb843c5",
      "source_tokens": 660
    },
    {
      "unit_id": "understanding-deep-learning-p30",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 3167,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2991
      },
      "ordinal": 30,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "09cc80f5ca15b72e7fb85671bfe3123924c429dc46b385a68ef5b48bfaf79c22",
      "source_tokens": 1705
    },
    {
      "unit_id": "understanding-deep-learning-p34",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 3694,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 3486
      },
      "ordinal": 34,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3d41d6de4192f4ab69d5c11e8e8886311996057e91965094c1aa80a7a833c776",
      "source_tokens": 1761
    },
    {
      "unit_id": "understanding-deep-learning-p37",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 3988,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 3865
      },
      "ordinal": 37,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3d788dc3871001f150dd7d7c315a3c418fb85370a6d8f2007a559e724c888073",
      "source_tokens": 1250
    },
    {
      "unit_id": "understanding-deep-learning-p38",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 4121,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 3986
      },
      "ordinal": 38,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2242b519a3e70b235ec4ce8f2ea294b24735d0205d0ffb0639a931bbfebc31dd",
      "source_tokens": 1459
    },
    {
      "unit_id": "understanding-deep-learning-p39",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p39",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p39"
      },
      "ordinal": 39,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b70957998e9a391b4dfe930fac6a10551146dec713df123436ee6fc1ed2f30dc",
      "source_tokens": 1357
    },
    {
      "unit_id": "understanding-deep-learning-p40",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 4306,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 4221
      },
      "ordinal": 40,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "84aa8f530d60291e4420383cf6b812ad1b84aef5330991247ec50a2fd0a3a95f",
      "source_tokens": 921
    },
    {
      "unit_id": "understanding-deep-learning-p43",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p43",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p43"
      },
      "ordinal": 43,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c85ae93ee93cf49d5cc61a27bf2729b458a91da29b94a2a0a35e141f34c64039",
      "source_tokens": 1829
    },
    {
      "unit_id": "understanding-deep-learning-p44",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p44",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p44"
      },
      "ordinal": 44,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5aa37de30d232ebb91abe5ca8c91c77a1973d6bc4d6fd14e98e8371a47db2a78",
      "source_tokens": 1575
    },
    {
      "unit_id": "understanding-deep-learning-p47",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 5075,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 4896
      },
      "ordinal": 47,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fbfe6542cac4354b20bb229b25a93e1ddf5f06d684a9c9f0b18c6188d73c2c2e",
      "source_tokens": 1383
    },
    {
      "unit_id": "understanding-deep-learning-p49",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p49",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p49"
      },
      "ordinal": 49,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b011124729de3657410c72d884be51c215eae462d3183dd06d97f20cfbfc49b6",
      "source_tokens": 2024
    },
    {
      "unit_id": "understanding-deep-learning-p50",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 5510,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 5422
      },
      "ordinal": 50,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fcf4412cb0bb39dcc271444159e3ef3f1b2fffd20377d5fad4c35eeec8b7737d",
      "source_tokens": 760
    },
    {
      "unit_id": "understanding-deep-learning-p51",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p51",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p51"
      },
      "ordinal": 51,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b316178a65ce5e06305f94408e232d59daa32bbec667ab4cea3297d5d81bd083",
      "source_tokens": 1436
    },
    {
      "unit_id": "understanding-deep-learning-p54",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p54",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p54"
      },
      "ordinal": 54,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a24f714f385e0d4b74b4edd36915c388ffcb74a80cc9772eaad52d0d8440b081",
      "source_tokens": 2071
    },
    {
      "unit_id": "understanding-deep-learning-p55",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6096,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 5970
      },
      "ordinal": 55,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "eac777bcb6b733a926c96100865567f728e9e9bc33ba1689b4d0e46b9b73be57",
      "source_tokens": 1797
    },
    {
      "unit_id": "understanding-deep-learning-p56",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6218,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 6085
      },
      "ordinal": 56,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fe2a23ded92a572cc50ef328d642a9ab7666064611ac2a40ceee61e2a05ce2b5",
      "source_tokens": 1159
    },
    {
      "unit_id": "understanding-deep-learning-p61",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p61",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p61"
      },
      "ordinal": 61,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e878df10a91c1e9b03fab683215618fe2f27f2c7d1d0522150dbd370da6a7694",
      "source_tokens": 1852
    },
    {
      "unit_id": "understanding-deep-learning-p64",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p64",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p64"
      },
      "ordinal": 64,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2275970495bba6567cbbdd89ee60836cf493b61bb6dfb3a1338f1703f81dffd1",
      "source_tokens": 1679
    },
    {
      "unit_id": "understanding-deep-learning-p65",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p65",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p65"
      },
      "ordinal": 65,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1042e7a78a2365cd64cec2e8fa0a73328866e933d6d4a9f3d720287a5e53e98f",
      "source_tokens": 1941
    },
    {
      "unit_id": "understanding-deep-learning-p67",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 7259,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 7101
      },
      "ordinal": 67,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "efc67cd7ab8c1bfae3d36507ee830db7b696fa469a68856825d35c03ad50a5fa",
      "source_tokens": 1551
    },
    {
      "unit_id": "understanding-deep-learning-p68",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p68",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p68"
      },
      "ordinal": 68,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bb5ea751e2a00b3aa2a7e433a7729e81b952aa7f97fe8ecfa533abb1fdb32287",
      "source_tokens": 799
    },
    {
      "unit_id": "understanding-deep-learning-p72",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p72",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p72"
      },
      "ordinal": 72,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e1b6912202ea1e114e45e83249d443f85975d18294e4b569254508f8c214c417",
      "source_tokens": 1813
    },
    {
      "unit_id": "understanding-deep-learning-p78",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p78",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p78"
      },
      "ordinal": 78,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "160f9fa1ebabaf7930ff0b0ca2d57666023426b08a9bcd4d8e67ff941d36002b",
      "source_tokens": 1809
    },
    {
      "unit_id": "understanding-deep-learning-p82",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8795,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 8667
      },
      "ordinal": 82,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "03f412b3a4d14d62df7a46a00937e171489b73c269f38ca3044c15c53e6566c8",
      "source_tokens": 1843
    },
    {
      "unit_id": "understanding-deep-learning-p83",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p83",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p83"
      },
      "ordinal": 83,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2d53cc4c798e5b40f9b4b3b860a6b892b6aaec0c8210844e869aa6f5067b14d4",
      "source_tokens": 1002
    },
    {
      "unit_id": "understanding-deep-learning-p85",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p85",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p85"
      },
      "ordinal": 85,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3c4459e09e4d4382ba3bdf97942f70b3372c150a890c98a76c2ec8a8ff0d0021",
      "source_tokens": 1831
    },
    {
      "unit_id": "understanding-deep-learning-p87",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p87",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p87"
      },
      "ordinal": 87,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "11341d26b5eda4f48487072a83c9ec6df294e43d509d54566012ae2f1473b0a5",
      "source_tokens": 1035
    },
    {
      "unit_id": "understanding-deep-learning-p88",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 9304,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 9180
      },
      "ordinal": 88,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8605cde06bf4ee4a10e669d8580ee1f51b912d53cfc5765dd153a6d7befa8dbc",
      "source_tokens": 1464
    },
    {
      "unit_id": "understanding-deep-learning-p92",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 9796,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 9758
      },
      "ordinal": 92,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1a7d24071f3f6e535af30efa55480375a9d7e424f499ee5b6792323c21eb2202",
      "source_tokens": 608
    },
    {
      "unit_id": "understanding-deep-learning-p95",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 9950,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 9887
      },
      "ordinal": 95,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f63f33be42f3cf628b0a21e2b1d2a022a4d0f6376b3ca7b82886ab8481367ee0",
      "source_tokens": 1108
    },
    {
      "unit_id": "understanding-deep-learning-p99",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 10346,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 10203
      },
      "ordinal": 99,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5738c2f66b63fc31ef49d8795905e954cf252300f772cccfcea392126082a32a",
      "source_tokens": 1803
    },
    {
      "unit_id": "understanding-deep-learning-p102",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p102",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p102"
      },
      "ordinal": 102,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9b3c29a4465571ac050ced98f854284c4d445f60b16b2957d90f8d509dcd5000",
      "source_tokens": 1784
    },
    {
      "unit_id": "understanding-deep-learning-p103",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p103",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p103"
      },
      "ordinal": 103,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "137bcfa76d9f00bd4addfcc4e2fcb2949de6e09279e5ca0417009c9239f9a140",
      "source_tokens": 1403
    },
    {
      "unit_id": "understanding-deep-learning-p104",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 10913,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 10772
      },
      "ordinal": 104,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2559175b3140e63fb759058c2f1763ae00e3676aa875367ff39e7fe11a131b6b",
      "source_tokens": 1919
    },
    {
      "unit_id": "understanding-deep-learning-p108",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 11164,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11023
      },
      "ordinal": 108,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4d154e58b47ea547f7b08cba29079763ab10aa9ed30d65e6fb467a9b3b009840",
      "source_tokens": 2004
    },
    {
      "unit_id": "understanding-deep-learning-p109",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 11258,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11162
      },
      "ordinal": 109,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "20a5e9d58f645c0288ad187e7e081960d10d295d2df210828d32d0bc908f8948",
      "source_tokens": 1505
    },
    {
      "unit_id": "understanding-deep-learning-p110",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p110",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p110"
      },
      "ordinal": 110,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "be4131e74d1cdeb22a1c7d1c9ca216537e0ce42f3e2ad85636b107ba08c415db",
      "source_tokens": 1272
    },
    {
      "unit_id": "understanding-deep-learning-p111",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p111",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p111"
      },
      "ordinal": 111,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a43ed935dfe4b858d0fc1e33f69acb9882466d3f279a3698ff022c57c3cc8847",
      "source_tokens": 1188
    },
    {
      "unit_id": "understanding-deep-learning-p116",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 11737,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11645
      },
      "ordinal": 116,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "78f068ca7887d27a9d87630f9ec0dc9993cfd72ee390ce180b5f1e2d13084a86",
      "source_tokens": 1231
    },
    {
      "unit_id": "understanding-deep-learning-p117",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p117",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p117"
      },
      "ordinal": 117,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "68ca1feffc2642fa111b59ac5ceadccb3b98729ee7c5a98afeebf770bd8718dd",
      "source_tokens": 1070
    },
    {
      "unit_id": "understanding-deep-learning-p118",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p118",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p118"
      },
      "ordinal": 118,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a16d593514ea0d0d6d569b082c516d65116b90615007ee7a636e329a96a3bb0d",
      "source_tokens": 1507
    },
    {
      "unit_id": "understanding-deep-learning-p123",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 12500,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 12300
      },
      "ordinal": 123,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "57f4e19b36cdbd4b50e80f38b41b5b8a6a5b4b72a20c738902a3f9a9a153e2f0",
      "source_tokens": 1746
    },
    {
      "unit_id": "understanding-deep-learning-p125",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p125",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p125"
      },
      "ordinal": 125,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5e9e296c9a38f7abee36229336cfb568e21bf3458b6b2977cb4b7ff157e01719",
      "source_tokens": 1589
    },
    {
      "unit_id": "understanding-deep-learning-p126",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p126",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p126"
      },
      "ordinal": 126,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b5ac795a6fec39cc349ca52f99a6fa3d9aa64a6b631caed770bc3e1f7f2d44b0",
      "source_tokens": 2100
    },
    {
      "unit_id": "understanding-deep-learning-p128",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13051,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 12840
      },
      "ordinal": 128,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4d0b08fe221955cf955346d570d27c57330ec09a539a76b08080f3226e8c8311",
      "source_tokens": 1735
    },
    {
      "unit_id": "understanding-deep-learning-p129",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13180,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13054
      },
      "ordinal": 129,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "97ec099f70e49a3dcc997514330cc98e7c7e3e48006171c28a69fb0c4c978685",
      "source_tokens": 1619
    },
    {
      "unit_id": "understanding-deep-learning-p130",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13316,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13178
      },
      "ordinal": 130,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b89b5db0bbeeaf95613e5f861eee54cb1df5d20905a3fedc0ec7ee3922b1ad1f",
      "source_tokens": 1122
    },
    {
      "unit_id": "understanding-deep-learning-p134",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13658,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13476
      },
      "ordinal": 134,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c4605743368e6c46ffdccf67d2e5c1458af31f9eef2293427082817ee064e86a",
      "source_tokens": 1789
    },
    {
      "unit_id": "understanding-deep-learning-p135",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p135",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p135"
      },
      "ordinal": 135,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7a399ed3eec9283fd46f8277d2f2adc4a5e93b7df0d021aa86065888ff67978b",
      "source_tokens": 1953
    },
    {
      "unit_id": "understanding-deep-learning-p136",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 14121,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13907
      },
      "ordinal": 136,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "17255770d3aeaa01599bfdd6bf9f38e89264f261a77f3caa631d4f5e2a48614b",
      "source_tokens": 1851
    },
    {
      "unit_id": "understanding-deep-learning-p137",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p137",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p137"
      },
      "ordinal": 137,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a2efce75e73f4bb02f645e1169032b0db7cd9f0018401738f2ebf928b981f243",
      "source_tokens": 731
    },
    {
      "unit_id": "understanding-deep-learning-p139",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p139",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p139"
      },
      "ordinal": 139,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f2518e1bf1f0b5b71c1878b9d0f65cc043caecc2aa2a46a627cee07684f0cff5",
      "source_tokens": 1991
    },
    {
      "unit_id": "understanding-deep-learning-p141",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p141",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p141"
      },
      "ordinal": 141,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d316a53ca2ebce119353db5272f9c2fe60e47cc2641a433ab9f60923a2efda4f",
      "source_tokens": 1059
    },
    {
      "unit_id": "understanding-deep-learning-p142",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p142",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p142"
      },
      "ordinal": 142,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "53472b9e25a3695f7cb99e49f34588c5d27946695edf7831cb21177477c795e0",
      "source_tokens": 2053
    },
    {
      "unit_id": "understanding-deep-learning-p147",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p147",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p147"
      },
      "ordinal": 147,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d03a77adf2c095b4be93d88f1cf11cbf064473130e2acbd8cebacdf56c62b559",
      "source_tokens": 1688
    },
    {
      "unit_id": "understanding-deep-learning-p149",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 15502,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 15316
      },
      "ordinal": 149,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "47afdfce79a14392d6c42e28fe7c9f10ccb17d781dfaff935755daf42d0db0f1",
      "source_tokens": 1793
    },
    {
      "unit_id": "understanding-deep-learning-p150",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p150",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p150"
      },
      "ordinal": 150,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "02f003128887abb40eb15c7a91801797aa76e56c7217d93b0e723a026c31ddce",
      "source_tokens": 730
    },
    {
      "unit_id": "understanding-deep-learning-p152",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p152",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p152"
      },
      "ordinal": 152,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "277852568c7cfd1012db6560b1c0b175180a7fe641765e60a4311a12fc981ec8",
      "source_tokens": 1127
    },
    {
      "unit_id": "understanding-deep-learning-p156",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 16260,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 16081
      },
      "ordinal": 156,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0ecb514b615ede535db901c32e25136cb360feeb375ef74d3c02d4d2aeb0b35b",
      "source_tokens": 1852
    },
    {
      "unit_id": "understanding-deep-learning-p162",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p162",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p162"
      },
      "ordinal": 162,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b889d2882166690b86c778466a68614245d33f29304ff9ac1215f0ea26cedda0",
      "source_tokens": 1122
    },
    {
      "unit_id": "understanding-deep-learning-p164",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 17220,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 17099
      },
      "ordinal": 164,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6fa5c5928b6a647c050f69de178bb532af0b7e311a50d1b79a2ea166152f63bd",
      "source_tokens": 1871
    },
    {
      "unit_id": "understanding-deep-learning-p165",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 17309,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 17216
      },
      "ordinal": 165,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "21993b3c29f15132b986c62f6e33436be6f0e01750b32b0d8dc16009f7cb8022",
      "source_tokens": 838
    },
    {
      "unit_id": "understanding-deep-learning-p166",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 17347,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 17312
      },
      "ordinal": 166,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "69f4d524eb4f231b930a5facd83349eaa35e669ac886c40c4099450ddbc03588",
      "source_tokens": 512
    },
    {
      "unit_id": "understanding-deep-learning-p167",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 17465,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 17345
      },
      "ordinal": 167,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5ca0eb3655c9e681d6ef4933e04b9b945c583a947a34d50e4017d22d95bb5363",
      "source_tokens": 1450
    },
    {
      "unit_id": "understanding-deep-learning-p171",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p171",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p171"
      },
      "ordinal": 171,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7c82c152f5bec70a5282ac7fd42994a8e949f674b0516e0e5629104ce4823e49",
      "source_tokens": 1717
    },
    {
      "unit_id": "understanding-deep-learning-p174",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p174",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p174"
      },
      "ordinal": 174,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "712e8ce850e5ed23155fbc9121a08e0279e6584ec2c45f707e22a1a2a3450f8e",
      "source_tokens": 1407
    },
    {
      "unit_id": "understanding-deep-learning-p175",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 18772,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 18702
      },
      "ordinal": 175,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bfdd44c74ca209b36b8c8ca6dc034101318738a02827f28ed4a260c59dee022f",
      "source_tokens": 957
    },
    {
      "unit_id": "understanding-deep-learning-p180",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 19115,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 19012
      },
      "ordinal": 180,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1154285c7fb0b82f9bc9f34e52394d08d3f980eeb77bd507595eaa8470fbfffd",
      "source_tokens": 1608
    },
    {
      "unit_id": "understanding-deep-learning-p182",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 19258,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 19159
      },
      "ordinal": 182,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "aa513c836bed6b7f91d8ea26170f8323248f4672056f40c37f9886bc82fb4b10",
      "source_tokens": 1348
    },
    {
      "unit_id": "understanding-deep-learning-p184",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 19502,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 19339
      },
      "ordinal": 184,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "72a497f96261ae4410ea7dd4277f0548334f3f56b190887bd314e90b0bb4bc8c",
      "source_tokens": 1862
    },
    {
      "unit_id": "understanding-deep-learning-p185",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p185",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p185"
      },
      "ordinal": 185,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0897e3aaffd72f2fe185fa252fd6a39979b63aeed19f768e3cf14bc0b18f5198",
      "source_tokens": 921
    },
    {
      "unit_id": "understanding-deep-learning-p188",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p188",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p188"
      },
      "ordinal": 188,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8baf069e649b40793e34e233192e76d50d75edf484aebd1197f96d319a5a1681",
      "source_tokens": 1800
    },
    {
      "unit_id": "understanding-deep-learning-p189",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 20256,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 20157
      },
      "ordinal": 189,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "111b3c90cadffaaef43c6859be9d3eee484248525055dec57a19f83ee7555355",
      "source_tokens": 819
    },
    {
      "unit_id": "understanding-deep-learning-p190",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p190",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p190"
      },
      "ordinal": 190,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5a2ec9d26b19faf57599e783ff2932e8f4e6372abb9fc3c38d3774eff7cd8b73",
      "source_tokens": 458
    },
    {
      "unit_id": "understanding-deep-learning-p194",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p194",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p194"
      },
      "ordinal": 194,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "99953c8d61588fdedff6eee2ed0f5daf32f4c18b5f970ad72e387ec7f56cfc97",
      "source_tokens": 546
    },
    {
      "unit_id": "understanding-deep-learning-p201",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p201",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p201"
      },
      "ordinal": 201,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9823e630a9abb4630936fef9a1719c4110993d80d4a2eb8c908b0d5b5c8cad1e",
      "source_tokens": 1332
    },
    {
      "unit_id": "understanding-deep-learning-p202",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p202",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p202"
      },
      "ordinal": 202,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "829be47947aceb3139d5a41fa5e24f0ea904fc32546b4ce455c3c3ca99019b00",
      "source_tokens": 1769
    },
    {
      "unit_id": "understanding-deep-learning-p208",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 21837,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 21783
      },
      "ordinal": 208,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1889f87cdc05e6e9dd87f78baaa6123185855479c5367cbda2c068550e9c6699",
      "source_tokens": 792
    },
    {
      "unit_id": "understanding-deep-learning-p210",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p210",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p210"
      },
      "ordinal": 210,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "afc8c920e871f488dfacb78fb600f950895c22a82a29b03b05755ba3e2997cce",
      "source_tokens": 1561
    },
    {
      "unit_id": "understanding-deep-learning-p211",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p211",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p211"
      },
      "ordinal": 211,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fbb7564eea1600f22902081fbbb83891e82c02ab6ad01cd3a1b93e8314b97f92",
      "source_tokens": 829
    },
    {
      "unit_id": "understanding-deep-learning-p217",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22562,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22432
      },
      "ordinal": 217,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cc0797a59a8402e4c889ba0339dfcc963642430a5e53067adb8ed963a04f1b8d",
      "source_tokens": 1389
    },
    {
      "unit_id": "understanding-deep-learning-p221",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 23075,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22925
      },
      "ordinal": 221,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d47dbf5a5373d15edc76025a2ee14e8aaaaa8dc304e782a58f0ded6b674e90de",
      "source_tokens": 1850
    },
    {
      "unit_id": "understanding-deep-learning-p222",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p222",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p222"
      },
      "ordinal": 222,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "86ec8ec1849a8c6be2883c06c5ed2c7a784db3ad5408e4a83630ed59be3490d9",
      "source_tokens": 2016
    },
    {
      "unit_id": "generative-deep-learning-p0",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 30,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1
      },
      "ordinal": 0,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d9b17ba95c06b7d6b3b5ee3bd53cffabf0bca23b20ce6b301f053c9395a4372e",
      "source_tokens": 376
    },
    {
      "unit_id": "generative-deep-learning-p17",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p17",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p17"
      },
      "ordinal": 17,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "63482ae328d52068640be1035c63f4f38b588fe1443ce859d473f556a63aa7e1",
      "source_tokens": 822
    },
    {
      "unit_id": "generative-deep-learning-p19",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1332,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1283
      },
      "ordinal": 19,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "94ed91fce873887d4da46dabedb447557e030ffc7747cca1dd140aad49888be6",
      "source_tokens": 672
    },
    {
      "unit_id": "generative-deep-learning-p22",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p22",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p22"
      },
      "ordinal": 22,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fbf3850733b5c87b77f53867a790ba73d8c4efa38c907dbc894dd66ef565e5f4",
      "source_tokens": 1832
    },
    {
      "unit_id": "generative-deep-learning-p33",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p33",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p33"
      },
      "ordinal": 33,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e9b956b225be832cb22c7d76b51cc69f0b240128b5741e732830cc6883a17b03",
      "source_tokens": 892
    },
    {
      "unit_id": "generative-deep-learning-p34",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2244,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2199
      },
      "ordinal": 34,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ae1ae3157357123af8d11bffb72840d79227d785a12a0286fc919f38e49eda1a",
      "source_tokens": 464
    },
    {
      "unit_id": "generative-deep-learning-p39",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2502,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2414
      },
      "ordinal": 39,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "19386c606013534c69aa92ded5ca6a8761b49b933844df10d4360e33e9400d66",
      "source_tokens": 1093
    },
    {
      "unit_id": "generative-deep-learning-p42",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2745,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2565
      },
      "ordinal": 42,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "69d188e24bbe73f7330272c81e15bb5dcf5f0cbe70e6c454f602d95d07ebafd2",
      "source_tokens": 1838
    },
    {
      "unit_id": "generative-deep-learning-p46",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2911,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2851
      },
      "ordinal": 46,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cf92a4eb27452a6edcb9fef2e900ab0e8319ca760b6663e65b77ea00f28c7857",
      "source_tokens": 620
    },
    {
      "unit_id": "generative-deep-learning-p67",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3704,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3653
      },
      "ordinal": 67,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5454bdfbb82829e0eb64e3617867a5f433acea314dc5f6fee8c8681fe9ae67c9",
      "source_tokens": 549
    },
    {
      "unit_id": "generative-deep-learning-p68",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3736,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3700
      },
      "ordinal": 68,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9ad59921fa5ef888afb5562d7fdf44ccffcce60068d88010bc685198305ca45c",
      "source_tokens": 469
    },
    {
      "unit_id": "generative-deep-learning-p74",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4032,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3988
      },
      "ordinal": 74,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ab2bd70a15d5af95e1fa311185d9fe69037f1fa746a8c7ce1d28002ed5cf19c0",
      "source_tokens": 576
    },
    {
      "unit_id": "generative-deep-learning-p75",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4077,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4035
      },
      "ordinal": 75,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "28420a77581ae156ac757a5c51f5332f50df479fc08e844ee49cb31b61d71dfb",
      "source_tokens": 597
    },
    {
      "unit_id": "generative-deep-learning-p78",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4224,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4175
      },
      "ordinal": 78,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "24d3d73159c2eca80bed23a793cedc925153cccb482c3a4d4c0321843d9ccf33",
      "source_tokens": 639
    },
    {
      "unit_id": "generative-deep-learning-p80",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4289,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4220
      },
      "ordinal": 80,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "eb152e1e9f7fe53e920ac1e7863d0b51b62172452c82ecf8f523b895196a4472",
      "source_tokens": 892
    },
    {
      "unit_id": "generative-deep-learning-p81",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4379,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4283
      },
      "ordinal": 81,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d37ea0aa82c7e55670ec6bb5dba5844ae1ac32624e43891eb2f19cabd2ec8651",
      "source_tokens": 1281
    },
    {
      "unit_id": "generative-deep-learning-p87",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4698,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4652
      },
      "ordinal": 87,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "82ac879107a6f7abfb28a4f8ce2a97e405fe761fc3056db15b2d8d9b1d810b17",
      "source_tokens": 540
    },
    {
      "unit_id": "generative-deep-learning-p88",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p88",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p88"
      },
      "ordinal": 88,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a4b838122a154fd18b16b023dba939aba2011c8ef73a5f7ac9a9df556f2406b6",
      "source_tokens": 643
    },
    {
      "unit_id": "generative-deep-learning-p89",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p89",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p89"
      },
      "ordinal": 89,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3ac950b2d6851cb76d2e94cf2f436e1033985f1935352be3a2e9b59f43612b93",
      "source_tokens": 403
    },
    {
      "unit_id": "generative-deep-learning-p97",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p97",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p97"
      },
      "ordinal": 97,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5cf4f10d310ea08a05f5d4cb19e68b315df3986e8c9436cc8b06235ab33d755d",
      "source_tokens": 685
    },
    {
      "unit_id": "generative-deep-learning-p106",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p106",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p106"
      },
      "ordinal": 106,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c69e21e3cea0f2ad2654511b1dc112cb9611a8ca72342f294a4189d684f55eb6",
      "source_tokens": 1545
    },
    {
      "unit_id": "generative-deep-learning-p108",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5638,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5604
      },
      "ordinal": 108,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "18de2225e9b169164cb6e8431963568b4c8c36e050742de4a6ac5268790f68e5",
      "source_tokens": 307
    },
    {
      "unit_id": "generative-deep-learning-p112",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5799,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5748
      },
      "ordinal": 112,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9e39b8228c891526b08ecc1296fdd33a56b9eeafd5c5c2fc8f4d38eb20222086",
      "source_tokens": 566
    },
    {
      "unit_id": "generative-deep-learning-p114",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5954,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5836
      },
      "ordinal": 114,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7d16f843ab3a62633482aaaefb1fd067c7b22fc5a20b8f12dedc846670bddabf",
      "source_tokens": 1407
    },
    {
      "unit_id": "generative-deep-learning-p115",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p115",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p115"
      },
      "ordinal": 115,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "79b06319cc5d9a8b857b4a1b36985079ef23e1ff0c7f8d75a267223ac7d0b9df",
      "source_tokens": 1075
    },
    {
      "unit_id": "generative-deep-learning-p116",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p116",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p116"
      },
      "ordinal": 116,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e4216ba1d5eace5b86e14349a43483caa89f78c2e6501b33213382cd3f27e970",
      "source_tokens": 903
    },
    {
      "unit_id": "generative-deep-learning-p117",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6136,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6092
      },
      "ordinal": 117,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d277b506d8a245898ab7a361c14d910cd110879bcf7487361a9ed25624108495",
      "source_tokens": 580
    },
    {
      "unit_id": "generative-deep-learning-p118",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6168,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6132
      },
      "ordinal": 118,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "844c32935f40fe396d1ddf4442945ef8062f8ad175087f87935d0fbdf5610c8b",
      "source_tokens": 460
    },
    {
      "unit_id": "generative-deep-learning-p120",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6246,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6164
      },
      "ordinal": 120,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a1b23d263fe18540e27a924d2d627c9908f02a75bf14a7dbcf7206b8ae8882f6",
      "source_tokens": 957
    },
    {
      "unit_id": "generative-deep-learning-p125",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p125",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p125"
      },
      "ordinal": 125,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e6d2478da472d7f8559fbe588d11222d986acf6cacd806b4acff0b341c07f89f",
      "source_tokens": 1009
    },
    {
      "unit_id": "generative-deep-learning-p127",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6723,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6633
      },
      "ordinal": 127,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2c23f7762d74e2bdec46f8e3c005f85dc23c757cdce8c976fba6329ea4a87997",
      "source_tokens": 1248
    },
    {
      "unit_id": "generative-deep-learning-p129",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6837,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6798
      },
      "ordinal": 129,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4f483f26fbd6c27e01509356846f99d23b7d33d771ac27a8fcdcfec7149d5ac8",
      "source_tokens": 441
    },
    {
      "unit_id": "generative-deep-learning-p131",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6962,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6916
      },
      "ordinal": 131,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "31b8a5f02aac0cab8d4e961df5d18a019567f9681803480b08dc101d5eb869d0",
      "source_tokens": 683
    },
    {
      "unit_id": "generative-deep-learning-p133",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7086,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7037
      },
      "ordinal": 133,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bbd221a93d4d00bc963b6380fe74280e58f7b67b06c4cf33136efbd5f5429caa",
      "source_tokens": 709
    },
    {
      "unit_id": "generative-deep-learning-p134",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p134",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p134"
      },
      "ordinal": 134,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c1323127eef923712fd7bf519c10be5f7fa9289297fa2f4208990531b7799009",
      "source_tokens": 1239
    },
    {
      "unit_id": "generative-deep-learning-p135",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7189,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7140
      },
      "ordinal": 135,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b1049ea5791653c07ea7eacce1e218c402d4b2d1e59c7d332394b695aa3ca7cc",
      "source_tokens": 666
    },
    {
      "unit_id": "generative-deep-learning-p142",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7403,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7365
      },
      "ordinal": 142,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c5027ecd47c80d2396c4db526df645cbf9f7c45dc6624164b51a0db289a6b1a2",
      "source_tokens": 465
    },
    {
      "unit_id": "generative-deep-learning-p143",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7445,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7399
      },
      "ordinal": 143,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5f66341d36bfd87d9b86675fc90dcd3586b575d2bc49ee2d45c5f97227e8b5d6",
      "source_tokens": 568
    },
    {
      "unit_id": "generative-deep-learning-p147",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7648,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7587
      },
      "ordinal": 147,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6d21dc1e3fd9babb3c67e4e3532a93780ea40f685c6f3db119bab2a9dcb887f6",
      "source_tokens": 649
    },
    {
      "unit_id": "generative-deep-learning-p150",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7779,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7747
      },
      "ordinal": 150,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5d0d0c53c76dd98c884ba5aa0de4add8f3b55313b951bb731dd84f173319fbc5",
      "source_tokens": 351
    },
    {
      "unit_id": "generative-deep-learning-p156",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8011,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7897
      },
      "ordinal": 156,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "aefe58cbbf3ce13b481165b165d90fd7cfdb96e379b8014d73a28202c226eddf",
      "source_tokens": 1409
    },
    {
      "unit_id": "generative-deep-learning-p165",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p165",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p165"
      },
      "ordinal": 165,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c6dbb7c90d766c73e465c190e98bff79f1557db8a091f513d5a9bbbae28cf0e1",
      "source_tokens": 744
    },
    {
      "unit_id": "generative-deep-learning-p166",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8340,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8302
      },
      "ordinal": 166,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9a08f934de093cce49707a070601efe03dfaef3f3504b46cbf5e7f820b7e774c",
      "source_tokens": 384
    },
    {
      "unit_id": "generative-deep-learning-p169",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8450,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8403
      },
      "ordinal": 169,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "baac3e903db22b06a7a94bd0ad21bbcaf3bc26d1fd7cefb007fe4a9f6494e68d",
      "source_tokens": 516
    },
    {
      "unit_id": "generative-deep-learning-p172",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8517,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8489
      },
      "ordinal": 172,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "744983cee3b3d3e1f69f381904a1a7c483f397a0a9d592072d56ebcf19740825",
      "source_tokens": 375
    },
    {
      "unit_id": "generative-deep-learning-p174",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8562,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8511
      },
      "ordinal": 174,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "622851e8da7dd1e4f82d2027e78f232bc93012a2a6a8afb2756add5754194d1a",
      "source_tokens": 598
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p0",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 23,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1
      },
      "ordinal": 0,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b2df0cb07ca3cf4fe299f73316de7292cee866f4b2caef3edef3d99925eba166",
      "source_tokens": 341
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p3",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 166,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 80
      },
      "ordinal": 3,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6103f6850eea604f99ab00bf57f17cd9bdda5f517dae95f8d46170b5520e4fed",
      "source_tokens": 1086
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p4",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 210,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 161
      },
      "ordinal": 4,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "156628208308d70a606f384575c963232d6ff12c3c1b4b39694f8b5e4bfb374e",
      "source_tokens": 717
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p17",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 759,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 677
      },
      "ordinal": 17,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3f96646046b2e41344a36be4fd770d80631446d85c621b464af7b4579efbd44e",
      "source_tokens": 1001
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p21",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 993,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 885
      },
      "ordinal": 21,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "079bdd3b181e0db88387914c381b2906725122ed781cfdd133844bfcc8694256",
      "source_tokens": 1504
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p22",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1063,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 990
      },
      "ordinal": 22,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6a457664b5df5a95e206663a3666b161007d4550b82986c417a5368e868488cb",
      "source_tokens": 931
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p26",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1385,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1351
      },
      "ordinal": 26,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f79b5dd537068e67af2acd695077b57fa26729f12f868ce5f4162685026bce79",
      "source_tokens": 470
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p29",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1635,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1601
      },
      "ordinal": 29,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "982dabe5679d3a9d1df18aaaf59c5dc758c0a598105afc32c4fe94cf6dafc74c",
      "source_tokens": 433
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p33",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1855,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1732
      },
      "ordinal": 33,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cc646903b23e8465e6bed2fe9ff5cdacdd8b370d5c1694c7b9a9cd65550b31b7",
      "source_tokens": 1756
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p34",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1880,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1851
      },
      "ordinal": 34,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f4f42c2a59bc45f576efc683eb10839f653ccc5a316c6834a34e5186838f5ce5",
      "source_tokens": 388
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p36",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1954,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1919
      },
      "ordinal": 36,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "17a44d2fb66ad6abce221fae858235a8513076ce7186af3248eebdafe921d418",
      "source_tokens": 432
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p38",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2075,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2004
      },
      "ordinal": 38,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2879b489a4f0d1a4b31f4367f228fc2448c5fd0d2f13d0b8aced56b8b2945ff7",
      "source_tokens": 993
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p42",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2144,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2095
      },
      "ordinal": 42,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2a27a14749d7d370627bf4d8577a6271d56dbc522162c347a7050f16dc4fe8f2",
      "source_tokens": 637
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p43",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2231,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2138
      },
      "ordinal": 43,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "835b3df2c63a4b241d8057bed00b7536298ef84a27ef5d5d34088d52bb133226",
      "source_tokens": 1285
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p45",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2388,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2367
      },
      "ordinal": 45,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "65bfbaf7d2b2fe93af1922d6b5312ff8f113114e0b5e84e8b5fbd2f3d2cf3aa1",
      "source_tokens": 299
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p46",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2420,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2386
      },
      "ordinal": 46,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "376257aeab81b30e711778b98c4ef6a389e03d5155181b86b93602272e9c6f18",
      "source_tokens": 440
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p50",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2770,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2656
      },
      "ordinal": 50,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ec0f11c4d247f59473e1ce23cd7f47f48b4b9704d3e9100bbbe1e47955904a66",
      "source_tokens": 1502
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p57",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3253,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3169
      },
      "ordinal": 57,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fb857346466188d0699ed3074393b3fd190732ac0bebac8722cde644d11e4400",
      "source_tokens": 940
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p62",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3609,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3487
      },
      "ordinal": 62,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3124698de641f36c472bfee8b7a2c40df2f9b29bafe27cb2ace23b3a6b4759ab",
      "source_tokens": 1264
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p64",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3795,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3728
      },
      "ordinal": 64,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a2431bc9634560941e764cf41a676ef97bdf2c89a6d1b8aea9ef5c081368a510",
      "source_tokens": 510
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p70",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4207,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4138
      },
      "ordinal": 70,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "67db6a9c8cbad019c5d8301af4d4f8a3f08f4259f8c12f8306a7e8d43b4afa09",
      "source_tokens": 899
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p76",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4414,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4367
      },
      "ordinal": 76,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e3432493a6eb194869ec45cfced2358c942b6dee65dd49bfce397028d7bb6bf1",
      "source_tokens": 596
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p77",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4523,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4409
      },
      "ordinal": 77,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "abdaa32b8008fb38224d2d2f3a49cd1f5f04a7c4907cf3cb9e2d973f31e64996",
      "source_tokens": 1500
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p80",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4727,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4646
      },
      "ordinal": 80,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5625f91bebe85e188885c69e067638eb7f61b0905c6aaed635967d9df51bae97",
      "source_tokens": 1095
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p88",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p88",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p88"
      },
      "ordinal": 88,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ee0151050c96300d207b9cac37a03b77b0aace850d36f0764109296a0be592b2",
      "source_tokens": 1229
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p89",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5205,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5150
      },
      "ordinal": 89,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e5b28b404ffef8cc47a716c88e782af0149d4e234f4295466422e08aa4ccd373",
      "source_tokens": 663
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p91",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5292,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5223
      },
      "ordinal": 91,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0f67abb435f7cd9a640792695194da931a704333662f89fa92204b1a9d80ed4d",
      "source_tokens": 887
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p97",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5694,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5646
      },
      "ordinal": 97,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "04bad813a1cae0f3cd8e6228a7773c77a79f64c3b9d24a96136ccc144ce8ac2d",
      "source_tokens": 632
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p102",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p102",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p102"
      },
      "ordinal": 102,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0dfff0c739f83cd4f95605294292e74bdd08d5e9dea69395fc7acdf6b61f8d9f",
      "source_tokens": 1460
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p103",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6160,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6007
      },
      "ordinal": 103,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "84a2ec2ae158a3c808186cdf45e5edaceeecd83fb25ef246f49aff522dc29901",
      "source_tokens": 2037
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p105",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p105",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p105"
      },
      "ordinal": 105,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "258841a806e3b0d4f8f5555e89de82eb0974686e24ce3c0a8b5d51c9fb8dfc7f",
      "source_tokens": 1448
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p108",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6574,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6526
      },
      "ordinal": 108,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1d3126f28f095007490f43bdac7b7e5869304a65c418014f8f5607282b7ba0b3",
      "source_tokens": 593
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p109",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6702,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6568
      },
      "ordinal": 109,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b1f8c6b21f15c264239ad116e0ca809bd3ad430564c1934b549c87babb8e5355",
      "source_tokens": 1725
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p110",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6743,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6692
      },
      "ordinal": 110,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d08100dcb085bbd6af01d09531131d9ce4c23b4d6e8b5e555925d67a1318b298",
      "source_tokens": 681
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p114",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6938,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6861
      },
      "ordinal": 114,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e180dd96ae2c90ec2582dc1c4f92754399c6a317217e7fb7afbb724fed66b766",
      "source_tokens": 1031
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p117",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 7042,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6996
      },
      "ordinal": 117,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "46a9687d2cf31dec1989f57e5a827457321f0e80853084050720483f3911bfc0",
      "source_tokens": 591
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p118",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 7082,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 7035
      },
      "ordinal": 118,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "70c106800b16568184ecb905f2ec89cb66a22762b17dbe2b264560e858d5e9c5",
      "source_tokens": 617
    }
  ],
  "subscopes": [],
  "requirements": [],
  "reextraction": {
    "reason": [
      "non-exact quotation"
    ],
    "selection_rule": "status == quarantined AND errors == [non-exact quotation]",
    "base_scope": "research/FP/units/P6-scope-v3-attested.md",
    "base_scope_sha256": "bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf",
    "base_run": "data/fp/graph/P6n-v3/run",
    "base_run_sha256": "6082fda28bfdf2ff7d3ddb495c9e5cb89409763852e5f2fb57f5d9e9feba86d6",
    "base_database": "data/fp/graph/P6n-v3/graph.duckdb",
    "base_database_sha256": "97a906dde118473d9c9d4650c6e84c1ce7d269b83a7104089bb87b6d0ba9d4b8",
    "base_tokens_charged": 3986330,
    "original_token_cap": 6141862
  },
  "transport_bound_review": {
    "reviewer": "coordinator on Gary's delegation",
    "evidence_record": "research/FP/units/P6q-dispatch-checks.json sha256:4c935b5b3534d37ed8d310cf2886e9408e68e25ca273b2118ffc6b1f09ba7051",
    "profile_sha256": "c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b",
    "invocation_bound_verified": true,
    "max_dispatches_per_invocation": 2,
    "single_request_bound_verified": false,
    "per_unit_input_bound_verified": true,
    "historical_subscription_attestation": "research/FP/units/P6m-live-attestation.json sha256:969cb92763acdee19ca6a064543a1117e78b15e878f4d4b0e5d27cb7f460e175"
  },
  "refreeze": {
    "previous_scope_sha256": "c4b5db225a96b6eca1c3b0d53daf59b4680d171689c60e9662ac5620a39fa8c5",
    "previous_profile_sha256": "eb3a5c6d71e7678f1d3960fa9857b285a77d2e3f664942f31befcc9203a26086",
    "previous_selection_sha256": "7ce01a99ce507369dd1e9f087ee1c3bdb602e253f453f899eb12a0246179d74d",
    "authority": "Gary's Unit P6q instruction; same units and same remaining cap"
  },
  "schema_version": "fp-graph-scope/v1",
  "status": "frozen-for-approval",
  "pending": [],
  "profile_sha256": "c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b",
  "calibration_sha256": "d8bcce02db0122b27b92421f1542c674deac0a6c9f7da7af484daaa984e8d813",
  "input_admissions": {
    "natural-language-processing-transformers-p34": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9050,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59050,
      "input_limit": 1000000,
      "admitted": true
    },
    "natural-language-processing-transformers-p82": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57517,
      "input_limit": 1000000,
      "admitted": true
    },
    "natural-language-processing-transformers-p122": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8936,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58936,
      "input_limit": 1000000,
      "admitted": true
    },
    "build-reasoning-model-p107": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5268,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55268,
      "input_limit": 1000000,
      "admitted": true
    },
    "domain-specific-small-language-models-p20": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9229,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59229,
      "input_limit": 1000000,
      "admitted": true
    },
    "domain-specific-small-language-models-p32": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8213,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58213,
      "input_limit": 1000000,
      "admitted": true
    },
    "domain-specific-small-language-models-p127": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7382,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57382,
      "input_limit": 1000000,
      "admitted": true
    },
    "hands-on-rag-production-p91": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8633,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58633,
      "input_limit": 1000000,
      "admitted": true
    },
    "hands-on-rag-production-p103": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8796,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58796,
      "input_limit": 1000000,
      "admitted": true
    },
    "designing-llm-applications-p35": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7593,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57593,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p167": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6887,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56887,
      "input_limit": 1000000,
      "admitted": true
    },
    "llmops-p37": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8556,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58556,
      "input_limit": 1000000,
      "admitted": true
    },
    "llmops-p111": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7726,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57726,
      "input_limit": 1000000,
      "admitted": true
    },
    "llmops-p135": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9011,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59011,
      "input_limit": 1000000,
      "admitted": true
    },
    "llmops-p136": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5751,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55751,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p11": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10303,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60303,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p12": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10134,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60134,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p14": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5681,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55681,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p15": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7410,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57410,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p23": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4971,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54971,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p24": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10862,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60862,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p27": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10591,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60591,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p28": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5481,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55481,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p30": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8956,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58956,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p34": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10213,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60213,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p37": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7834,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57834,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p38": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8414,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58414,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p39": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9202,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59202,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p40": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7065,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57065,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p43": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10650,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60650,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p44": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9204,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59204,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p47": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7458,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57458,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p49": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9540,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59540,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p50": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5519,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55519,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p51": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9381,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59381,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p54": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11783,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61783,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p55": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9795,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59795,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p56": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6815,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56815,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p61": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11143,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61143,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p64": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11001,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61001,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p65": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11657,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61657,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p67": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9470,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59470,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p68": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6544,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56544,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p72": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10646,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60646,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p78": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10147,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60147,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p82": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10549,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60549,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p83": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7329,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57329,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p85": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10120,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60120,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p87": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6878,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56878,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p88": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9379,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59379,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p92": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5863,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55863,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p95": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8001,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58001,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p99": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10210,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60210,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p102": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10618,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60618,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p103": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9187,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59187,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p104": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11459,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61459,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p108": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11999,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61999,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p109": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9895,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59895,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p110": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7982,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57982,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p111": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8193,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58193,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p116": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8650,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58650,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p117": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7685,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57685,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p118": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9598,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59598,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p123": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9798,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59798,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p125": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9461,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59461,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p126": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11891,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61891,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p128": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8529,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58529,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p129": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10348,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60348,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p130": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7930,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57930,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p134": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9616,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59616,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p135": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9833,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59833,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p136": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9765,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59765,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p137": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6125,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56125,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p139": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11852,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61852,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p141": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7821,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57821,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p142": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10809,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60809,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p147": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8966,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58966,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p149": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9408,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59408,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p150": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5595,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55595,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p152": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7546,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57546,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p156": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9731,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59731,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p162": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7530,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57530,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p164": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10312,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60312,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p165": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5921,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55921,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p166": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5469,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55469,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p167": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8468,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58468,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p171": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7769,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57769,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p174": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8982,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58982,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p175": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7381,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57381,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p180": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59517,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p182": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8328,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58328,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p184": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10558,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60558,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p185": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6722,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56722,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p188": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8845,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58845,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p189": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5797,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55797,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p190": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5267,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55267,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p194": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4728,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54728,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p201": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8879,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58879,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p202": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10294,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60294,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p208": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6692,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56692,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p210": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9619,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59619,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p211": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6454,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56454,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p217": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8275,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58275,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p221": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10311,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60311,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p222": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9585,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59585,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p0": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4968,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54968,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p17": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7023,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57023,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p19": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6310,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56310,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p22": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10717,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60717,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p33": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6896,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56896,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p34": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5211,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55211,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p39": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7734,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57734,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p42": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60517,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p46": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5649,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55649,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p67": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5250,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55250,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p68": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5014,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55014,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p74": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5740,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55740,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p75": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6068,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56068,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p78": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5810,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55810,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p80": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6549,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56549,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p81": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8512,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58512,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p87": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5151,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55151,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p88": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5790,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55790,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p89": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4698,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54698,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p97": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6338,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56338,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p106": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9764,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59764,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p108": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4459,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54459,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p112": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5520,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55520,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p114": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8966,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58966,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p115": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7908,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57908,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p116": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7095,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57095,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p117": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5745,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55745,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p118": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5280,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55280,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p120": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7289,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57289,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p125": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7687,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57687,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p127": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8813,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58813,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p129": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5006,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55006,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p131": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5567,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55567,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p133": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5282,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55282,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p134": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7472,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57472,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p135": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6238,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56238,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p142": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5176,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55176,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p143": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5582,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55582,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p147": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5681,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55681,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p150": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4506,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54506,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p156": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9387,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59387,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p165": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6401,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56401,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p166": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4745,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54745,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p169": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5614,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55614,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p172": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4597,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54597,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p174": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5718,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55718,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p0": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4703,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54703,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p3": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8387,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58387,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p4": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6515,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56515,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p17": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8178,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58178,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p21": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10389,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60389,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p22": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7257,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57257,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p26": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5389,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55389,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p29": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5124,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55124,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p33": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11110,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61110,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p34": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4683,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54683,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p36": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5177,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55177,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p38": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7759,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57759,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p42": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5992,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55992,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p43": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9085,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59085,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p45": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4587,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54587,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p46": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5210,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55210,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p50": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9754,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59754,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p57": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7362,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57362,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p62": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8313,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58313,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p64": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4928,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54928,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p70": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7429,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57429,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p76": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6059,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56059,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p77": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10320,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60320,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p80": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8462,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58462,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p88": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9064,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59064,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p89": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6351,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56351,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p91": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7364,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57364,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p97": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6185,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56185,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p102": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10179,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60179,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p103": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11346,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61346,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p105": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9620,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59620,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p108": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5902,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55902,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p109": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11527,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61527,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p110": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6270,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56270,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p114": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8159,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58159,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p117": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5808,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55808,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p118": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6188,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56188,
      "input_limit": 1000000,
      "admitted": true
    }
  },
  "budget": {
    "estimated_tokens_in": 725764,
    "estimated_tokens_out": 595896,
    "recommendation": 1904073,
    "formula": "ceil(1.25 * sum(unit_source_tokens * medium_provider_tokens / medium_source_tokens)) + per_invocation_reserve",
    "per_unit_reservation_min": 236918,
    "per_unit_reservation_max": 251998,
    "approved_total_cap": 2155532,
    "reservation_policy": "2 x (unit admitted input byte-token upper bound + 64,000); drawn from the approved total, never added to it"
  },
  "token_cap": 2155532
}
```
