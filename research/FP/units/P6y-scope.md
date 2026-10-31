# P6 — frozen bounded cloud extraction scope

Frozen M3 source tokens: 662,382; total provider-token cap: 6,141,862.

Coordinator: put this exact file before Gary before extraction. Approval is its SHA-256. Any edit invalidates approval.

Token cap counts all provider input (including cache reads/writes) and output. Each invocation reserves 2 x (this unit's admitted input byte-token upper bound including CLI overhead/margin + 64,000). Every wire body, including continuations, is bounded by that same unit admission. Stop when the remainder cannot cover the next unit reservation; unknown usage retains the whole reservation and stops the job.

```json
{
  "scope_id": "fp-P6y/full-quote-strict-v5",
  "snapshot": "fp-P6y/v5",
  "context": {
    "owner_scope": "gary",
    "project_scope": "fp",
    "privacy_scope": "owner-private"
  },
  "sources": [
    {
      "source_id": "book:hands-on-large-language-models",
      "source_revision": "sha256:c388992f59fac0175eea02e861856bd5c693eaa954d9067211fdca67cbf45330",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:transformers-in-action",
      "source_revision": "sha256:691b957a2dd4d4db5a278843ab185daf79021fc69fe488b90a89a42aada4a0aa",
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
      "source_id": "book:ai-powered-search",
      "source_revision": "sha256:f850fa614bee341c4dce66acdf2a6dba303658a854dadb3c465b8443ff5555c9",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:designing-llm-applications",
      "source_revision": "sha256:ded4eb27614f44357da7d74e5b0641a99903c16b7740e612255e7b11b80d1fb5",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:generative-ai-in-action",
      "source_revision": "sha256:30872aa77930b9d700018e39592766059e71e991785b55a953f351710d4e2151",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:illustrated-guide-ai-agents",
      "source_revision": "sha256:cc4966f8be1e9bee9b7cb1c6c70315eac5d368c0077960d581f5dd4da3047f54",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:llms-in-production",
      "source_revision": "sha256:514b7477f2a35ed1221af1eafb66ef5b6261773ecdc8413e0a9011f366d01741",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:llmops",
      "source_revision": "sha256:38f65f0fb4994bc8d21df42a5592ec48fbf0a321d49e23ff5bf18b8c4584ea07",
      "role": "answer-benefit"
    },
    {
      "source_id": "book:building-reliable-ai-systems",
      "source_revision": "sha256:87026be8155c208818fabb4bc49b21539cda58bd3e6e94ba0354b3e023ed557e",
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
      "unit_id": "hands-on-large-language-models-p59",
      "source_id": "book:hands-on-large-language-models",
      "source_revision": "sha256:c388992f59fac0175eea02e861856bd5c693eaa954d9067211fdca67cbf45330",
      "medium": "book",
      "locator": {
        "end_line": 2120,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-large-language-models.md",
        "start_line": 2049
      },
      "ordinal": 59,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "06872c6985d9a334d1ed79e0af19172fbd00ac3ade5ff70d67ebae0feb04b5f8",
      "source_tokens": 1749
    },
    {
      "unit_id": "hands-on-large-language-models-p87",
      "source_id": "book:hands-on-large-language-models",
      "source_revision": "sha256:c388992f59fac0175eea02e861856bd5c693eaa954d9067211fdca67cbf45330",
      "medium": "book",
      "locator": {
        "end_line": 3577,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-large-language-models.md",
        "start_line": 3494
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
      "content_sha256": "b5643937e75b217989ca1366190d67ae96882b6818880a2822557af8ad88702d",
      "source_tokens": 923
    },
    {
      "unit_id": "hands-on-large-language-models-p91",
      "source_id": "book:hands-on-large-language-models",
      "source_revision": "sha256:c388992f59fac0175eea02e861856bd5c693eaa954d9067211fdca67cbf45330",
      "medium": "book",
      "locator": {
        "end_line": 3899,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-large-language-models.md",
        "start_line": 3837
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
      "content_sha256": "f73d3f4e18b876bbf45163bfed28247eae40adbfbc01f066d227cda3eb74627f",
      "source_tokens": 885
    },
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
      "unit_id": "natural-language-processing-transformers-p170",
      "source_id": "book:natural-language-processing-transformers",
      "source_revision": "sha256:937356f08918d9a09b4dafb144d7755f2fcc43df33678c7336ebba376707cc75",
      "medium": "book",
      "locator": {
        "end_line": 12705,
        "kind": "markdown-lines",
        "path": "data/markdown/natural-language-processing-transformers.md",
        "start_line": 12614
      },
      "ordinal": 170,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4b8e0d1d3be047d5eb4cd6af0a96060b19af3d708df0894047a0f253e7bbf9c8",
      "source_tokens": 1205
    },
    {
      "unit_id": "transformers-in-action-p26",
      "source_id": "book:transformers-in-action",
      "source_revision": "sha256:691b957a2dd4d4db5a278843ab185daf79021fc69fe488b90a89a42aada4a0aa",
      "medium": "book",
      "locator": {
        "end_line": 1095,
        "kind": "markdown-lines",
        "path": "data/markdown/transformers-in-action.md",
        "start_line": 996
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
      "content_sha256": "13fbda1f0ed72c0a8169fa35ad124d5328c52ec1665a4ac5473949fe8a86dc65",
      "source_tokens": 1765
    },
    {
      "unit_id": "transformers-in-action-p69",
      "source_id": "book:transformers-in-action",
      "source_revision": "sha256:691b957a2dd4d4db5a278843ab185daf79021fc69fe488b90a89a42aada4a0aa",
      "medium": "book",
      "locator": {
        "end_line": 2698,
        "kind": "markdown-lines",
        "path": "data/markdown/transformers-in-action.md",
        "start_line": 2671
      },
      "ordinal": 69,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c7064900e3eb9ba6aa9b5d961b61bbd15dfc978149f7a1b2452afb06a67fd548",
      "source_tokens": 936
    },
    {
      "unit_id": "transformers-in-action-p104",
      "source_id": "book:transformers-in-action",
      "source_revision": "sha256:691b957a2dd4d4db5a278843ab185daf79021fc69fe488b90a89a42aada4a0aa",
      "medium": "book",
      "locator": {
        "end_line": 5232,
        "kind": "markdown-lines",
        "path": "data/markdown/transformers-in-action.md",
        "start_line": 5174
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
      "content_sha256": "adbf9f9f28f8e9a29b7514536f80ace875935430bb4e493704b57e76587d0485",
      "source_tokens": 1334
    },
    {
      "unit_id": "build-reasoning-model-p38",
      "source_id": "book:build-reasoning-model",
      "source_revision": "sha256:9cd4d35b94cac84db7802ad5433f3438f1e56b32de79a686da9d78a9ee240cbc",
      "medium": "book",
      "locator": {
        "end_line": 5354,
        "kind": "markdown-lines",
        "path": "data/markdown/build-reasoning-model.md",
        "start_line": 5194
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
      "content_sha256": "3b7e7a8366be873b5dd7e299a0a361393d4c521ef9e01bd61fc05541a543f6c6",
      "source_tokens": 1593
    },
    {
      "unit_id": "build-reasoning-model-p65",
      "source_id": "book:build-reasoning-model",
      "source_revision": "sha256:9cd4d35b94cac84db7802ad5433f3438f1e56b32de79a686da9d78a9ee240cbc",
      "medium": "book",
      "locator": {
        "end_line": 8805,
        "kind": "markdown-lines",
        "path": "data/markdown/build-reasoning-model.md",
        "start_line": 8639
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
      "content_sha256": "d4fa1ddc55990e8f31062d98d04f23d7c74071a852e5af6c727c0da0669248a4",
      "source_tokens": 1613
    },
    {
      "unit_id": "build-reasoning-model-p106",
      "source_id": "book:build-reasoning-model",
      "source_revision": "sha256:9cd4d35b94cac84db7802ad5433f3438f1e56b32de79a686da9d78a9ee240cbc",
      "medium": "book",
      "locator": {
        "end_line": 13455,
        "kind": "markdown-lines",
        "path": "data/markdown/build-reasoning-model.md",
        "start_line": 13319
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
      "content_sha256": "5bfcdc04fd4c88208f96aad1cab595f6c948b950b11c44606231b935816dee3b",
      "source_tokens": 1773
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
      "unit_id": "domain-specific-small-language-models-p109",
      "source_id": "book:domain-specific-small-language-models",
      "source_revision": "sha256:43a0e8274fbcbca8977aca39e6dacc0a541f8bd92a3d11f6b9aecc30c489ea02",
      "medium": "book",
      "locator": {
        "end_line": 8854,
        "kind": "markdown-lines",
        "path": "data/markdown/domain-specific-small-language-models.md",
        "start_line": 8751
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
      "content_sha256": "470857fcf388e74516138ac80e98a620c8ce38735bdf3c5d07bf611733a50063",
      "source_tokens": 1183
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
      "unit_id": "hands-on-rag-production-p48",
      "source_id": "book:hands-on-rag-production",
      "source_revision": "sha256:ce76d04177d82a39684aeca8fc08d5875a9c0237b17195688c14173aa8d2c857",
      "medium": "book",
      "locator": {
        "end_line": 2931,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-rag-production.md",
        "start_line": 2793
      },
      "ordinal": 48,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b0e7faeb7e5d94769307c9aca3828671e9c5d8b1db97498c9f4079076a193086",
      "source_tokens": 1748
    },
    {
      "unit_id": "hands-on-rag-production-p80",
      "source_id": "book:hands-on-rag-production",
      "source_revision": "sha256:ce76d04177d82a39684aeca8fc08d5875a9c0237b17195688c14173aa8d2c857",
      "medium": "book",
      "locator": {
        "end_line": 5201,
        "kind": "markdown-lines",
        "path": "data/markdown/hands-on-rag-production.md",
        "start_line": 5092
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
      "content_sha256": "a9a7230e29e036f6a99a0a1797999fd8196c989da5f3b3c7136e0d5ab325b9b3",
      "source_tokens": 1302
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
      "unit_id": "ai-powered-search-p48",
      "source_id": "book:ai-powered-search",
      "source_revision": "sha256:f850fa614bee341c4dce66acdf2a6dba303658a854dadb3c465b8443ff5555c9",
      "medium": "book",
      "locator": {
        "end_line": 1520,
        "kind": "markdown-lines",
        "path": "data/markdown/ai-powered-search.md",
        "start_line": 1475
      },
      "ordinal": 48,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "335ffdafeeef7c8ce248b0b7c64195a353053f466930f467af44e2b24925b237",
      "source_tokens": 944
    },
    {
      "unit_id": "ai-powered-search-p103",
      "source_id": "book:ai-powered-search",
      "source_revision": "sha256:f850fa614bee341c4dce66acdf2a6dba303658a854dadb3c465b8443ff5555c9",
      "medium": "book",
      "locator": {
        "end_line": 3960,
        "kind": "markdown-lines",
        "path": "data/markdown/ai-powered-search.md",
        "start_line": 3922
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
      "content_sha256": "c094a71cc2d9de5b9024048550c593c07fd9309af5c71a332d812fa1e5a1f288",
      "source_tokens": 1180
    },
    {
      "unit_id": "ai-powered-search-p155",
      "source_id": "book:ai-powered-search",
      "source_revision": "sha256:f850fa614bee341c4dce66acdf2a6dba303658a854dadb3c465b8443ff5555c9",
      "medium": "book",
      "locator": {
        "end_line": 6942,
        "kind": "markdown-lines",
        "path": "data/markdown/ai-powered-search.md",
        "start_line": 6916
      },
      "ordinal": 155,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a8b9d33940437e3b8798f46c25d4c1a7d5337b937c72e966dc2de120f506fd19",
      "source_tokens": 982
    },
    {
      "unit_id": "ai-powered-search-p227",
      "source_id": "book:ai-powered-search",
      "source_revision": "sha256:f850fa614bee341c4dce66acdf2a6dba303658a854dadb3c465b8443ff5555c9",
      "medium": "book",
      "locator": {
        "end_line": 10573,
        "kind": "markdown-lines",
        "path": "data/markdown/ai-powered-search.md",
        "start_line": 10474
      },
      "ordinal": 227,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4c4c952f0e17a7c2abc8e8f8a4688012bc07a66cefebecd33c6c47167316ec25",
      "source_tokens": 1669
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
      "unit_id": "designing-llm-applications-p104",
      "source_id": "book:designing-llm-applications",
      "source_revision": "sha256:ded4eb27614f44357da7d74e5b0641a99903c16b7740e612255e7b11b80d1fb5",
      "medium": "book",
      "locator": {
        "end_line": 5766,
        "kind": "markdown-lines",
        "path": "data/markdown/designing-llm-applications.md",
        "start_line": 5686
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
      "content_sha256": "87640d6d072fa67db98b04303d722427a423ec0943a49bad54019dc51901b3de",
      "source_tokens": 930
    },
    {
      "unit_id": "designing-llm-applications-p183",
      "source_id": "book:designing-llm-applications",
      "source_revision": "sha256:ded4eb27614f44357da7d74e5b0641a99903c16b7740e612255e7b11b80d1fb5",
      "medium": "book",
      "locator": {
        "end_line": 9547,
        "kind": "markdown-lines",
        "path": "data/markdown/designing-llm-applications.md",
        "start_line": 9443
      },
      "ordinal": 183,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "58f2d5d5ecddf78f85e19fc2d13ecb4b5af24f3021025bb1e35ee0095482d677",
      "source_tokens": 1228
    },
    {
      "unit_id": "generative-ai-in-action-p37",
      "source_id": "book:generative-ai-in-action",
      "source_revision": "sha256:30872aa77930b9d700018e39592766059e71e991785b55a953f351710d4e2151",
      "medium": "book",
      "locator": {
        "end_line": 1143,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-ai-in-action.md",
        "start_line": 1103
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
      "content_sha256": "85c223a4946c906ef73b71e947ae0ea774107c87f121a565facecb6ea5dbc60e",
      "source_tokens": 1295
    },
    {
      "unit_id": "generative-ai-in-action-p111",
      "source_id": "book:generative-ai-in-action",
      "source_revision": "sha256:30872aa77930b9d700018e39592766059e71e991785b55a953f351710d4e2151",
      "medium": "book",
      "locator": {
        "end_line": 4255,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-ai-in-action.md",
        "start_line": 4222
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
      "content_sha256": "7ae983ca637703e1d70feea5384e5c922ab5f5423e7ec9e27c043e9a10d7ebd5",
      "source_tokens": 1112
    },
    {
      "unit_id": "generative-ai-in-action-p150",
      "source_id": "book:generative-ai-in-action",
      "source_revision": "sha256:30872aa77930b9d700018e39592766059e71e991785b55a953f351710d4e2151",
      "medium": "book",
      "locator": {
        "end_line": 6566,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-ai-in-action.md",
        "start_line": 6537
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
      "content_sha256": "175efd62ec324ecfd2c670e5da28f29a6cf3af55fa058fae5a9ffe84f925aeed",
      "source_tokens": 1105
    },
    {
      "unit_id": "generative-ai-in-action-p216",
      "source_id": "book:generative-ai-in-action",
      "source_revision": "sha256:30872aa77930b9d700018e39592766059e71e991785b55a953f351710d4e2151",
      "medium": "book",
      "locator": {
        "end_line": 8969,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-ai-in-action.md",
        "start_line": 8914
      },
      "ordinal": 216,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f7e5ab9784f84860cfcf292a747518a13f2635e73a81e58659c0399c45c8fdc2",
      "source_tokens": 1764
    },
    {
      "unit_id": "building-applications-ai-agents-p33",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "chunk_id": "building-applications-ai-agents-p33",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "building-applications-ai-agents-p33"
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
      "content_sha256": "bd4eec7ebba1e9df8d08b0e64cd715d3d20378956bde46298b8bf6d05fdd1b7d",
      "source_tokens": 1263
    },
    {
      "unit_id": "building-applications-ai-agents-p84",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "end_line": 6431,
        "kind": "markdown-lines",
        "path": "data/markdown/building-applications-ai-agents.md",
        "start_line": 6327
      },
      "ordinal": 84,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "44480096e19bd4abf80bc580a80f90008eb72445013705e67b3ecbfbeafee206",
      "source_tokens": 1094
    },
    {
      "unit_id": "building-applications-ai-agents-p85",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "end_line": 6467,
        "kind": "markdown-lines",
        "path": "data/markdown/building-applications-ai-agents.md",
        "start_line": 6429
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
      "content_sha256": "31a55ceeaa3eaaadf58431e6924f25c82c32e79201c4f96a9a6382f306a519f2",
      "source_tokens": 415
    },
    {
      "unit_id": "building-applications-ai-agents-p135",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "end_line": 10878,
        "kind": "markdown-lines",
        "path": "data/markdown/building-applications-ai-agents.md",
        "start_line": 10772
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
      "content_sha256": "d11164a1aa1e330c165dc4a221280db8b585f107479d737cdc54ece06b2cb193",
      "source_tokens": 1176
    },
    {
      "unit_id": "building-applications-ai-agents-p166",
      "source_id": "book:building-applications-ai-agents",
      "source_revision": "sha256:3a5d817f5a3eb2ed4ff2f4ccf7e1471b4966279ffd8a10a5e7b71482cbfe8816",
      "medium": "book",
      "locator": {
        "end_line": 13669,
        "kind": "markdown-lines",
        "path": "data/markdown/building-applications-ai-agents.md",
        "start_line": 13522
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
      "content_sha256": "52ec937ff28866b52eac44f76c685ec7d68fc583c182b14845d55c423b59fad7",
      "source_tokens": 1544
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
      "unit_id": "illustrated-guide-ai-agents-p36",
      "source_id": "book:illustrated-guide-ai-agents",
      "source_revision": "sha256:cc4966f8be1e9bee9b7cb1c6c70315eac5d368c0077960d581f5dd4da3047f54",
      "medium": "book",
      "locator": {
        "end_line": 1324,
        "kind": "markdown-lines",
        "path": "data/markdown/illustrated-guide-ai-agents.md",
        "start_line": 1271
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
      "content_sha256": "c6ae79d9e1b5045c2b40bc660716c4942f5ea479b9f12f665fefb4c2176fa817",
      "source_tokens": 1080
    },
    {
      "unit_id": "illustrated-guide-ai-agents-p84",
      "source_id": "book:illustrated-guide-ai-agents",
      "source_revision": "sha256:cc4966f8be1e9bee9b7cb1c6c70315eac5d368c0077960d581f5dd4da3047f54",
      "medium": "book",
      "locator": {
        "end_line": 3892,
        "kind": "markdown-lines",
        "path": "data/markdown/illustrated-guide-ai-agents.md",
        "start_line": 3829
      },
      "ordinal": 84,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1cf4a87abd0179c4d99b64de2ae03a6874499be406658cd5c7dca423addb62d7",
      "source_tokens": 1717
    },
    {
      "unit_id": "illustrated-guide-ai-agents-p134",
      "source_id": "book:illustrated-guide-ai-agents",
      "source_revision": "sha256:cc4966f8be1e9bee9b7cb1c6c70315eac5d368c0077960d581f5dd4da3047f54",
      "medium": "book",
      "locator": {
        "end_line": 6398,
        "kind": "markdown-lines",
        "path": "data/markdown/illustrated-guide-ai-agents.md",
        "start_line": 6340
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
      "content_sha256": "d08f2a23c133012e2bdc37558271461bb1e5a05ea035142a4a029aeb7fc5a06f",
      "source_tokens": 1893
    },
    {
      "unit_id": "llms-in-production-p56",
      "source_id": "book:llms-in-production",
      "source_revision": "sha256:514b7477f2a35ed1221af1eafb66ef5b6261773ecdc8413e0a9011f366d01741",
      "medium": "book",
      "locator": {
        "end_line": 2168,
        "kind": "markdown-lines",
        "path": "data/markdown/llms-in-production.md",
        "start_line": 2140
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
      "content_sha256": "a471ca194dca47cb9a2a9a0ba1810c0c5eb1dccab5ef08f0c40c637dfab297f5",
      "source_tokens": 1117
    },
    {
      "unit_id": "llms-in-production-p113",
      "source_id": "book:llms-in-production",
      "source_revision": "sha256:514b7477f2a35ed1221af1eafb66ef5b6261773ecdc8413e0a9011f366d01741",
      "medium": "book",
      "locator": {
        "end_line": 4605,
        "kind": "markdown-lines",
        "path": "data/markdown/llms-in-production.md",
        "start_line": 4576
      },
      "ordinal": 113,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e9a238af7c62cbcc967383294ac3be81b937b69fde26becc4b01efaa58a19719",
      "source_tokens": 1411
    },
    {
      "unit_id": "llms-in-production-p159",
      "source_id": "book:llms-in-production",
      "source_revision": "sha256:514b7477f2a35ed1221af1eafb66ef5b6261773ecdc8413e0a9011f366d01741",
      "medium": "book",
      "locator": {
        "end_line": 6487,
        "kind": "markdown-lines",
        "path": "data/markdown/llms-in-production.md",
        "start_line": 6455
      },
      "ordinal": 159,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7791c9088471c54be16137ecffb5366d7bd34e7d6155add06364f8d8126107b8",
      "source_tokens": 1111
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
      "unit_id": "building-reliable-ai-systems-p32",
      "source_id": "book:building-reliable-ai-systems",
      "source_revision": "sha256:87026be8155c208818fabb4bc49b21539cda58bd3e6e94ba0354b3e023ed557e",
      "medium": "book",
      "locator": {
        "end_line": 1452,
        "kind": "markdown-lines",
        "path": "data/markdown/building-reliable-ai-systems.md",
        "start_line": 1328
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
      "content_sha256": "a9bdc8de5524251282f4803910239241e69049c9e79db836de3aaeddaa71e65c",
      "source_tokens": 1588
    },
    {
      "unit_id": "building-reliable-ai-systems-p94",
      "source_id": "book:building-reliable-ai-systems",
      "source_revision": "sha256:87026be8155c208818fabb4bc49b21539cda58bd3e6e94ba0354b3e023ed557e",
      "medium": "book",
      "locator": {
        "end_line": 4463,
        "kind": "markdown-lines",
        "path": "data/markdown/building-reliable-ai-systems.md",
        "start_line": 4352
      },
      "ordinal": 94,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "70c772ebaec3a4d6e7ffb0517219bf23d13eefb2a4695389fc206f0fc05b69a5",
      "source_tokens": 1571
    },
    {
      "unit_id": "building-reliable-ai-systems-p164",
      "source_id": "book:building-reliable-ai-systems",
      "source_revision": "sha256:87026be8155c208818fabb4bc49b21539cda58bd3e6e94ba0354b3e023ed557e",
      "medium": "book",
      "locator": {
        "end_line": 7978,
        "kind": "markdown-lines",
        "path": "data/markdown/building-reliable-ai-systems.md",
        "start_line": 7861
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
      "content_sha256": "2f989ce16911ff3e41becafb25d4aa429b7cd3662ab8e7762bcdef24a5b0508b",
      "source_tokens": 1622
    },
    {
      "unit_id": "understanding-deep-learning-p0",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 81,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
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
      "content_sha256": "db251a2e2f70b50b412b698ac7c4a439811e70dafd78996b4ecd3d3bc6f1a55b",
      "source_tokens": 1718
    },
    {
      "unit_id": "understanding-deep-learning-p1",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 119,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 42
      },
      "ordinal": 1,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c0f774e5913bee76310a0f307edb0a442a0733be43960a72b1a40ec1c2ea6835",
      "source_tokens": 1850
    },
    {
      "unit_id": "understanding-deep-learning-p2",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "understanding-deep-learning-p2",
        "parent_id": "understanding-deep-learning-p2",
        "page_mapping": "not found"
      },
      "ordinal": 2,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1cfabb9fbf64272210f460dda2e83849fc87153cd78f2a983507fc8c332e19fd",
      "source_tokens": 2
    },
    {
      "unit_id": "understanding-deep-learning-p3",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 248,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 124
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
      "content_sha256": "38a8775b53a44f9d270c668a779e74b580fcf81673a58502a53f8058b2430a04",
      "source_tokens": 1752
    },
    {
      "unit_id": "understanding-deep-learning-p4",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p4",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p4"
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
      "content_sha256": "8f4bdfb8dc28a7926f667bf7c1989eefd363e30db40ef7419a1cfe72edd315d5",
      "source_tokens": 953
    },
    {
      "unit_id": "understanding-deep-learning-p5",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p5",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p5"
      },
      "ordinal": 5,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cbb757b76b99d7e25d499b27787c8ee84cfd75d4540315288eb6ea56a2672f0f",
      "source_tokens": 1980
    },
    {
      "unit_id": "understanding-deep-learning-p6",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p6",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p6"
      },
      "ordinal": 6,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "97f90fb5ecd7512b2ffb0544686c18c820cff002d98d0583dc8e28f1654c5e90",
      "source_tokens": 487
    },
    {
      "unit_id": "understanding-deep-learning-p7",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 570,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 481
      },
      "ordinal": 7,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a40a6abd944b58417e1709b1205d3db91a805a7728b0f9a1a7d3f35b26c3befc",
      "source_tokens": 1243
    },
    {
      "unit_id": "understanding-deep-learning-p8",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 624,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 569
      },
      "ordinal": 8,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6f31c02fd090b0de02b7935eb238b86d5b2c922162d92ef86d5c99e07e3ef45e",
      "source_tokens": 818
    },
    {
      "unit_id": "understanding-deep-learning-p9",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p9",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p9"
      },
      "ordinal": 9,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "34ad6dcdc1a4d9de6683942829153d2162dc7e85685b8e80b0aa69578b1cb6df",
      "source_tokens": 1571
    },
    {
      "unit_id": "understanding-deep-learning-p10",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 769,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 735
      },
      "ordinal": 10,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b07aa48c4742174a1ec18ce4fc5535135f5863c0a5919e393a960cb4c778af79",
      "source_tokens": 469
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
      "unit_id": "understanding-deep-learning-p13",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1195,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1054
      },
      "ordinal": 13,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "893d51d093f79fac8b06efbad40160946d9ef49500dd3377aecd9d1f769cbc2b",
      "source_tokens": 1903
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
      "unit_id": "understanding-deep-learning-p16",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p16",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p16"
      },
      "ordinal": 16,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b1bf6f06527df6047545a07d50c7ebd69b265f7b65d16a276ae196c312556393",
      "source_tokens": 1119
    },
    {
      "unit_id": "understanding-deep-learning-p17",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p17",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p17"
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
      "content_sha256": "60e6960a36abc9056fc0db3e75467bd279ad12d2bbf0ad1b2e27e48813de090b",
      "source_tokens": 728
    },
    {
      "unit_id": "understanding-deep-learning-p18",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1550,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1475
      },
      "ordinal": 18,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "60b9c3796694d55930b0c94cd5a3ae0e5037dfae03df8258835339dd6aacf56d",
      "source_tokens": 1095
    },
    {
      "unit_id": "understanding-deep-learning-p19",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1659,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1547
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
      "content_sha256": "99ecfd33eb11b989c6d7be82ee7c74c85b4bfc56ff38d2904d0a3eed643d0427",
      "source_tokens": 1770
    },
    {
      "unit_id": "understanding-deep-learning-p20",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1727,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1657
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
      "content_sha256": "5bbda8c24284bce7851d925d03cc5c195a39012940597471dfc1057b8b7674ef",
      "source_tokens": 1008
    },
    {
      "unit_id": "understanding-deep-learning-p21",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 1927,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 1730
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
      "content_sha256": "33172a726f8f573d0c9654e1f3a73e567bc5ccdf2d95e687ce76e9032dc97292",
      "source_tokens": 1859
    },
    {
      "unit_id": "understanding-deep-learning-p22",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p22",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p22"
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
      "content_sha256": "c87bc1c62407ba68151c75ee6133cfbb2f1230af2dc29bcbde201aebddf08206",
      "source_tokens": 1603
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
      "unit_id": "understanding-deep-learning-p25",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 2454,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2329
      },
      "ordinal": 25,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a75284d4ff1617038d1523c44330be168a8b261155ab898c0eaebe327267d010",
      "source_tokens": 1740
    },
    {
      "unit_id": "understanding-deep-learning-p26",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 2524,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 2453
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
      "content_sha256": "47b1630eda7fef93c07ee22e8df0da72751bd92374be97dc63aa37305ebe5440",
      "source_tokens": 1183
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
      "unit_id": "understanding-deep-learning-p29",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p29",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p29"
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
      "content_sha256": "c18b51197661988304a890544ad00535ba003e268757e9ce84cfea4dd276d21f",
      "source_tokens": 1517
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
      "unit_id": "understanding-deep-learning-p31",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p31",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p31"
      },
      "ordinal": 31,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ee59b867b32ef03b9407b6f744117596aaf1941a593e397061c71cfde6ed7434",
      "source_tokens": 1008
    },
    {
      "unit_id": "understanding-deep-learning-p32",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p32",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p32"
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
      "content_sha256": "d978fd1687db8150d5bafb0822669bcee97c35c69abce573e5486bdd79e7ba89",
      "source_tokens": 1396
    },
    {
      "unit_id": "understanding-deep-learning-p33",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p33",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p33"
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
      "content_sha256": "4f1d77fd850e80c677d1c0a6fcc1823fca70ef573a0911554ee4601d64f31a26",
      "source_tokens": 595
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
      "unit_id": "understanding-deep-learning-p35",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 3860,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 3691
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
      "content_sha256": "cdeb5ba43dd84736cbe66e9813810bbff09ec7fbd94351f57203e5ac61969a2f",
      "source_tokens": 2020
    },
    {
      "unit_id": "understanding-deep-learning-p36",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "understanding-deep-learning-p36",
        "parent_id": "understanding-deep-learning-p36",
        "page_mapping": "not found"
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
      "content_sha256": "38446bc06ab60f767fb45dc9df4c9aefb521c93d5d7004ef613af7fd8904eec1",
      "source_tokens": 4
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
      "unit_id": "understanding-deep-learning-p41",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 4457,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 4301
      },
      "ordinal": 41,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f14adc6599097ab433ca2554e0fd94b55d8c31da092cc508429ad89ac775a20b",
      "source_tokens": 1453
    },
    {
      "unit_id": "understanding-deep-learning-p42",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p42",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p42"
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
      "content_sha256": "e70f38bfbcd194cb4bb688f064bfbcb7a324e24fdb5b8312606bbc45f8288347",
      "source_tokens": 66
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
      "unit_id": "understanding-deep-learning-p45",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p45",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p45"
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
      "content_sha256": "bfd3082b3a01337978a190928d9f05225bee5f3ca371b7767e6ec99e3ddf4e21",
      "source_tokens": 720
    },
    {
      "unit_id": "understanding-deep-learning-p46",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 4899,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 4744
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
      "content_sha256": "23881dfbd308228167e3f5afcbd112926178a6f1dee223ce33b111cdbb704133",
      "source_tokens": 1925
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
      "unit_id": "understanding-deep-learning-p48",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 5197,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 5072
      },
      "ordinal": 48,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "560b848caddc9bd9335230be4be254c3234fdd6a27b0e31db25584623c074566",
      "source_tokens": 886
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
      "unit_id": "understanding-deep-learning-p52",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p52",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p52"
      },
      "ordinal": 52,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6f0da418cb94e8736f6c71284a8ed53919c14db881f55373f0b4d1346dad3e6c",
      "source_tokens": 1260
    },
    {
      "unit_id": "understanding-deep-learning-p53",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p53",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p53"
      },
      "ordinal": 53,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b2287524a44dc6864527e470905347336adb9dc154436df4207c61f11f1813b9",
      "source_tokens": 85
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
      "unit_id": "understanding-deep-learning-p57",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6274,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 6221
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
      "content_sha256": "88d5dfc4cdd3ddd821b36feb08ac6c22f733a9205b40d5079d0fed61b5cb7df3",
      "source_tokens": 802
    },
    {
      "unit_id": "understanding-deep-learning-p58",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6385,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 6272
      },
      "ordinal": 58,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c8a0239cfab0ce53239d34a820032ca901beed472bf4a9e387a82891a67c7b31",
      "source_tokens": 1449
    },
    {
      "unit_id": "understanding-deep-learning-p59",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p59",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p59"
      },
      "ordinal": 59,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "31e83b41a3b4f73568947cc82a577fb799ef5b799bbba37c31868ee1d762b8c8",
      "source_tokens": 880
    },
    {
      "unit_id": "understanding-deep-learning-p60",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6644,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 6477
      },
      "ordinal": 60,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "46bde336decc5b476f4e7d575ccc0a7fcdcd2afe5000214558b76e4e07d48050",
      "source_tokens": 1745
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
      "unit_id": "understanding-deep-learning-p62",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p62",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p62"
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
      "content_sha256": "eef17bd6197f5504892728c8a4f18f12f0b67f1500a5d3fb2d0415c225e09f6a",
      "source_tokens": 454
    },
    {
      "unit_id": "understanding-deep-learning-p63",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 6845,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 6804
      },
      "ordinal": 63,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "32cbad51c5cf1063e36a99e567a40f222373f95746210a23ca69bd0eb4ef631d",
      "source_tokens": 539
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
      "unit_id": "understanding-deep-learning-p66",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p66",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p66"
      },
      "ordinal": 66,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1354959caac8b8c4539d8d5f1c37cd80ae57b434a37a390f52893ba34b55a052",
      "source_tokens": 490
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
      "unit_id": "understanding-deep-learning-p69",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p69",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p69"
      },
      "ordinal": 69,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b90031a22422e168a2611053c8e2b2ec0108a2d4aa0c91f334639f3dec9d74be",
      "source_tokens": 1802
    },
    {
      "unit_id": "understanding-deep-learning-p70",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p70",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p70"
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
      "content_sha256": "6ed3e347d383a2dc23b2204f9c14506d0bc6fb330f69a22c4a5bdd9ce9e6b00a",
      "source_tokens": 1957
    },
    {
      "unit_id": "understanding-deep-learning-p71",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p71",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p71"
      },
      "ordinal": 71,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0af82430e448b2087da8a6cbc602355096ace3261a64adc34026988d4fbdbe29",
      "source_tokens": 1425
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
      "unit_id": "understanding-deep-learning-p73",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p73",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p73"
      },
      "ordinal": 73,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f058e971cd10a840aa5d2f35accc12a9449585aed760774bcc6ecde788f41185",
      "source_tokens": 1035
    },
    {
      "unit_id": "understanding-deep-learning-p74",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8055,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 7989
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
      "content_sha256": "32685123efdfd6de927aec96ed4e5e320105874874a1b1a6e1b2761cc340ffaa",
      "source_tokens": 1242
    },
    {
      "unit_id": "understanding-deep-learning-p75",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p75",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p75"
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
      "content_sha256": "4d89d0adee84894a5cb1ebe27012125338ad392a74b9d8c716044b50f3b8e4c7",
      "source_tokens": 1326
    },
    {
      "unit_id": "understanding-deep-learning-p76",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8178,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 8113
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
      "content_sha256": "34d07cf515869c4852525b4e32e696a2e0086435251e007461d20f081fec18aa",
      "source_tokens": 1028
    },
    {
      "unit_id": "understanding-deep-learning-p77",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8258,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 8181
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
      "content_sha256": "fa1b80e799cf4d26ebbe51a1724fd8c223f16922987cf43ea2c5586cc194c415",
      "source_tokens": 989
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
      "unit_id": "understanding-deep-learning-p79",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8509,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 8390
      },
      "ordinal": 79,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d88e9b4c65dfea7f39361efd0c29bf5824b20a88117cda05cd541c3c5f6c9e81",
      "source_tokens": 1838
    },
    {
      "unit_id": "understanding-deep-learning-p80",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 8577,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 8507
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
      "content_sha256": "88518447f4718936c9fd85aa95f53725d854c9179f607088dc4169fd95ba3615",
      "source_tokens": 827
    },
    {
      "unit_id": "understanding-deep-learning-p81",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p81",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p81"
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
      "content_sha256": "3c05b60ce6856dc08c3b72c0ebfe2d41a21990ff1d260a7042d187540aac0287",
      "source_tokens": 1343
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
      "unit_id": "understanding-deep-learning-p84",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p84",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p84"
      },
      "ordinal": 84,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cd3ca3cdc3d0a761fd9852db58efb52e7550672d3b3e2c38ab04b4f9c33b0548",
      "source_tokens": 1017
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
      "unit_id": "understanding-deep-learning-p86",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p86",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p86"
      },
      "ordinal": 86,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1b997ffa0cc8aa1bb642c593ee8fe186698279d40904f8d7e5d231874b7644f4",
      "source_tokens": 2041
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
      "unit_id": "understanding-deep-learning-p89",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p89",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p89"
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
      "content_sha256": "f00964fa853879489b82adb931f205bfe91f70337078d325aaf5b97e9b8505e4",
      "source_tokens": 1786
    },
    {
      "unit_id": "understanding-deep-learning-p90",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 9649,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 9484
      },
      "ordinal": 90,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f3aeeb51d0baa0c5d51bc0cd278b11f2ac3dfec634eaacd3ae45a562b5df037e",
      "source_tokens": 1946
    },
    {
      "unit_id": "understanding-deep-learning-p91",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p91",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p91"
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
      "content_sha256": "3bbe6039036ea747ba47899c8da6e5ba0d7a9c79da926c4705074ae8e2b39a0a",
      "source_tokens": 1617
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
      "unit_id": "understanding-deep-learning-p93",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p93",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p93"
      },
      "ordinal": 93,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7902de556f091b02af5558581d9c67f52165b6ffe161b899b9b83225cde7a7ae",
      "source_tokens": 54
    },
    {
      "unit_id": "understanding-deep-learning-p94",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p94",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p94"
      },
      "ordinal": 94,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "abcd79d06f08c9ff5d13577c6d3549197f1f013c234dbd2e7b0b43026a28cbc5",
      "source_tokens": 1234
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
      "unit_id": "understanding-deep-learning-p96",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p96",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p96"
      },
      "ordinal": 96,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "89c0b963f05998786550aa3dd0206641b98b1441a7348df575338e83c413263a",
      "source_tokens": 1822
    },
    {
      "unit_id": "understanding-deep-learning-p97",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p97",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p97"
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
      "content_sha256": "271d6b0b9c65ecf30d46eef5739178feef00ac66cdfbd65475a6c08de00b7193",
      "source_tokens": 1821
    },
    {
      "unit_id": "understanding-deep-learning-p98",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 10205,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 10172
      },
      "ordinal": 98,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8bdbfd440da95714d0cdc6ede8d29db1c8afcd928ead6ff8272f7b37b902b477",
      "source_tokens": 460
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
      "unit_id": "understanding-deep-learning-p100",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p100",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p100"
      },
      "ordinal": 100,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bf1d025d75b43a3b09d408f217bbb420c651e289da47dd4d0d77a40abfded053",
      "source_tokens": 720
    },
    {
      "unit_id": "understanding-deep-learning-p101",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p101",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p101"
      },
      "ordinal": 101,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7cdb366703aaa41b994acd5eb1edd360d54f6d02f231040c4ac4b4bddf2f42fb",
      "source_tokens": 1304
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
      "unit_id": "understanding-deep-learning-p105",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p105",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p105"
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
      "content_sha256": "adba74d492b03bc41b6c6c996d201f6f3b596d4b00a241024ba832c901cfea79",
      "source_tokens": 725
    },
    {
      "unit_id": "understanding-deep-learning-p106",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 10992,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 10960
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
      "content_sha256": "035b42692d71a4d7c4fc87afb7d2a2e9df7ffbca0625ff05f56bfbeb174e9252",
      "source_tokens": 373
    },
    {
      "unit_id": "understanding-deep-learning-p107",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p107",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p107"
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
      "content_sha256": "a8c39717010f23a029f407644d67527108e98d5ff1e51c6dd486102cfe853abd",
      "source_tokens": 429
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
      "unit_id": "understanding-deep-learning-p112",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 11444,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11374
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
      "content_sha256": "820307fcad424f158264d4a2e2fcee2a364f9042baba5991bb6a5427f653fce1",
      "source_tokens": 993
    },
    {
      "unit_id": "understanding-deep-learning-p113",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p113",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p113"
      },
      "ordinal": 113,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "db98f2f7f2fa1a6edb9d125618667b3bd3bc4d6873bcc1db2e3e8d467e9e9fca",
      "source_tokens": 1158
    },
    {
      "unit_id": "understanding-deep-learning-p114",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 11569,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11506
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
      "content_sha256": "5826740af2020b458352f812ef3a64b819b6e726113d966db8802860d8319751",
      "source_tokens": 1463
    },
    {
      "unit_id": "understanding-deep-learning-p115",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p115",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p115"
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
      "content_sha256": "6c7d28c9ab83dad3b998edc66b3520c537bf7a6f69303de164521c423ca88456",
      "source_tokens": 873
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
      "unit_id": "understanding-deep-learning-p119",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 12080,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 11914
      },
      "ordinal": 119,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b55a54259ba8f9c79ce7526c2effbaedd5aa3c2fa5dd3c90824c299b0a331396",
      "source_tokens": 1918
    },
    {
      "unit_id": "understanding-deep-learning-p120",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p120",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p120"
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
      "content_sha256": "4bd55cfe932b9e8f91a9b803489624d0cfcda9afc2803ffe3ba5461c86b92b68",
      "source_tokens": 713
    },
    {
      "unit_id": "understanding-deep-learning-p121",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 12187,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 12156
      },
      "ordinal": 121,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bd6a8e4301e131fa7ebeaa7bc91de62bf856f8e3984b8cae159dc4f4c2300fb3",
      "source_tokens": 422
    },
    {
      "unit_id": "understanding-deep-learning-p122",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p122",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p122"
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
      "content_sha256": "2f47655a2c499c6cb33b63f2eb701ed2ef9a8fc706eec3957d08c0de66750240",
      "source_tokens": 1559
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
      "unit_id": "understanding-deep-learning-p124",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 12571,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 12498
      },
      "ordinal": 124,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "db50632077de04fc85587d180a2d6a5e4c75c00cd7e99f665753f302e07b8d45",
      "source_tokens": 798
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
      "unit_id": "understanding-deep-learning-p127",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p127",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p127"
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
      "content_sha256": "0eaac47a737b783acb67bcf13ab4f0e0f7605d7d1b49cae951d931f6a6a34420",
      "source_tokens": 1154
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
      "unit_id": "understanding-deep-learning-p131",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13394,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13312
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
      "content_sha256": "f6a49bfbc0c750c573f32cb0872dcba76a5bdfd1940c1aef98c2e44ae699f426",
      "source_tokens": 1233
    },
    {
      "unit_id": "understanding-deep-learning-p132",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "understanding-deep-learning-p132",
        "parent_id": "understanding-deep-learning-p132",
        "page_mapping": "not found"
      },
      "ordinal": 132,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2a02067d197ba92422e5560a8b80f15db8f3fe55ff7bb8c5dc07045136636f30",
      "source_tokens": 6
    },
    {
      "unit_id": "understanding-deep-learning-p133",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 13480,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 13397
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
      "content_sha256": "0a4e573f4fc94b43014f91af40a238413139d530e6ac00c9b630cc496b47aebf",
      "source_tokens": 1164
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
      "unit_id": "understanding-deep-learning-p138",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p138",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p138"
      },
      "ordinal": 138,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5833edd6d11931180ce34241229a4324e8acb8513ca36994bdf93a06abe75216",
      "source_tokens": 917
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
      "unit_id": "understanding-deep-learning-p140",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p140",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p140"
      },
      "ordinal": 140,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3a100ee73eef8ebfff61d4d413f3346095454d7e32b8c91776f4628f7211986d",
      "source_tokens": 202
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
      "unit_id": "understanding-deep-learning-p143",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p143",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p143"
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
      "content_sha256": "bc31afbc4892edae041f6b05b361c7586faa7312b45a23c06ad8ac78a2e848f1",
      "source_tokens": 1196
    },
    {
      "unit_id": "understanding-deep-learning-p144",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 14768,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 14625
      },
      "ordinal": 144,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "03727da6144fb1c357a412e264ded4e3fa0457912deccbb60cb2b47bdf3f8839",
      "source_tokens": 2187
    },
    {
      "unit_id": "understanding-deep-learning-p145",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 14865,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 14771
      },
      "ordinal": 145,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "534801477d2ff35770ac57e1da68893afcb6ccb1c3f55a8c087db15fc5d52283",
      "source_tokens": 1261
    },
    {
      "unit_id": "understanding-deep-learning-p146",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p146",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p146"
      },
      "ordinal": 146,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "825b9d79768a5ba59a972ab5207175776894bbb305b9ed44fd97d922cee0b957",
      "source_tokens": 1329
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
      "unit_id": "understanding-deep-learning-p148",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p148",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p148"
      },
      "ordinal": 148,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "839143a96dc30fac2a0a4afcbb84cf2e0c646401f7562a98d560e377d5ada67f",
      "source_tokens": 1692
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
      "unit_id": "understanding-deep-learning-p151",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 15691,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 15603
      },
      "ordinal": 151,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3e31ebb8a70c37de77285bdad188dd40adb31d294af44a249ecc7271d03dcb1b",
      "source_tokens": 1246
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
      "unit_id": "understanding-deep-learning-p153",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p153",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p153"
      },
      "ordinal": 153,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "169bc34a5d4ff03d5a29d507fda788650ed21abb2daa9baf2de48e47a5908181",
      "source_tokens": 1379
    },
    {
      "unit_id": "understanding-deep-learning-p154",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 15913,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 15851
      },
      "ordinal": 154,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f7f5aa3facd4f0ae0077a4ef076e1254ae56fbffa748fa865f147e0ea0fb7d9c",
      "source_tokens": 1304
    },
    {
      "unit_id": "understanding-deep-learning-p155",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p155",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p155"
      },
      "ordinal": 155,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "df44295045a4a9ba21d736c816f504dad3cb3ee8e1a776672876b8d3ce659da3",
      "source_tokens": 1910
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
      "unit_id": "understanding-deep-learning-p157",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p157",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p157"
      },
      "ordinal": 157,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e9a49ae4c14b6d654dfc6c535ffb6a052c4c2dd87e48cce49c8fd6c66a98a143",
      "source_tokens": 1564
    },
    {
      "unit_id": "understanding-deep-learning-p158",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 16599,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 16433
      },
      "ordinal": 158,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7c4bb71999c413e4647c0e1ee469c8bea8c32364ba21bf11a9ac553b13012e35",
      "source_tokens": 1369
    },
    {
      "unit_id": "understanding-deep-learning-p159",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 16768,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 16555
      },
      "ordinal": 159,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "29395729f18850e962f988ca36d973ca97c213eec057f3d651b68fbf873e6edf",
      "source_tokens": 1990
    },
    {
      "unit_id": "understanding-deep-learning-p160",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p160",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p160"
      },
      "ordinal": 160,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c5fca6ac75d96c8e1d9fc3193a265de12efa6c583dba1619766594d17140ea51",
      "source_tokens": 424
    },
    {
      "unit_id": "understanding-deep-learning-p161",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 16970,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 16804
      },
      "ordinal": 161,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "61fee28daefe19f3ec70beb68eeaddfd15d4cd30a1249055ecb3e24be1c8fd92",
      "source_tokens": 1788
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
      "unit_id": "understanding-deep-learning-p163",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p163",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p163"
      },
      "ordinal": 163,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "90baa9de82be68b4cc26c3c6612898f201752b41612bff27295d8963423e0a6d",
      "source_tokens": 1250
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
      "unit_id": "understanding-deep-learning-p168",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p168",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p168"
      },
      "ordinal": 168,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "22fa2cc45e958fa1e0129e0b3a8732d67f60cfdbfec5c554f9018a1b658cd240",
      "source_tokens": 1930
    },
    {
      "unit_id": "understanding-deep-learning-p169",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 17747,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 17643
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
      "content_sha256": "f3091420bfa75f350c953979f434f8a051f8f3492b653b9a592255c2192a8b20",
      "source_tokens": 902
    },
    {
      "unit_id": "understanding-deep-learning-p170",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p170",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p170"
      },
      "ordinal": 170,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "40190aff45bc64ffa7960444c08161b7b7e3c48c13f519f312920038beb63e7a",
      "source_tokens": 1740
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
      "unit_id": "understanding-deep-learning-p172",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p172",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p172"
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
      "content_sha256": "3b3025cbabc441f7dc8cf5f0370e3249981e2dcf3105d481c28e15a3f0d136c7",
      "source_tokens": 1743
    },
    {
      "unit_id": "understanding-deep-learning-p173",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p173",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p173"
      },
      "ordinal": 173,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cdb8272ccd167b4abd4727af61fdfaf4afdf3425788a2dec80ff66f40437e9d1",
      "source_tokens": 1631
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
      "unit_id": "understanding-deep-learning-p176",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p176",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p176"
      },
      "ordinal": 176,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0ac0cd29c4ef0feefa56d11d74555242bb55c687c1204530812c799215553650",
      "source_tokens": 1232
    },
    {
      "unit_id": "understanding-deep-learning-p177",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p177",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p177"
      },
      "ordinal": 177,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ce48b96875739bc582188524671ae334fde5aad5ff5ac85272b2f3fb1c46857a",
      "source_tokens": 1808
    },
    {
      "unit_id": "understanding-deep-learning-p178",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p178",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p178"
      },
      "ordinal": 178,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3c3ed0bd7fd58908fa848353d7af4b017edea810660f08d1fb3a05daf8e6d95c",
      "source_tokens": 628
    },
    {
      "unit_id": "understanding-deep-learning-p179",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p179",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p179"
      },
      "ordinal": 179,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f1efab4634a5cee8b5da8a7b1c138dc4c6738181e2067f82505af31e1d121d55",
      "source_tokens": 4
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
      "unit_id": "understanding-deep-learning-p181",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p181",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p181"
      },
      "ordinal": 181,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7366f8e356bcb94217133f27b690e2b226543f1ccea60eacaf1c07d94b1fe005",
      "source_tokens": 446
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
      "unit_id": "understanding-deep-learning-p183",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 19341,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 19255
      },
      "ordinal": 183,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "db1f73ba16770ec94565f3c21de041496d35b1e6f0e79d9b80927ec848fd4b33",
      "source_tokens": 1020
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
      "unit_id": "understanding-deep-learning-p186",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 19723,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 19568
      },
      "ordinal": 186,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "36a504153610042163fe41cadea37a8ad67580598f080b2497e57852b434f969",
      "source_tokens": 1924
    },
    {
      "unit_id": "understanding-deep-learning-p187",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p187",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p187"
      },
      "ordinal": 187,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fd31a647205e127a874ca99c3cc7bf2d8013705d2d0cdda12acec3400455489e",
      "source_tokens": 1565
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
      "unit_id": "understanding-deep-learning-p191",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 20395,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 20284
      },
      "ordinal": 191,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4af4a7b37b8adf8fba106b8a52646fd53fba727561ec0edc0355c8aac2aca508",
      "source_tokens": 1844
    },
    {
      "unit_id": "understanding-deep-learning-p192",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 20458,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 20394
      },
      "ordinal": 192,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a059f1b4e8300ce2a0a13440e9cfa6806b077dcb439ae367a9da9087fc197917",
      "source_tokens": 1188
    },
    {
      "unit_id": "understanding-deep-learning-p193",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p193",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p193"
      },
      "ordinal": 193,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b9aeea5ff15942a30dac81a08366d32bd9b90550926c55e8b530946ad50a39ab",
      "source_tokens": 2050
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
      "unit_id": "understanding-deep-learning-p195",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 20720,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 20687
      },
      "ordinal": 195,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "06615dfd2187beebc1d2b168a720ae036b4e44cf12262c960e3adc414f02356e",
      "source_tokens": 522
    },
    {
      "unit_id": "understanding-deep-learning-p196",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p196",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p196"
      },
      "ordinal": 196,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7e620f96c29e3331c1551d84e780d0fbe45d7930debc7a56769315f80dda4a1d",
      "source_tokens": 1534
    },
    {
      "unit_id": "understanding-deep-learning-p197",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p197",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p197"
      },
      "ordinal": 197,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "facdccdf4ef37b64dd4c6cd8588792730bd976c39f0000bbbfcfca52e390efd0",
      "source_tokens": 1585
    },
    {
      "unit_id": "understanding-deep-learning-p198",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p198",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p198"
      },
      "ordinal": 198,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9234be24ac48e352517f2787993435e45c9ceb56f3a6fd746cdaf366c0d13c2f",
      "source_tokens": 1903
    },
    {
      "unit_id": "understanding-deep-learning-p199",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 21103,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 21059
      },
      "ordinal": 199,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0a9a9017d17089b7aa3337d519da315aa3700abfda73aac548a345cc6b1946db",
      "source_tokens": 510
    },
    {
      "unit_id": "understanding-deep-learning-p200",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p200",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p200"
      },
      "ordinal": 200,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b1b791e1d9cfa9cd1f551405db1438ca0c7bf76774d1bac0b012f74b2b499f7b",
      "source_tokens": 1386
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
      "unit_id": "understanding-deep-learning-p203",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 21462,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 21410
      },
      "ordinal": 203,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b5a494e30f1b1cf2c739e01f99cfa32e2401bb23ae40ee9b1814a726f9c17598",
      "source_tokens": 780
    },
    {
      "unit_id": "understanding-deep-learning-p204",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p204",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p204"
      },
      "ordinal": 204,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "efac45ae61cd11bd0bdb82eb3a6c56a34bf19fdca8553ea52446e019d2b0fe79",
      "source_tokens": 1100
    },
    {
      "unit_id": "understanding-deep-learning-p205",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "understanding-deep-learning-p205",
        "parent_id": "understanding-deep-learning-p205",
        "page_mapping": "not found"
      },
      "ordinal": 205,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1c30bca5bea3b9e9e17e6bfee5d65f676031a9ed60b7c3ab54943166e5e03b88",
      "source_tokens": 5
    },
    {
      "unit_id": "understanding-deep-learning-p206",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 21674,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 21545
      },
      "ordinal": 206,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3b9459475a9aa75920af3179c5fb124eb008b71f6eb862e013cf581b4220b3fe",
      "source_tokens": 2030
    },
    {
      "unit_id": "understanding-deep-learning-p207",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 21784,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 21671
      },
      "ordinal": 207,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f4ffeb346aff56ef51f5ef027c60ae7c62ead9bc4e71aeecf00f44b932bb4670",
      "source_tokens": 1586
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
      "unit_id": "understanding-deep-learning-p209",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p209",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p209"
      },
      "ordinal": 209,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "98c79a818d5a5e96adb1ff6935d82d09eac8581a631564200e59b7319839a215",
      "source_tokens": 1323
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
      "unit_id": "understanding-deep-learning-p212",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22119,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22068
      },
      "ordinal": 212,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "038e8579de31ebee0395b74e98a589e8b5944a3acfa7cf76ea154a417bc03e63",
      "source_tokens": 780
    },
    {
      "unit_id": "understanding-deep-learning-p213",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p213",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p213"
      },
      "ordinal": 213,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7748bc615148c2f079f2a24cd419a4252cb875e07117f5c7dac65b30088d6c98",
      "source_tokens": 803
    },
    {
      "unit_id": "understanding-deep-learning-p214",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22220,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22167
      },
      "ordinal": 214,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cfa1b94ce3900cfeaef6c29a05a02e205304f1b07eeb9289ecbcc49f4dfb7aa7",
      "source_tokens": 806
    },
    {
      "unit_id": "understanding-deep-learning-p215",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p215",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p215"
      },
      "ordinal": 215,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7c35a95e6b795d2698329486e19cad22f01a55b12221c64ffb4713940194edb7",
      "source_tokens": 1548
    },
    {
      "unit_id": "understanding-deep-learning-p216",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22429,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22325
      },
      "ordinal": 216,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1fba01656b522a9271e22e2817a4539e84e5b836dda010e5a46fe7b653b470d8",
      "source_tokens": 1627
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
      "unit_id": "understanding-deep-learning-p218",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p218",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p218"
      },
      "ordinal": 218,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "36b3bcd68b3a21734a99f3e3347bd51bd8929c3b9fe6963cdec6d7a3c7902f46",
      "source_tokens": 1820
    },
    {
      "unit_id": "understanding-deep-learning-p219",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22849,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22718
      },
      "ordinal": 219,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "217bd20b8b519f1b38c6dabc5f7c094a20b45321dbfe28cffa738798697d13fb",
      "source_tokens": 1127
    },
    {
      "unit_id": "understanding-deep-learning-p220",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 22922,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 22835
      },
      "ordinal": 220,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a8e1a9d17decade75f8a4439451b39ef3786aacd85ca88ec38266cf2dc676ce1",
      "source_tokens": 741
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
      "unit_id": "understanding-deep-learning-p223",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 23496,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 23365
      },
      "ordinal": 223,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "11be90cd2e7c704bd5d7e2a7b0fdd76a4920e21b02c254c7fd8f6e617ad344e2",
      "source_tokens": 636
    },
    {
      "unit_id": "understanding-deep-learning-p224",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p224",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p224"
      },
      "ordinal": 224,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "60af29b8446d7b27e046db9d718413db45e8e47ef8da80cc9d1243cde387b496",
      "source_tokens": 1636
    },
    {
      "unit_id": "understanding-deep-learning-p225",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p225",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p225"
      },
      "ordinal": 225,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "47916388b371b411d77b3627a3352b54ca741443e4d006d6412410483b36f56b",
      "source_tokens": 1639
    },
    {
      "unit_id": "understanding-deep-learning-p226",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 24055,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 23918
      },
      "ordinal": 226,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "24acfe992b436800d95fb11e3ec3c5ec07743ad8a091b47c3ace4a951f20ab6b",
      "source_tokens": 1285
    },
    {
      "unit_id": "understanding-deep-learning-p227",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 24180,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 24051
      },
      "ordinal": 227,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b8550d0e004c999898ff13006af624ed712e59bbb667cb21e68771db58f5a470",
      "source_tokens": 1719
    },
    {
      "unit_id": "understanding-deep-learning-p228",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p228",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p228"
      },
      "ordinal": 228,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a918004a62d94eacb61efb2d401db58b785866d1679c5fd78494dad4f591fabe",
      "source_tokens": 1725
    },
    {
      "unit_id": "understanding-deep-learning-p229",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p229",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p229"
      },
      "ordinal": 229,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "35898360ed92cb90104d33e623af0de9014927193e99f828f7a06d16701a09db",
      "source_tokens": 1767
    },
    {
      "unit_id": "understanding-deep-learning-p230",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p230",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p230"
      },
      "ordinal": 230,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1370d737da9ff5a7310c66332737115af44455b37a687d4c93499711760271fa",
      "source_tokens": 1691
    },
    {
      "unit_id": "understanding-deep-learning-p231",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p231",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p231"
      },
      "ordinal": 231,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cb618924fd031ea705b9f227f83b326cde1e2ef8fd33951a10187ac5604daacf",
      "source_tokens": 1809
    },
    {
      "unit_id": "understanding-deep-learning-p232",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p232",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p232"
      },
      "ordinal": 232,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6f0139e25b53e85e1627812eab451b0aa341f4f2f748f0e8c4416896d662a1bc",
      "source_tokens": 1824
    },
    {
      "unit_id": "understanding-deep-learning-p233",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p233",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p233"
      },
      "ordinal": 233,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2b2b143ed27f21126ae7159512c5374951af470df3b7f5a365f08d1207173710",
      "source_tokens": 1822
    },
    {
      "unit_id": "understanding-deep-learning-p234",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p234",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p234"
      },
      "ordinal": 234,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "391f2621a0d17504fcf52b3b51d9f7688b5c5572ca02528f5efba6167276eb9b",
      "source_tokens": 1675
    },
    {
      "unit_id": "understanding-deep-learning-p235",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p235",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p235"
      },
      "ordinal": 235,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2bb865c91ccf6f321f736e55d5acec88a1edb9fbd0d1393a0295c51e7776a6d3",
      "source_tokens": 1692
    },
    {
      "unit_id": "understanding-deep-learning-p236",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p236",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p236"
      },
      "ordinal": 236,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "61347792737d11862cf9eed3221363576b3d9eb46a3c66e755e4431523a4a287",
      "source_tokens": 1725
    },
    {
      "unit_id": "understanding-deep-learning-p237",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 25537,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 25416
      },
      "ordinal": 237,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "65bc1fcfa5d41eed7f4faaf2219c4638f4d73b0a8a07c4d5acc5b1de2ad42e4d",
      "source_tokens": 1732
    },
    {
      "unit_id": "understanding-deep-learning-p238",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p238",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p238"
      },
      "ordinal": 238,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bba1984481225e44f2637544ae5ec5be356c13cb35daefea921ccb228ae4e867",
      "source_tokens": 1818
    },
    {
      "unit_id": "understanding-deep-learning-p239",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p239",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p239"
      },
      "ordinal": 239,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fdf0acae7a31453c7135c61f2f4369c09c9bc164487d7fb85f9426cd2fc6aada",
      "source_tokens": 1659
    },
    {
      "unit_id": "understanding-deep-learning-p240",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p240",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p240"
      },
      "ordinal": 240,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "72bee193026061304e2fce56cc703084a47c5aaaa6f363a7af5c1dc0bd3d51d1",
      "source_tokens": 1786
    },
    {
      "unit_id": "understanding-deep-learning-p241",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 26102,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 25958
      },
      "ordinal": 241,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "91d799af5d73064f28c61f53ad76ed68f00b38be0305b0db49c88e142cc355e2",
      "source_tokens": 1777
    },
    {
      "unit_id": "understanding-deep-learning-p242",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p242",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p242"
      },
      "ordinal": 242,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8aab9b81d1ecec49e79d6ff4c1ec6540c38dc62631e6b81fc0fb8d0b46c809de",
      "source_tokens": 1832
    },
    {
      "unit_id": "understanding-deep-learning-p243",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p243",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p243"
      },
      "ordinal": 243,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5595ad4162424fdef1ae58aaf0408bf9f3f9fc87df4fe1a89f414eb20f1c2256",
      "source_tokens": 1750
    },
    {
      "unit_id": "understanding-deep-learning-p244",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p244",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p244"
      },
      "ordinal": 244,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ee9a0178876bd544ff5b71a4d82ac9d15eaf9f0deaf50af3a943fd8a9fc306a2",
      "source_tokens": 1722
    },
    {
      "unit_id": "understanding-deep-learning-p245",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p245",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p245"
      },
      "ordinal": 245,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "faf840a0f20c685a37ad006ddfa13f766ebb1e51ad370ddf938deffa790ccd7b",
      "source_tokens": 1754
    },
    {
      "unit_id": "understanding-deep-learning-p246",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p246",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p246"
      },
      "ordinal": 246,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "94058dc3d8e4d1aea89c329be1cf1c5090ab49639f12bb5ac1cc79b20d3cea64",
      "source_tokens": 1793
    },
    {
      "unit_id": "understanding-deep-learning-p247",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p247",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p247"
      },
      "ordinal": 247,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8738d4b277d2c68c5b0633cde761a1662021a1468dfd37948c470fa9920d4611",
      "source_tokens": 1775
    },
    {
      "unit_id": "understanding-deep-learning-p248",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p248",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p248"
      },
      "ordinal": 248,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b2c732d7b1e36f903c85dd34c8ffe2a87b87369bc755a0eda6db3437016690e9",
      "source_tokens": 1658
    },
    {
      "unit_id": "understanding-deep-learning-p249",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 27229,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 27087
      },
      "ordinal": 249,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "d3b3311507f28412c1c24f901e02b8062a05688745684affaf638b7ce99e522e",
      "source_tokens": 1796
    },
    {
      "unit_id": "understanding-deep-learning-p250",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p250",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p250"
      },
      "ordinal": 250,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ea27999ad7dade00f06c018e30ccd84665bc46d48d8e1b2a2f4dbcf1f9f805ca",
      "source_tokens": 1778
    },
    {
      "unit_id": "understanding-deep-learning-p251",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p251",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p251"
      },
      "ordinal": 251,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fc5789a420663a569bf6b0c5e67a8ae2a365f24b994979cf4f52d1ef0905039d",
      "source_tokens": 1718
    },
    {
      "unit_id": "understanding-deep-learning-p252",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p252",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p252"
      },
      "ordinal": 252,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f2ad042c61bdd1b8aaac089af31b4ed8e1bde0ce7e60f2b18b9c905c97802793",
      "source_tokens": 1738
    },
    {
      "unit_id": "understanding-deep-learning-p253",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p253",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p253"
      },
      "ordinal": 253,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ad85e0efd4f15f3827be2220f689a7ec5cabb096ce4b02117aa426d59a36daa7",
      "source_tokens": 1712
    },
    {
      "unit_id": "understanding-deep-learning-p254",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p254",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p254"
      },
      "ordinal": 254,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "67cc96cecad8a486d734f570089944528d929e653931ce39f99ca7d281f70ea2",
      "source_tokens": 1722
    },
    {
      "unit_id": "understanding-deep-learning-p255",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p255",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p255"
      },
      "ordinal": 255,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b6778be9c8c02f94006fb960058823730379c23f15fb50db051a7fa1c77f1975",
      "source_tokens": 1754
    },
    {
      "unit_id": "understanding-deep-learning-p256",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p256",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p256"
      },
      "ordinal": 256,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a3b219834109fc0c7a4f48183d17ede242fa370b54bb4c734a75882a73c4b972",
      "source_tokens": 1658
    },
    {
      "unit_id": "understanding-deep-learning-p257",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 28330,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 28194
      },
      "ordinal": 257,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e21b4a122b0fd1ca50b67038646f3da4517fd208873b4a41ca0f1837b157924d",
      "source_tokens": 1747
    },
    {
      "unit_id": "understanding-deep-learning-p258",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p258",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p258"
      },
      "ordinal": 258,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "05f08da853ea851bd89e1471da63ab8235763d51ac7bf540a7adb2dcd69fe12f",
      "source_tokens": 1709
    },
    {
      "unit_id": "understanding-deep-learning-p259",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 28592,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 28460
      },
      "ordinal": 259,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e5827d0eaab04cb14bfa68c4fc7f9624a990a01d9e91122459e096e322031d35",
      "source_tokens": 1804
    },
    {
      "unit_id": "understanding-deep-learning-p260",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p260",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p260"
      },
      "ordinal": 260,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "87726adf1d3ae51d35e9135ca16ac63e742b47fda9e6c7f72a141aa30004f469",
      "source_tokens": 1795
    },
    {
      "unit_id": "understanding-deep-learning-p261",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 28867,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 28734
      },
      "ordinal": 261,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "255242ed2f0b3d998fcb92a5d7d59a66716b8b79b33bedb7e9bdda766ee61792",
      "source_tokens": 1731
    },
    {
      "unit_id": "understanding-deep-learning-p262",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p262",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p262"
      },
      "ordinal": 262,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b4407f562bba4341c4d04315655710501d6649e72e577d491d54242c301ccf23",
      "source_tokens": 1729
    },
    {
      "unit_id": "understanding-deep-learning-p263",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 29153,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 29001
      },
      "ordinal": 263,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "426cf4f207b69db71936c4b3cad4057c9ef4c22db70dee8cd179646decaaa5ea",
      "source_tokens": 1766
    },
    {
      "unit_id": "understanding-deep-learning-p264",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p264",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p264"
      },
      "ordinal": 264,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cff148e971ddd1746e446e8466d0b0dbb5f80fe70690e6bad80b7380a5e7af54",
      "source_tokens": 1805
    },
    {
      "unit_id": "understanding-deep-learning-p265",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p265",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p265"
      },
      "ordinal": 265,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b14911f5a54ca92e220abbea6ef347d1c00232895dc24d8f5cea8215ec0beaef",
      "source_tokens": 1677
    },
    {
      "unit_id": "understanding-deep-learning-p266",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p266",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p266"
      },
      "ordinal": 266,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4d888a43630de3582bc44da23f2b7b89bcb24065d94d92134ecff11ef111172b",
      "source_tokens": 1746
    },
    {
      "unit_id": "understanding-deep-learning-p267",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p267",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p267"
      },
      "ordinal": 267,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6e34639a20934bb8b760151d8a661569285b99f26da686313dcf5f9062e98354",
      "source_tokens": 1822
    },
    {
      "unit_id": "understanding-deep-learning-p268",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p268",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p268"
      },
      "ordinal": 268,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "90aa3dae5baf716e0d2a9378f570fbb3961b4a553d7c7ea6b0b34e1b09fa8bf1",
      "source_tokens": 1816
    },
    {
      "unit_id": "understanding-deep-learning-p269",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 29987,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 29840
      },
      "ordinal": 269,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "83ffebb9ff613d198f07810a9ae6a91a6932ebd36b6664617667917afc69c244",
      "source_tokens": 1755
    },
    {
      "unit_id": "understanding-deep-learning-p270",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p270",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p270"
      },
      "ordinal": 270,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "62731c374832c1a6c4870d589d7e3044c5a4dc563c0b528fe09b24e2685efe45",
      "source_tokens": 1729
    },
    {
      "unit_id": "understanding-deep-learning-p271",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p271",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p271"
      },
      "ordinal": 271,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9fe491ecc1310a2c294f3165f72cf8e4b75c077ab0e85cc784237907a3dc9c7b",
      "source_tokens": 1795
    },
    {
      "unit_id": "understanding-deep-learning-p272",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p272",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p272"
      },
      "ordinal": 272,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "231f5772903e8f4ebb08453b3e65df77ce4c139da326d9e008724350390719f4",
      "source_tokens": 1772
    },
    {
      "unit_id": "understanding-deep-learning-p273",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 30559,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 30406
      },
      "ordinal": 273,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2691810be1939b7b61d57908d1358efab5ef4350f88f1669a0f0531b6455ec0e",
      "source_tokens": 1723
    },
    {
      "unit_id": "understanding-deep-learning-p274",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "chunk_id": "understanding-deep-learning-p274",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "understanding-deep-learning-p274"
      },
      "ordinal": 274,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2fd39aa5cb22e1a01dc983cb8b8b8ab2a1d7d499aea1b19f1327fc877e115fa8",
      "source_tokens": 1795
    },
    {
      "unit_id": "understanding-deep-learning-p275",
      "source_id": "book:understanding-deep-learning",
      "source_revision": "sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1",
      "medium": "book",
      "locator": {
        "end_line": 30764,
        "kind": "markdown-lines",
        "path": "data/markdown/understanding-deep-learning.md",
        "start_line": 30714
      },
      "ordinal": 275,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f7a0b878d2902bceeb30834e67fe7160c328241c0e3fbb0736c5a3d2b18f55b9",
      "source_tokens": 693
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
      "unit_id": "generative-deep-learning-p1",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p1",
        "parent_id": "generative-deep-learning-p1",
        "page_mapping": "not found"
      },
      "ordinal": 1,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "51a85099905b865e017a8bd3d101907e064f2ec24c4e97445aca12cf16be18a0",
      "source_tokens": 65
    },
    {
      "unit_id": "generative-deep-learning-p2",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p2",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p2"
      },
      "ordinal": 2,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "602dce4a621302580c251a3e923872fde2f2ad26686c3575359463a4ac396019",
      "source_tokens": 416
    },
    {
      "unit_id": "generative-deep-learning-p3",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p3",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p3"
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
      "content_sha256": "fc36e70508969435a3966b8ad93729265646199998612459d3700ee446ff8cff",
      "source_tokens": 839
    },
    {
      "unit_id": "generative-deep-learning-p4",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p4",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p4"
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
      "content_sha256": "c26d024844fadefeba89f5cdff14d675afd4a3f8f90be474be5c9760ed6818c9",
      "source_tokens": 639
    },
    {
      "unit_id": "generative-deep-learning-p5",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 247,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 163
      },
      "ordinal": 5,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6da4723797d8c33ad190c12676bb8f8782211b43774e0cd2e765a838bddeb517",
      "source_tokens": 1180
    },
    {
      "unit_id": "generative-deep-learning-p6",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 323,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 240
      },
      "ordinal": 6,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "daa4275828d51dc61d4fdb1677195b2e3df2eb419c74e6d4a467c3cc9516cb25",
      "source_tokens": 1070
    },
    {
      "unit_id": "generative-deep-learning-p7",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p7",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p7"
      },
      "ordinal": 7,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5f6b8cbb0192a5649ef985d90e38038f31d917a28edd27805d1e5cc4975d8e94",
      "source_tokens": 1354
    },
    {
      "unit_id": "generative-deep-learning-p8",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 456,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 419
      },
      "ordinal": 8,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2014741673ce43769f83bb5b74cc62f3f35c25d45ebef318a18fd9c5618c2935",
      "source_tokens": 388
    },
    {
      "unit_id": "generative-deep-learning-p9",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 610,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 451
      },
      "ordinal": 9,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a68b118ea05c179ebff9afd4693e950731b92187988687c9d339af97faa570e0",
      "source_tokens": 1303
    },
    {
      "unit_id": "generative-deep-learning-p10",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 815,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 603
      },
      "ordinal": 10,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "520b2ea6948bce1ffe84f8d490fda7875558c676122d2b19a9c37a198ba22e86",
      "source_tokens": 1561
    },
    {
      "unit_id": "generative-deep-learning-p11",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 964,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 812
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
      "content_sha256": "f583d2cf6147edc367f4d76bd6d112e3b14b6d73bf25fda5cdd946e00547fb66",
      "source_tokens": 835
    },
    {
      "unit_id": "generative-deep-learning-p12",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p12",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p12"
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
      "content_sha256": "85793881f1e64934558f1a30347ec171edf464237367bc9543b10314f35ca412",
      "source_tokens": 451
    },
    {
      "unit_id": "generative-deep-learning-p13",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1088,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 989
      },
      "ordinal": 13,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0dbc745f02fdfd8893464f631c29736c98930cc5c7d573d58a1b658e9570a301",
      "source_tokens": 1236
    },
    {
      "unit_id": "generative-deep-learning-p14",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1157,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1079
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
      "content_sha256": "f6f1ff3b784ed6e800b7180f82696231ae5d9755b1cead1fb5bedaf47c9167b8",
      "source_tokens": 941
    },
    {
      "unit_id": "generative-deep-learning-p15",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1197,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1152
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
      "content_sha256": "291eec4211433e162d583012bac6d586796d992ee48e16ac80fa58ec43704ff3",
      "source_tokens": 461
    },
    {
      "unit_id": "generative-deep-learning-p16",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p16",
        "parent_id": "generative-deep-learning-p16",
        "page_mapping": "not found"
      },
      "ordinal": 16,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e331d5ed773cecaca7671d27b82a8266caad8ae4837f1a779d48939457c03740",
      "source_tokens": 41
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
      "unit_id": "generative-deep-learning-p18",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1288,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1253
      },
      "ordinal": 18,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8287fea0a07c94d082965ae014dad66692b1f1d68766c6b96585ae082dce5b62",
      "source_tokens": 433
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
      "unit_id": "generative-deep-learning-p20",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p20",
        "parent_id": "generative-deep-learning-p20",
        "page_mapping": "not found"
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
      "content_sha256": "64c65370651be69ea8599b794a8f97101cadc9f720474ec4d5f62a6306a0485f",
      "source_tokens": 48
    },
    {
      "unit_id": "generative-deep-learning-p21",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1388,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1328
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
      "content_sha256": "b16743b89efa6d987867edb8e59235a98f01ac0ac09e551eca62309adba9b993",
      "source_tokens": 809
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
      "unit_id": "generative-deep-learning-p23",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1598,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1519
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
      "content_sha256": "8303ff8974e9a16a03d2b9e6a364c87c4464f561ae99058bd64b91c7a36821b2",
      "source_tokens": 874
    },
    {
      "unit_id": "generative-deep-learning-p24",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1639,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1594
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
      "content_sha256": "1735e3dddf5ebfdb15119b408e0d52349a0313f68ff952f4d4a4f6a4c99b25bf",
      "source_tokens": 473
    },
    {
      "unit_id": "generative-deep-learning-p25",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1703,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1633
      },
      "ordinal": 25,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e3aebeb79d817cea1c482bfd1848c1f911be98aee9e530c1269c8d89a06f6475",
      "source_tokens": 935
    },
    {
      "unit_id": "generative-deep-learning-p26",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p26",
        "parent_id": "generative-deep-learning-p26",
        "page_mapping": "not found"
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
      "content_sha256": "9519c57d1bc3fcaf3d640985218fcda54f1a11f1c6cc383e2e75fda403d1a6d3",
      "source_tokens": 178
    },
    {
      "unit_id": "generative-deep-learning-p27",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1837,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1688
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
      "content_sha256": "6dea9273ab1f7efad8566a035cdcb0b1c918b4275ad7ce4431f5a7024d2250dc",
      "source_tokens": 1841
    },
    {
      "unit_id": "generative-deep-learning-p28",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1955,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1832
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
      "content_sha256": "46dd58a3cb60e472495932e20a2f16cc1eeab54abf9a7551a10ba1ec5b327445",
      "source_tokens": 1780
    },
    {
      "unit_id": "generative-deep-learning-p29",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 1985,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 1948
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
      "content_sha256": "e6142ba80ceae7ebc51289f641a6ad8ed6cf61019941728ff7b5f7881fb3853e",
      "source_tokens": 476
    },
    {
      "unit_id": "generative-deep-learning-p30",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p30",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p30"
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
      "content_sha256": "d97dc68482797b92d148bbbe17530e3ce9b550c97eb9076420addc3147f2ed8f",
      "source_tokens": 1470
    },
    {
      "unit_id": "generative-deep-learning-p31",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2137,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2102
      },
      "ordinal": 31,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "47795f3da171235bce69a6835c9fa2e995acb8621372fce7dca015670d4c78d9",
      "source_tokens": 403
    },
    {
      "unit_id": "generative-deep-learning-p32",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p32",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p32"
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
      "content_sha256": "1278643975f3444d749b43f47f136a5ae732ca94c1f06f61b5d78075c0be54b0",
      "source_tokens": 75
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
      "unit_id": "generative-deep-learning-p35",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p35",
        "parent_id": "generative-deep-learning-p35",
        "page_mapping": "not found"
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
      "content_sha256": "721d99a5da166a3489da93015b1fad4c8980a301757c2ae7d138f16437533173",
      "source_tokens": 69
    },
    {
      "unit_id": "generative-deep-learning-p36",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2300,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2239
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
      "content_sha256": "85b17d942ecdd6c1e6da9056d0c8f8fc0285f90e6180043cdba8d89b2c50bc04",
      "source_tokens": 671
    },
    {
      "unit_id": "generative-deep-learning-p37",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p37",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p37"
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
      "content_sha256": "a904c7273637cb38aa965dadc5320f7e1714c01b13c941ae2892f66cf6e6499b",
      "source_tokens": 998
    },
    {
      "unit_id": "generative-deep-learning-p38",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p38",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p38"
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
      "content_sha256": "69d01be83cd6ee06467c324d9153a4265709f5929855a27450fabfeb8c92af08",
      "source_tokens": 592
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
      "unit_id": "generative-deep-learning-p40",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2569,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2497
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
      "content_sha256": "bddc5e98df0d2fe72db2ffb4357520399ab3f5e47e5519e3f73466dd1e6d44e1",
      "source_tokens": 986
    },
    {
      "unit_id": "generative-deep-learning-p41",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p41",
        "parent_id": "generative-deep-learning-p41",
        "page_mapping": "not found"
      },
      "ordinal": 41,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "17533ba2499f40d5ff3de3086d1f8cbf2f21b9380c24e77b1135dff32aa2b31c",
      "source_tokens": 47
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
      "unit_id": "generative-deep-learning-p43",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2788,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2737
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
      "content_sha256": "1d331680e76abbedf0c245ee2f8df4082d87c5c1c8df138db328475cc9bb108d",
      "source_tokens": 635
    },
    {
      "unit_id": "generative-deep-learning-p44",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2832,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2783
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
      "content_sha256": "880931c4062f13703d4f112305a872fd05797735fe10452968e873e074090720",
      "source_tokens": 630
    },
    {
      "unit_id": "generative-deep-learning-p45",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2855,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2827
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
      "content_sha256": "65a9412ee2d474dda1aa14703bc3f0ba2a5232eaef2a30fd31fd2f16f4f60297",
      "source_tokens": 331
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
      "unit_id": "generative-deep-learning-p47",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2942,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2907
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
      "content_sha256": "8719a03fc83f794cc78fd0c3b3b3d338e81a5730f76f5b75b983748433c6bf4d",
      "source_tokens": 466
    },
    {
      "unit_id": "generative-deep-learning-p48",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 2968,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2937
      },
      "ordinal": 48,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9f13a7641ab1c7d366e5450235dec2125e6b650c35ecd68779dbff6ad70092df",
      "source_tokens": 310
    },
    {
      "unit_id": "generative-deep-learning-p49",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3003,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2965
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
      "content_sha256": "cc5c148dccc866820ab2f7037e9fd3955e1feeaee961a6b9ebaa9deccac6847e",
      "source_tokens": 492
    },
    {
      "unit_id": "generative-deep-learning-p50",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3024,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 2993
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
      "content_sha256": "63e2112a4a2a1d8856cef9cea634b378be1ed2b446bc6d93aa471867a1ad6daf",
      "source_tokens": 361
    },
    {
      "unit_id": "generative-deep-learning-p51",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3070,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3019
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
      "content_sha256": "d8de7a60616422c33961e264023d6bd2aa4ae46f677b00ddfa5a624ef436555a",
      "source_tokens": 603
    },
    {
      "unit_id": "generative-deep-learning-p52",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p52",
        "parent_id": "generative-deep-learning-p52",
        "page_mapping": "not found"
      },
      "ordinal": 52,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f789958a198ecbd1440301f4eee63256650935007df4339e99f3ce95d12f5ea2",
      "source_tokens": 59
    },
    {
      "unit_id": "generative-deep-learning-p53",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3118,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3068
      },
      "ordinal": 53,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6014d7d14e76711fc53d0b1046e7bc5d0731b5b6aa758b6a1f012ae0d9dd5b2a",
      "source_tokens": 626
    },
    {
      "unit_id": "generative-deep-learning-p54",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3154,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3114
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
      "content_sha256": "8840fa101ec8b2e89414f92e658b2a7f5069ce086e0f53a6b11598cd23217f06",
      "source_tokens": 537
    },
    {
      "unit_id": "generative-deep-learning-p55",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3183,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3150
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
      "content_sha256": "938e1b29b6541c384723027baecd46bded9f05c6cadb4560c28775fc681ce13c",
      "source_tokens": 439
    },
    {
      "unit_id": "generative-deep-learning-p56",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3249,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3178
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
      "content_sha256": "5f4af84c5162a73b61b2cef67b99461515a7615d34eca061dc7da78d65cb1998",
      "source_tokens": 893
    },
    {
      "unit_id": "generative-deep-learning-p57",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p57",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p57"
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
      "content_sha256": "43f70cd0ce0120d2f3365f5ecda1f1f1a1bdf4a8dcd9a75c0e5bb893831a00ff",
      "source_tokens": 1599
    },
    {
      "unit_id": "generative-deep-learning-p58",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3506,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3363
      },
      "ordinal": 58,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9ec2cf6bf2a2dbc38a97518be8b1d9292fcc7df5ae878a976e5a9a52d3c01c4a",
      "source_tokens": 1677
    },
    {
      "unit_id": "generative-deep-learning-p59",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p59",
        "parent_id": "generative-deep-learning-p59",
        "page_mapping": "not found"
      },
      "ordinal": 59,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8a053256e46df66b17dbe5ab9bac50747abe445ce74ee2b837ae92269aa3da0a",
      "source_tokens": 51
    },
    {
      "unit_id": "generative-deep-learning-p60",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3538,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3502
      },
      "ordinal": 60,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8be89193dab5fa35ea1c8f8f506a23cf89fc67772cfd6a3d10ca73638e2e84e5",
      "source_tokens": 449
    },
    {
      "unit_id": "generative-deep-learning-p61",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3560,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3531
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
      "content_sha256": "1e77bbdf25832b5d915fb4039523867cdd34b8b3802e3cab55c9e792adad2a46",
      "source_tokens": 364
    },
    {
      "unit_id": "generative-deep-learning-p62",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p62",
        "parent_id": "generative-deep-learning-p62",
        "page_mapping": "not found"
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
      "content_sha256": "616f363169cc9d2ff829a6abe5e30f9e727ee4302d3bde45a2b1a079a0643c13",
      "source_tokens": 32
    },
    {
      "unit_id": "generative-deep-learning-p63",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3588,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3557
      },
      "ordinal": 63,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e32db11df51e828af3bfc7da95c49c5088ee8cd7013586a3bafc9a27d5486368",
      "source_tokens": 340
    },
    {
      "unit_id": "generative-deep-learning-p64",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p64",
        "parent_id": "generative-deep-learning-p64",
        "page_mapping": "not found"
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
      "content_sha256": "d9178ff0500c0e5027fac8b76ac03b9a7090896590c4bfa4bac9a7525dc7ef3a",
      "source_tokens": 68
    },
    {
      "unit_id": "generative-deep-learning-p65",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p65",
        "parent_id": "generative-deep-learning-p65",
        "page_mapping": "not found"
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
      "content_sha256": "9b2d703398f8b4da941a3217ed1acaf5eb99a353f4e5305afe25dee82f7c8d4d",
      "source_tokens": 74
    },
    {
      "unit_id": "generative-deep-learning-p66",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3666,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3583
      },
      "ordinal": 66,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4a6bf93034e3127e0d244933db8b5cabd6b733852daf8019c67358c4f62d4aec",
      "source_tokens": 963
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
      "unit_id": "generative-deep-learning-p69",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3777,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3730
      },
      "ordinal": 69,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fe1f94e15549652517871a115f08c0f2a905c28b74e01654b2f162b758c00426",
      "source_tokens": 529
    },
    {
      "unit_id": "generative-deep-learning-p70",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p70",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p70"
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
      "content_sha256": "c260770fa2a7cb543935cfaeb1d6635f3d7ec3c97c4525c7061eaeb4be3c2c40",
      "source_tokens": 475
    },
    {
      "unit_id": "generative-deep-learning-p71",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p71",
        "parent_id": "generative-deep-learning-p71",
        "page_mapping": "not found"
      },
      "ordinal": 71,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3dd8193915baaffcc5644e6d1d54c2ba7478ababc64c1dbb551f984284870a88",
      "source_tokens": 59
    },
    {
      "unit_id": "generative-deep-learning-p72",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3947,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3802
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
      "content_sha256": "f5360966e332a0f49d99915a5cc2a347e653043805ef333786af5608dee2dadb",
      "source_tokens": 1741
    },
    {
      "unit_id": "generative-deep-learning-p73",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 3994,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 3941
      },
      "ordinal": 73,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9f3334bb7fc940f85775bd0786eb426bf4328bf5ef2cab6d4af482dbfefb3538",
      "source_tokens": 653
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
      "unit_id": "generative-deep-learning-p76",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4109,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4072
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
      "content_sha256": "320c8430e0d9c1c6a20a99d81ab8231ce5e738f086d7a630fd5e130599dab977",
      "source_tokens": 529
    },
    {
      "unit_id": "generative-deep-learning-p77",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p77",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p77"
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
      "content_sha256": "3a2f5626bc61d886a9da80fc89635f0e1f8927e702e72a6d4312a69b982c1e8c",
      "source_tokens": 987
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
      "unit_id": "generative-deep-learning-p79",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p79",
        "parent_id": "generative-deep-learning-p79",
        "page_mapping": "not found"
      },
      "ordinal": 79,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0914f7e8f4c33d85d02b47486ba7b9756dfab210d9958942959fe18b87d9efb4",
      "source_tokens": 47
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
      "unit_id": "generative-deep-learning-p82",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p82",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p82"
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
      "content_sha256": "955b86580575a518b64eb2c76dddc738c73c41fbfd150ef267ffe4178b98be98",
      "source_tokens": 1117
    },
    {
      "unit_id": "generative-deep-learning-p83",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p83",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p83"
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
      "content_sha256": "80d7b403347dd35c793ba39acfaefd1906945e89e0aa07aac0f47167b2c01534",
      "source_tokens": 1061
    },
    {
      "unit_id": "generative-deep-learning-p84",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p84",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p84"
      },
      "ordinal": 84,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "be67438ed461154f31552a199c587a063e9a39ef94f01a089660ab19a52c0e33",
      "source_tokens": 793
    },
    {
      "unit_id": "generative-deep-learning-p85",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p85",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p85"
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
      "content_sha256": "a58d885b46d40b4cc515199495a6a7d3999ebb657d6391481486d4bb77daca9e",
      "source_tokens": 806
    },
    {
      "unit_id": "generative-deep-learning-p86",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4665,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4624
      },
      "ordinal": 86,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4c968c178d8f5c61da28eb2935928923d6b3902bf296ddb388b4d970d6da6fb3",
      "source_tokens": 490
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
      "unit_id": "generative-deep-learning-p90",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 4836,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4764
      },
      "ordinal": 90,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e55350f7ee5bc4cd3620022fbc9b4c7b5ced56a8ed739c7d6b36877e16bc16bc",
      "source_tokens": 898
    },
    {
      "unit_id": "generative-deep-learning-p91",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p91",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p91"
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
      "content_sha256": "e6b3cb8887ab098a748a0243775cf0c8d2aac0448f1722dfcbfa81e451f7911f",
      "source_tokens": 1734
    },
    {
      "unit_id": "generative-deep-learning-p92",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p92",
        "parent_id": "generative-deep-learning-p92",
        "page_mapping": "not found"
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
      "content_sha256": "48799533ed0f777f05bdbacc13c85b8761ef22f6592bec58cdf9837b13eac3e6",
      "source_tokens": 36
    },
    {
      "unit_id": "generative-deep-learning-p93",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5004,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 4963
      },
      "ordinal": 93,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "08a728e7c5158a5fe2fc76051e69d3c19c35af87d0069d51479339e7deba8a0a",
      "source_tokens": 471
    },
    {
      "unit_id": "generative-deep-learning-p94",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5034,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5001
      },
      "ordinal": 94,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "367e0505185c9be3232d9260a38ab334bc5e8d628f4bb0acf3f392e245a2492c",
      "source_tokens": 316
    },
    {
      "unit_id": "generative-deep-learning-p95",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5072,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5024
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
      "content_sha256": "75f0dee3fcd67dadb7d08d717f728021b762e78164bdc2f555f55d5d5ba8668d",
      "source_tokens": 523
    },
    {
      "unit_id": "generative-deep-learning-p96",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p96",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p96"
      },
      "ordinal": 96,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "41aa0a45dd2d8dbf065e054ef18789735fcfe157a7383b438d92974cdc45a5c0",
      "source_tokens": 469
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
      "unit_id": "generative-deep-learning-p98",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5190,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5144
      },
      "ordinal": 98,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9151fc30768553aec3ced2ef0c7df20c552eec883be470a4412c2f9872472772",
      "source_tokens": 651
    },
    {
      "unit_id": "generative-deep-learning-p99",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p99",
        "parent_id": "generative-deep-learning-p99",
        "page_mapping": "not found"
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
      "content_sha256": "8f11843d11a5b563efcd6ba5eaa3558dcc126cb61717ecc17aef378f2505a2b1",
      "source_tokens": 102
    },
    {
      "unit_id": "generative-deep-learning-p100",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5302,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5183
      },
      "ordinal": 100,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2bb6965ecd23a03611b9f70339ff9c92595ce7301a66b18dd822ae5566a4e0d4",
      "source_tokens": 1288
    },
    {
      "unit_id": "generative-deep-learning-p101",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5330,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5297
      },
      "ordinal": 101,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0dbe091302ef573c0a5a1c9f9cc0c87c51810df827ba92dc51ce30d0d8b7aeac",
      "source_tokens": 375
    },
    {
      "unit_id": "generative-deep-learning-p102",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p102",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p102"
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
      "content_sha256": "2311cd4ca407a22c79f203e5422e9ae5d1cd486528852c105f96941a8806b613",
      "source_tokens": 62
    },
    {
      "unit_id": "generative-deep-learning-p103",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p103",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p103"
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
      "content_sha256": "f99b5487e881b3620159e6a520dcaa12f63066e978128e97e8e195d20e8a1bc1",
      "source_tokens": 545
    },
    {
      "unit_id": "generative-deep-learning-p104",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5415,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5371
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
      "content_sha256": "0a0e8dbe59ae4f95b2552076181a5fbaa79e392cc4f93b3a83875cf1110e2b6e",
      "source_tokens": 519
    },
    {
      "unit_id": "generative-deep-learning-p105",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5500,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5411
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
      "content_sha256": "8f0e387ed9ee4b4d2feba7dcb654c58e2ca894b03042a2964cb4bc5b5e8e3df8",
      "source_tokens": 1113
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
      "unit_id": "generative-deep-learning-p107",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p107",
        "parent_id": "generative-deep-learning-p107",
        "page_mapping": "not found"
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
      "content_sha256": "e43245446c373af02e757d3ff9839518725a26657baa228a3f154bea66cfe370",
      "source_tokens": 64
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
      "unit_id": "generative-deep-learning-p109",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5681,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5630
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
      "content_sha256": "741e528c2d53c70173fc2bb3f2acb0be71bbd8b999efd0ee0d5f6d1059ce0ff4",
      "source_tokens": 564
    },
    {
      "unit_id": "generative-deep-learning-p110",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p110",
        "parent_id": "generative-deep-learning-p110",
        "page_mapping": "not found"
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
      "content_sha256": "f1a8a1a6fbe39c04b8963e5fd75e230c888ebef2c7af6a964feef7807b053a77",
      "source_tokens": 72
    },
    {
      "unit_id": "generative-deep-learning-p111",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5756,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5676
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
      "content_sha256": "fca4d7fe108010ed52fce8dd242d240ccd686d5113024e6c22a23ccdbabf3a76",
      "source_tokens": 934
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
      "unit_id": "generative-deep-learning-p113",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 5841,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 5789
      },
      "ordinal": 113,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cd3fb5a0e6c0c58fb9e32464f210c960038e96851a6e4cf0ad38a95d3216c89e",
      "source_tokens": 513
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
      "unit_id": "generative-deep-learning-p119",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p119",
        "parent_id": "generative-deep-learning-p119",
        "page_mapping": "not found"
      },
      "ordinal": 119,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "871f8a3abe96ca726fd3bbc16e0d79ed52cd9645a15aebf917ae285a1c18e6de",
      "source_tokens": 67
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
      "unit_id": "generative-deep-learning-p121",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6288,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6242
      },
      "ordinal": 121,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a13eb3d12cacdd08aba325d49de1e5f2ce2c51874f08108e561988e5672b8491",
      "source_tokens": 333
    },
    {
      "unit_id": "generative-deep-learning-p122",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6348,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6285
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
      "content_sha256": "73c2f8f145a99af4280c50744f2ece6196f45cee77170887694117d74c331806",
      "source_tokens": 867
    },
    {
      "unit_id": "generative-deep-learning-p123",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6472,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6342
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
      "content_sha256": "47953c9ead14623a8cbcdeb9c455b7d895cf6c8777eabbda5b029f45f8511a38",
      "source_tokens": 1620
    },
    {
      "unit_id": "generative-deep-learning-p124",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6563,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6467
      },
      "ordinal": 124,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bde72572a0260e2e2559a025ccda69893461806f36821dece7567ffced61edba",
      "source_tokens": 1283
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
      "unit_id": "generative-deep-learning-p126",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p126",
        "parent_id": "generative-deep-learning-p126",
        "page_mapping": "not found"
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
      "content_sha256": "42725165f10ff48b1e60766e23866d9204d4e30980bbf7fc62291f1fe0fbfe6d",
      "source_tokens": 47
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
      "unit_id": "generative-deep-learning-p128",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6806,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6719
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
      "content_sha256": "a764f504d58eb8a3d61c846eec55b22996326b381a40c80b3b36e5957280b9bc",
      "source_tokens": 1048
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
      "unit_id": "generative-deep-learning-p130",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 6920,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 6833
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
      "content_sha256": "9aafe88eb169ac07639e73424f4ab8da223ca1b737c9ccd209df5597851003c4",
      "source_tokens": 935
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
      "unit_id": "generative-deep-learning-p132",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p132",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p132"
      },
      "ordinal": 132,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "98eb6f35ccbaebcdc9e09383f6be90f0b1f38a33a5df4c39f2c7568f8d0170a5",
      "source_tokens": 1225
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
      "unit_id": "generative-deep-learning-p136",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p136",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p136"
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
      "content_sha256": "97e30d0ab8338b6147f1134eca5d334f60bad05b7f9081941b8147f2a2e5e5b1",
      "source_tokens": 486
    },
    {
      "unit_id": "generative-deep-learning-p137",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p137",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p137"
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
      "content_sha256": "12c22da66c611c4d113d3bf19e97b8111bb0ce8264584222e780c6e17afd36b7",
      "source_tokens": 556
    },
    {
      "unit_id": "generative-deep-learning-p138",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7324,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7257
      },
      "ordinal": 138,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b92f2afd1dbbbeb07df251cacc61ca7b434db89d75b611778e9113109554515c",
      "source_tokens": 822
    },
    {
      "unit_id": "generative-deep-learning-p139",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p139",
        "parent_id": "generative-deep-learning-p139",
        "page_mapping": "not found"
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
      "content_sha256": "53bc3250e082ca47c418c9df530b6fc901d53311327e529e36c6ebc9d4ffa377",
      "source_tokens": 189
    },
    {
      "unit_id": "generative-deep-learning-p140",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p140",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p140"
      },
      "ordinal": 140,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3374a5aa7d56ef3e55a0f4965baa2c0a1cdc7b4fb7fb9fbc76b3b995d1be1e53",
      "source_tokens": 318
    },
    {
      "unit_id": "generative-deep-learning-p141",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p141",
        "parent_id": "generative-deep-learning-p141",
        "page_mapping": "not found"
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
      "content_sha256": "0409f6deb6df8a91499b3380cc1ac166f383d62da5ea19ea8d0ddefc6801e95c",
      "source_tokens": 37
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
      "unit_id": "generative-deep-learning-p144",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p144",
        "parent_id": "generative-deep-learning-p144",
        "page_mapping": "not found"
      },
      "ordinal": 144,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "743c37ba25bfbe53bc2c88fd9494cad28c5aed99f651ad00ae28fa9c9e79f13d",
      "source_tokens": 90
    },
    {
      "unit_id": "generative-deep-learning-p145",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7577,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7434
      },
      "ordinal": 145,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8cf89a19b9384c0d3b5c2a74cdb877782ad8edff08bda489f9fa737921365430",
      "source_tokens": 1524
    },
    {
      "unit_id": "generative-deep-learning-p146",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p146",
        "parent_id": "generative-deep-learning-p146",
        "page_mapping": "not found"
      },
      "ordinal": 146,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8221bfa27b0d8602e89cbe7c6c638600c7bec069a975879db735eb9914963c30",
      "source_tokens": 186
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
      "unit_id": "generative-deep-learning-p148",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7696,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7640
      },
      "ordinal": 148,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "fae4f536a7c25320ddf1675625cfcf4b4058136ccec442ec4b64168beb0767f7",
      "source_tokens": 555
    },
    {
      "unit_id": "generative-deep-learning-p149",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7751,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7689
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
      "content_sha256": "8053ab0749801653cbfcffe61e62985c51a0c1b917cff5c3fcc404157356ff1f",
      "source_tokens": 694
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
      "unit_id": "generative-deep-learning-p151",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p151",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p151"
      },
      "ordinal": 151,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cd08e7a5e16be5d26a14fa03c28f42e3e2adbfadb5393cdb740e82a7d0570586",
      "source_tokens": 450
    },
    {
      "unit_id": "generative-deep-learning-p152",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p152",
        "parent_id": "generative-deep-learning-p152",
        "page_mapping": "not found"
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
      "content_sha256": "cd737ddb226cded280583bc3e46c4316f98d46adc25dde756a60d3cc52dcebe8",
      "source_tokens": 53
    },
    {
      "unit_id": "generative-deep-learning-p153",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 7875,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 7803
      },
      "ordinal": 153,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "251704cc68558f20291f36c77bf1cdd56fbc3e00e13934bfbf71d793fc7a4c16",
      "source_tokens": 885
    },
    {
      "unit_id": "generative-deep-learning-p154",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p154",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p154"
      },
      "ordinal": 154,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "10efdc0f4cae3c01aa37e16ca5676ab03d5f404a00ffc17b9cb19991157271d2",
      "source_tokens": 963
    },
    {
      "unit_id": "generative-deep-learning-p155",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p155",
        "parent_id": "generative-deep-learning-p155",
        "page_mapping": "not found"
      },
      "ordinal": 155,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1fa13859ba3a172373db2c18411a18dd839e76897a824ec67752d09d90684876",
      "source_tokens": 181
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
      "unit_id": "generative-deep-learning-p157",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8052,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8006
      },
      "ordinal": 157,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "46101062e8f945d645b0e8ed15b9135a48e751c4d2123199de7b326db15738c3",
      "source_tokens": 541
    },
    {
      "unit_id": "generative-deep-learning-p158",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8080,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8048
      },
      "ordinal": 158,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5dcaaf83384183b3af7abe20eb98b120c5d9508cd0ff1e3b399ad14865ea121a",
      "source_tokens": 347
    },
    {
      "unit_id": "generative-deep-learning-p159",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8130,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8075
      },
      "ordinal": 159,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "3b709c49aebeab0276792ec2834e4d019f1e7f9ad2b2b44a79f01acdae160a3d",
      "source_tokens": 681
    },
    {
      "unit_id": "generative-deep-learning-p160",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8170,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8126
      },
      "ordinal": 160,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "df42f0f95edbd4a95cd9fe7d8d2e100bb48780c25e50b05e9d9003a8e8731153",
      "source_tokens": 541
    },
    {
      "unit_id": "generative-deep-learning-p161",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8201,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8164
      },
      "ordinal": 161,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "5560c33c6f275f17997a61a340371e35be9b69ad0a9e4322ea98d81bcf3c8ba1",
      "source_tokens": 460
    },
    {
      "unit_id": "generative-deep-learning-p162",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p162",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p162"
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
      "content_sha256": "923543f55780e7621a6698ba728e5c42ddd14f3256860c21e21565de9af0050c",
      "source_tokens": 193
    },
    {
      "unit_id": "generative-deep-learning-p163",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p163",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p163"
      },
      "ordinal": 163,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e2f34948465e531f3a0e952702f1ce35ca787ff243aa3be450d1fd9812aa579b",
      "source_tokens": 81
    },
    {
      "unit_id": "generative-deep-learning-p164",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p164",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p164"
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
      "content_sha256": "09ea10ac7e935313e49a70ed960421181becb52aa556bbb375df9c8a47326093",
      "source_tokens": 498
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
      "unit_id": "generative-deep-learning-p167",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8407,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8335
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
      "content_sha256": "a67586f3371c22d99268fc874bcce411e149b5fd6f8fd23774fbecad9ca39adb",
      "source_tokens": 895
    },
    {
      "unit_id": "generative-deep-learning-p168",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p168",
        "parent_id": "generative-deep-learning-p168",
        "page_mapping": "not found"
      },
      "ordinal": 168,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ca498084c10bb0eafe9624ad9c571a6259a486c5814c57770f9fd8b06f358d62",
      "source_tokens": 43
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
      "unit_id": "generative-deep-learning-p170",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p170",
        "parent_id": "generative-deep-learning-p170",
        "page_mapping": "not found"
      },
      "ordinal": 170,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1da65e8cecd7e58183a4536fd60444fc1b531f7d47fb7250672dc65d81680cc4",
      "source_tokens": 31
    },
    {
      "unit_id": "generative-deep-learning-p171",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8493,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8447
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
      "content_sha256": "00af2232b98e0a3421b5d8004059b831e508664c3134a3a2adb5336919a58dec",
      "source_tokens": 661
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
      "unit_id": "generative-deep-learning-p173",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "generative-deep-learning-p173",
        "parent_id": "generative-deep-learning-p173",
        "page_mapping": "not found"
      },
      "ordinal": 173,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "853acb4ac41afd82c5e13a3c45f8fa29363cd1004f42e562b2b840034fb3bf98",
      "source_tokens": 86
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
      "unit_id": "generative-deep-learning-p175",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8602,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8558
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
      "content_sha256": "c40410e17460ecefc3a3a2f9a441b20cb33a611a0e904529bea56361adc87dbd",
      "source_tokens": 566
    },
    {
      "unit_id": "generative-deep-learning-p176",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8633,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8595
      },
      "ordinal": 176,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ca88fa0042e8c9fe2a7f7d87a55dc21e13e6bcb67e98e07bbe9020659dc75179",
      "source_tokens": 535
    },
    {
      "unit_id": "generative-deep-learning-p177",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8727,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8630
      },
      "ordinal": 177,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6e5bae428bdbc8771d11587b541bc7d0e4a92b96bbee338e192a7fd44a55b0bf",
      "source_tokens": 1345
    },
    {
      "unit_id": "generative-deep-learning-p178",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p178",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p178"
      },
      "ordinal": 178,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8a15224a8539b90aad5b0f7ce7f765262255847aca156287250c90dd07e09195",
      "source_tokens": 70
    },
    {
      "unit_id": "generative-deep-learning-p179",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "chunk_id": "generative-deep-learning-p179",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "generative-deep-learning-p179"
      },
      "ordinal": 179,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c0fe45bf57608bb02d2a6971c5b8254d235bbb204f3fc99c7706179854b9cb7e",
      "source_tokens": 381
    },
    {
      "unit_id": "generative-deep-learning-p180",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8779,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8751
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
      "content_sha256": "603588b451a73a76b8dae0476b8ebc73e49c7a9a298e941bce0e3016ed90b821",
      "source_tokens": 351
    },
    {
      "unit_id": "generative-deep-learning-p181",
      "source_id": "book:generative-deep-learning",
      "source_revision": "sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26",
      "medium": "book",
      "locator": {
        "end_line": 8871,
        "kind": "markdown-lines",
        "path": "data/markdown/generative-deep-learning.md",
        "start_line": 8773
      },
      "ordinal": 181,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "92b79811a4df884ca0f1db594ecc591e652990712075721015ada18e0b66947d",
      "source_tokens": 1380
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
      "unit_id": "strengthening-deep-neural-networks-p1",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p1",
        "parent_id": "strengthening-deep-neural-networks-p1",
        "page_mapping": "not found"
      },
      "ordinal": 1,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a5e8ccd5dbca8fdd90a3c0170b05792759f0400b55ef19b3184f3e9b04b9d4aa",
      "source_tokens": 58
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p2",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p2",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p2"
      },
      "ordinal": 2,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "a5733da9e80cc57e83b0ac5685486f14413d4b403209a53c09589a42c4c9bb0b",
      "source_tokens": 863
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
      "unit_id": "strengthening-deep-neural-networks-p5",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 271,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 205
      },
      "ordinal": 5,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "b841bbddb59a94642b8370d5969d2967f16b27daf4a209f38003f0f8a3b0e71a",
      "source_tokens": 903
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p6",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p6",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p6"
      },
      "ordinal": 6,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "16cbb505f7c481e263a0d97b8c541bd38fe5609291302b6616fba7938f91c9ff",
      "source_tokens": 662
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p7",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 350,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 309
      },
      "ordinal": 7,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "912e5ca3976bd6976c45a63203e6e258a22170db0c4bb26717783fffb7be25c9",
      "source_tokens": 512
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p8",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 375,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 345
      },
      "ordinal": 8,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f620c9d78ac1a3f4324e257775988eed64eb76daf48dd38cb55a1416ac204fbd",
      "source_tokens": 386
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p9",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p9",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p9"
      },
      "ordinal": 9,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e475e4e7f4d70899ea6e2d58e26707bca4afd20ef69836203ee369de96b32555",
      "source_tokens": 1128
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p10",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p10",
        "parent_id": "strengthening-deep-neural-networks-p10",
        "page_mapping": "not found"
      },
      "ordinal": 10,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f5c817342ea7515594c830139eb7917dfce59d21061fc17fa568ce5efd93fefb",
      "source_tokens": 79
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p11",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 531,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 446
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
      "content_sha256": "fb999c59407784e493f2c58af128ca56a1af13be29e37b3f55c81376245487f8",
      "source_tokens": 1087
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p12",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 563,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 526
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
      "content_sha256": "e1b1f3bb79c3b86f11a66b9436d8d9df0f21325ae7108352973fd6471e04fbdc",
      "source_tokens": 439
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p13",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p13",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p13"
      },
      "ordinal": 13,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1672d50c2edf6d4d7924a4552b2bf7363196700b39113d08c6c3070655af81ac",
      "source_tokens": 690
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p14",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 637,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 602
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
      "content_sha256": "d6004494c1fe938e8fac05c75edf81c626ec3c636493cd19eb56805a239b7a25",
      "source_tokens": 443
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p15",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 681,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 633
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
      "content_sha256": "72c218094a23198026bd2248ac312ae75208f1613bca753250837b3461e12a54",
      "source_tokens": 626
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p16",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p16",
        "parent_id": "strengthening-deep-neural-networks-p16",
        "page_mapping": "not found"
      },
      "ordinal": 16,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bcc074e994b24ef73e8b2b55f3649895bddaaf2291b79a88c2f53df6865a63e0",
      "source_tokens": 34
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
      "unit_id": "strengthening-deep-neural-networks-p18",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 813,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 753
      },
      "ordinal": 18,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9ac8f94075bcd20afc0e2d20e548a5f2bfa5e9afcc7067fb499ef259e2da3a1e",
      "source_tokens": 732
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p19",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p19",
        "parent_id": "strengthening-deep-neural-networks-p19",
        "page_mapping": "not found"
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
      "content_sha256": "0a63aa63e4154478bf1e545b594789cbf7e36b965df3c1833606eb57f9d76d8a",
      "source_tokens": 82
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p20",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 890,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 811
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
      "content_sha256": "2d3cdcae1c68414982cb94bdfc4bf4ea5f543ec8fc5e09e3a6bbd1a9f631bbe0",
      "source_tokens": 993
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
      "unit_id": "strengthening-deep-neural-networks-p23",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p23",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p23"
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
      "content_sha256": "26948e5bfbc3c3b4862e774e38bbf22d7ad5603dffbb432720792366e91a3678",
      "source_tokens": 459
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p24",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1209,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1083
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
      "content_sha256": "9aae6de8ae80676ace19b5ccbdbb9de62e84866e0c9453117bf3a5b7f2909eb8",
      "source_tokens": 1562
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p25",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1356,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1205
      },
      "ordinal": 25,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "29f848ccf491cdd47898aea76e9eaff8f5968b670a2336a48978da1f5746fbc3",
      "source_tokens": 1654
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
      "unit_id": "strengthening-deep-neural-networks-p27",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1490,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1378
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
      "content_sha256": "ae98421bfde588dc49e480ce161a67f04c2d3877d8418f3f2fe9d59e80f79fbe",
      "source_tokens": 1442
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p28",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 1604,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 1483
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
      "content_sha256": "bacc105288ef1e0fc1072c0d26dbb6daaa1004b11e23f47b940e0ee7ea359e73",
      "source_tokens": 1685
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
      "unit_id": "strengthening-deep-neural-networks-p30",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p30",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p30"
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
      "content_sha256": "4dcf84ab7973ef2e661ff5ca8f1016958ecd5969b632df932349dca1d73b9d5d",
      "source_tokens": 42
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p31",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p31",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p31"
      },
      "ordinal": 31,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "820885757e7edc6769647dfc27816264c40d3bfa99ade2ecc7f0be6536c40496",
      "source_tokens": 1179
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p32",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p32",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p32"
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
      "content_sha256": "52bedb1162fea133a9028a5c546acaad1419d560b98765ccc46e9bcbab36c741",
      "source_tokens": 280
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
      "unit_id": "strengthening-deep-neural-networks-p35",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p35",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p35"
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
      "content_sha256": "ce9a6031406c6098f663c97512ddf8da8717e7314ae7bd26567d53fbca8ccdd9",
      "source_tokens": 681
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
      "unit_id": "strengthening-deep-neural-networks-p37",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p37",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p37"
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
      "content_sha256": "e003a79c6f2f9cf81de42b145370ba124db692837534e3426787d31569dc3f82",
      "source_tokens": 800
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
      "unit_id": "strengthening-deep-neural-networks-p39",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p39",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p39"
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
      "content_sha256": "059ce8a7f76422841841c7367120f4e1c21a8234a6e134f949e6c7381b1ac18c",
      "source_tokens": 400
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p40",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p40",
        "parent_id": "strengthening-deep-neural-networks-p40",
        "page_mapping": "not found"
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
      "content_sha256": "83c772d596174ebdf913d275e1c32724694010c65c5add3992a3ea49767694e7",
      "source_tokens": 56
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p41",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p41",
        "parent_id": "strengthening-deep-neural-networks-p41",
        "page_mapping": "not found"
      },
      "ordinal": 41,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c8e71efb7dc0611ebc8db8cf7c186f4e237ca069c4c4d9469ac3de99321b9ad2",
      "source_tokens": 62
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
      "unit_id": "strengthening-deep-neural-networks-p44",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2364,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2226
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
      "content_sha256": "16c3d789afc46b992f10f9995f5907ac952596fb72d9bc60a4600dfcb5ac0d41",
      "source_tokens": 1715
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
      "unit_id": "strengthening-deep-neural-networks-p47",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2536,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2417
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
      "content_sha256": "19cddc47d57c8f8dc8cd3dc32c984dcf462a36a9d1ec0eb1d1610e02c4a03204",
      "source_tokens": 1691
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p48",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2633,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2532
      },
      "ordinal": 48,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "0b8b2569e282e60790d0ac5562f45ad85e4a541161dc8f02eff9e89f37f6a66c",
      "source_tokens": 1300
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p49",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2663,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2629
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
      "content_sha256": "85ffbea139796e279287548c1d1310448dc2bab82857a8b4f1f1785621e0f74b",
      "source_tokens": 379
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
      "unit_id": "strengthening-deep-neural-networks-p51",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p51",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p51"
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
      "content_sha256": "c8f8449d4604cf9ab4dc6525978f9d0fcf3f9f731979baa096a0c24e67b92868",
      "source_tokens": 1184
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p52",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2874,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2840
      },
      "ordinal": 52,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "bdf1a21b127d019fde657ee29a61a653ad406796a2b3dbf40d79e81f6d977e5e",
      "source_tokens": 467
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p53",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p53",
        "parent_id": "strengthening-deep-neural-networks-p53",
        "page_mapping": "not found"
      },
      "ordinal": 53,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "40f300e5f8af8a776b2d07ca867e8b07a2714f7ccb4bfafbfe04c61b844c9ca1",
      "source_tokens": 53
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p54",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 2991,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2869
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
      "content_sha256": "cd9b717ec94ea33211f04885c156460b93082035166f8cf50246529606b5a3f1",
      "source_tokens": 1577
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p55",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3084,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 2986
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
      "content_sha256": "45e4a0513da303245365c14b4435bf3069b069eddbe07e0a891d451efcaf5b10",
      "source_tokens": 1261
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p56",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3182,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3080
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
      "content_sha256": "dfd6a367247067bc55a32f1a1b264f5fd43e2cb2980790da511b951cd52c2b39",
      "source_tokens": 1159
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
      "unit_id": "strengthening-deep-neural-networks-p58",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p58",
        "parent_id": "strengthening-deep-neural-networks-p58",
        "page_mapping": "not found"
      },
      "ordinal": 58,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "94ef5a0bd9d3deeb3e49dc0f57063fbd5de601121180109b75628bdd08cbd9dc",
      "source_tokens": 49
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p59",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3351,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3248
      },
      "ordinal": 59,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "247bb9dcc39f81f91dc531dad088d83225f16adac6d29bb1594f9c6631799275",
      "source_tokens": 1324
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p60",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3455,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3346
      },
      "ordinal": 60,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "94d6102d2584ababb390593f1d1c456f37f314f481d9d045decf52b34d1ac3dd",
      "source_tokens": 1511
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p61",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3492,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3458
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
      "content_sha256": "b5e18cf1f9c1224d58eed7e71b8078ac94a1801f58203a92283f3740fe22f4af",
      "source_tokens": 457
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
      "unit_id": "strengthening-deep-neural-networks-p63",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3725,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3603
      },
      "ordinal": 63,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "8d6f2cdcee393ac6f3fb83817a394b5fd7a57bc99d748895d9e6390d7340705c",
      "source_tokens": 1427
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
      "unit_id": "strengthening-deep-neural-networks-p65",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3878,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3790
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
      "content_sha256": "51a9691ff998d0854128484124294d6a2db9ddec897647ed3fc74f2f04882ff0",
      "source_tokens": 974
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p66",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 3943,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3833
      },
      "ordinal": 66,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "7ad0292556a2c5cfe9907ff3db0a233b68d3859adb518006aaecd92b20ae1d28",
      "source_tokens": 1055
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p67",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p67",
        "parent_id": "strengthening-deep-neural-networks-p67",
        "page_mapping": "not found"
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
      "content_sha256": "080d4bab6db839b38be64c30988c58548b6ee348fd9e68d4c87a5671d58ee47b",
      "source_tokens": 61
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p68",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4079,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 3939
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
      "content_sha256": "dcbdce29c2bc5ef7220c0bac748a11effa06c55544347436633aab08eaf61246",
      "source_tokens": 1787
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p69",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4143,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4066
      },
      "ordinal": 69,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f6507313168d6d78c4901819176cd9d424846018c9ad79dd8a19e7cef78fe3b9",
      "source_tokens": 1156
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
      "unit_id": "strengthening-deep-neural-networks-p71",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4250,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4202
      },
      "ordinal": 71,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "c89ea609574c63c69e01ee51b854218059ca36d7dea386f46028fbcf3efebc5b",
      "source_tokens": 635
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p72",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4275,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4253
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
      "content_sha256": "9da7730d33b352e8dbf6049a499f3dab9ecbe4b17560ae05addd8bd086091695",
      "source_tokens": 319
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p73",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p73",
        "parent_id": "strengthening-deep-neural-networks-p73",
        "page_mapping": "not found"
      },
      "ordinal": 73,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "f11c0c3891d3005ac463f35944ae08593c721d753b52b6e32fc32b9eaa9a60a7",
      "source_tokens": 37
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p74",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p74",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p74"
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
      "content_sha256": "149c3a2f09a446c3562386b20a3543397bdedae2292e112ea38b413025799f7d",
      "source_tokens": 542
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p75",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4371,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4321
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
      "content_sha256": "200938ed6d2ba93421fa591d156409fc47e1693be307b2a96b087b3231b69b3c",
      "source_tokens": 608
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
      "unit_id": "strengthening-deep-neural-networks-p78",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4548,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4519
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
      "content_sha256": "ff73651a847ab54f86681ffefa409b48153cd4dfbc451a5b7602813cd2712da6",
      "source_tokens": 333
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p79",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4653,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4544
      },
      "ordinal": 79,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2cafa03daefeb55474a0531ed2c174b14acaafd9e1eb9be2fd032ef5a696fd63",
      "source_tokens": 1543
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
      "unit_id": "strengthening-deep-neural-networks-p81",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4760,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4721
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
      "content_sha256": "881c87c3cd2c1c214fd267cd202996af4a733b1f10a41faafbb9f97d8a114596",
      "source_tokens": 527
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p82",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4804,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4756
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
      "content_sha256": "d1b2849b1cc70600b8a7e086c29d9898f1097dfc964220e78c33fdaf432944dc",
      "source_tokens": 566
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p83",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 4874,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4800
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
      "content_sha256": "03129f83852523b69b11b17c57947d7ef92b4bf60e3e4b93313d6b25a5b50210",
      "source_tokens": 1013
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p84",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5010,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 4868
      },
      "ordinal": 84,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "4231b8f444e356c88cfc2afce0b1795881a6c90df65a930361d920efbbbee653",
      "source_tokens": 1938
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p85",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5038,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5004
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
      "content_sha256": "110eff1dc489f704a912e7e258024cb45c5913909950fd7954c4eae32ace9029",
      "source_tokens": 420
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p86",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p86",
        "parent_id": "strengthening-deep-neural-networks-p86",
        "page_mapping": "not found"
      },
      "ordinal": 86,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "2a55cd3c68dd7720811b066cf553a658cfe74dc4c0dd68a0605c5624d9db16e0",
      "source_tokens": 32
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p87",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5068,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5034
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
      "content_sha256": "179aad1682dd7d66927f639cf3bdee3fc1b4277d6a76ac24f9de40ddd6336e44",
      "source_tokens": 373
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
      "unit_id": "strengthening-deep-neural-networks-p90",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5227,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5208
      },
      "ordinal": 90,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "66cd31b0f6f3eba3c6813d48e17144e7c8bc5620f839535d1b8d9e767620b4b5",
      "source_tokens": 273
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
      "unit_id": "strengthening-deep-neural-networks-p92",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p92",
        "parent_id": "strengthening-deep-neural-networks-p92",
        "page_mapping": "not found"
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
      "content_sha256": "c79dd2c216a44aac3759e490217388562be8e79fd21a4e7bb0cc29013ab7573e",
      "source_tokens": 86
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p93",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5423,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5285
      },
      "ordinal": 93,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "cb18b05f9d652f74339661f64da42a43c18090e4af1829648d90bc1d45a3a56d",
      "source_tokens": 1846
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p94",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5472,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5420
      },
      "ordinal": 94,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "6c188b7062356f4454935e94d6941e66b0050a64a71019cfd0508410a6c79f57",
      "source_tokens": 650
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p95",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5518,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5467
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
      "content_sha256": "64cc3ff06de08034fc20c493a0edb24f5151b3effa25c610a63b56f7f5654963",
      "source_tokens": 649
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p96",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5650,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5512
      },
      "ordinal": 96,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "9a2d47282ec09522df24166c23b7867f540eb2b2ff4461e68edbea127b433196",
      "source_tokens": 1825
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
      "unit_id": "strengthening-deep-neural-networks-p98",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5738,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5691
      },
      "ordinal": 98,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "aec60df843a0e173ed794d46522634a1794886d129843c58ecf23d3fddf8b3d9",
      "source_tokens": 561
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p99",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5766,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5734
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
      "content_sha256": "52603fd2ea3264f417f8bfbacd4a674839983101cd695923d7234cabc96c520d",
      "source_tokens": 365
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p100",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "chunk_id": "strengthening-deep-neural-networks-p100",
        "kind": "legacy-chunk",
        "page_mapping": "not found",
        "parent_id": "strengthening-deep-neural-networks-p100"
      },
      "ordinal": 100,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "1d5c388b578a9419425387026724a1f222512793f3affa1bee655864914e7e06",
      "source_tokens": 568
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p101",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 5906,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 5828
      },
      "ordinal": 101,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e012a2f69610d1e36da0749b8c88c57aa2f21004b9c987e87b762eb5ef3d13a0",
      "source_tokens": 963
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
      "unit_id": "strengthening-deep-neural-networks-p104",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6203,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6142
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
      "content_sha256": "cfd72dbc62637e16fdf57d800279eabbd6d884ad1bbe43daa1d1234a1db76451",
      "source_tokens": 645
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
      "unit_id": "strengthening-deep-neural-networks-p106",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6421,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6298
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
      "content_sha256": "4b9d963943350411acad5170246fe5dc129912bad3221da0a489585b5c9b5ccd",
      "source_tokens": 1504
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p107",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6531,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6417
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
      "content_sha256": "3bb1baa844a3a82ecd7ce8f4090b1a4a8f6b95b7192945be62c2990db2f6c733",
      "source_tokens": 1589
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
      "unit_id": "strengthening-deep-neural-networks-p111",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6824,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6738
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
      "content_sha256": "e26b7df24a742a16f7e43b3bd79ce0f653bcbbf4a35f9820e83fa1b1f16a8648",
      "source_tokens": 1135
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p112",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p112",
        "parent_id": "strengthening-deep-neural-networks-p112",
        "page_mapping": "not found"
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
      "content_sha256": "59713001a1d2009786853bad382e2c806562364782f41a3a391408f1b251ab17",
      "source_tokens": 77
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p113",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 6866,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6818
      },
      "ordinal": 113,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "ef56172144b071e1a083fad6b0fb3f0801d9c4eeb6add3b7a547441b998069b2",
      "source_tokens": 530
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
      "unit_id": "strengthening-deep-neural-networks-p115",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p115",
        "parent_id": "strengthening-deep-neural-networks-p115",
        "page_mapping": "not found"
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
      "content_sha256": "203eeacc3f1b1c2b5f6c1fc45390718fedd7f86c499b0b0223793f584ace234c",
      "source_tokens": 83
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p116",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 7000,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 6936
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
      "content_sha256": "7a38af5916bd9c26d232944d0f94e6536f1d3ab7368f0bde6c918314ad44d9a6",
      "source_tokens": 889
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
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p119",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "kind": "legacy-chunk",
        "chunk_id": "strengthening-deep-neural-networks-p119",
        "parent_id": "strengthening-deep-neural-networks-p119",
        "page_mapping": "not found"
      },
      "ordinal": 119,
      "omissions": [
        "Unavailable to text extraction: image",
        "Unavailable to text extraction: audio",
        "Unavailable to text extraction: video",
        "Original-asset archive and parse completeness: not found. inventory_complete applies only to frozen indexed parent membership.",
        "Known defects preserved: dropped short final group; repeated heading suffixes.",
        "Historical truncation extent and exact quote checks: not found."
      ],
      "content_sha256": "e4f1bf9da1291f542684694b623aaec769d0f07227b64a14effcfdfc2a70a33e",
      "source_tokens": 240
    },
    {
      "unit_id": "strengthening-deep-neural-networks-p120",
      "source_id": "book:strengthening-deep-neural-networks",
      "source_revision": "sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30",
      "medium": "book",
      "locator": {
        "end_line": 7166,
        "kind": "markdown-lines",
        "path": "data/markdown/strengthening-deep-neural-networks.md",
        "start_line": 7105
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
      "content_sha256": "f12ccfcac5312abdc97404a86a6699bc3fce6b3837fff1f54fa45216fb50f7c0",
      "source_tokens": 589
    }
  ],
  "subscopes": [
    {
      "scope_id": "answer-benefit/section-01",
      "required_units": [
        "hands-on-large-language-models-p59"
      ],
      "curator_unit_id": "hands-on-large-language-models-p59",
      "context_note": "heading \"Recent Improvements to the Transformer Architecture > The Transformer Block\"; chapter 29; ordinal 59/542; 8151 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-02",
      "required_units": [
        "hands-on-large-language-models-p87"
      ],
      "curator_unit_id": "hands-on-large-language-models-p87",
      "context_note": "heading \"Using Text Generation Models > Loading a Text Generation Model\"; chapter 46; ordinal 87/542; 4010 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-03",
      "required_units": [
        "hands-on-large-language-models-p91"
      ],
      "curator_unit_id": "hands-on-large-language-models-p91",
      "context_note": "heading \"Advanced Prompt Engineering > Chain Prompting: Breaking up the Problem\"; chapter 48; ordinal 91/542; 4077 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-04",
      "required_units": [
        "natural-language-processing-transformers-p34"
      ],
      "curator_unit_id": "natural-language-processing-transformers-p34",
      "context_note": "heading \"Chapter 3. Transformer Anatomy > The Transformer Architecture\"; chapter 3; ordinal 34/204; 5738 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-05",
      "required_units": [
        "natural-language-processing-transformers-p82"
      ],
      "curator_unit_id": "natural-language-processing-transformers-p82",
      "context_note": "heading \"Chapter 6. Summarization > The CNN/DailyMail Dataset\"; chapter 6; ordinal 82/204; 4262 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-06",
      "required_units": [
        "natural-language-processing-transformers-p122"
      ],
      "curator_unit_id": "natural-language-processing-transformers-p122",
      "context_note": "heading \"Chapter 8. Making Transformers Efficient in Production > Making Models Smaller via Knowledge Distillation > Knowledge Distillation for Fine-Tuning\"; chapter 8; ordinal 122/204; 5626 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-07",
      "required_units": [
        "natural-language-processing-transformers-p170"
      ],
      "curator_unit_id": "natural-language-processing-transformers-p170",
      "context_note": "heading \"Chapter 10. Training Transformers from Scratch > Building a Tokenizer\"; chapter 10; ordinal 170/204; 4948 chars; mapped; replaces p167 (round 0); the Building a Tokenizer section is complete in this parent: it ends at \"This list of indices is then the input for our neural network.\" and the next parent (p171) is only the heading stub of the next subsection. The leading lines (validation-split upload commands) are the chunker's overlap from the preceding subsection, not part of the unit's claims",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-08",
      "required_units": [
        "transformers-in-action-p26"
      ],
      "curator_unit_id": "transformers-in-action-p26",
      "context_note": "heading \"3 Model families and architecture variants > 3.4 Embedding models and RAG > 3.4.1 What is an embedding?\"; chapter 5; ordinal 26/124; 8669 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-09",
      "required_units": [
        "transformers-in-action-p69"
      ],
      "curator_unit_id": "transformers-in-action-p69",
      "context_note": "heading \"6 Multimodal models > 6.3 Modality-specific tokenization > 6.3.1 Images and visual embeddings\"; chapter 9; ordinal 69/124; 4554 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-10",
      "required_units": [
        "transformers-in-action-p104"
      ],
      "curator_unit_id": "transformers-in-action-p104",
      "context_note": "heading \"9 Optimizing and scaling large language models > 9.2 Sharding for memory optimization\"; chapter 12; ordinal 104/124; 6820 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-11",
      "required_units": [
        "build-reasoning-model-p38"
      ],
      "curator_unit_id": "build-reasoning-model-p38",
      "context_note": "heading \"Chapter 4 Improving reasoning with inference-time scaling > 4.3\tGenerating better responses with chain-of-thought prompting\"; chapter 4; ordinal 38/165; 6545 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-12",
      "required_units": [
        "build-reasoning-model-p65"
      ],
      "curator_unit_id": "build-reasoning-model-p65",
      "context_note": "heading \"Chapter 5 Inference-time scaling via self-refinement > 5.7\tSelf-refinement through iterative feedback\"; chapter 5; ordinal 65/165; 5720 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-13",
      "required_units": [
        "build-reasoning-model-p106",
        "build-reasoning-model-p107"
      ],
      "curator_unit_id": "build-reasoning-model-p106",
      "context_note": "heading \"Chapter 7 Improving GRPO for reinforcement learning > 7.5\tControlling how much the model changes with a KL term > 7.5.2\tTraining with a KL loss term\"; chapter 7; ordinal 106/165; 7476 chars; mapped; scope extended by one parent (p107, 2060 chars) so that the importance-weighted KL loss that replaces the simplified loss, and the closing qualifications (omit the KL term for math data, per Dr. GRPO, Olmo 3, DeepSeek-V3.2), are inside the read scope",
      "scope_bound": "The unit's claims end in build-reasoning-model-p107 at \"...since we don't have to keep an additional reference model in memory.\" (end of section 7.5.2). The 7.6 introductory paragraph and the Figure 7.17 caption that follow inside p107 are the next section's opening and are outside the unit."
    },
    {
      "scope_id": "answer-benefit/section-14",
      "required_units": [
        "domain-specific-small-language-models-p20"
      ],
      "curator_unit_id": "domain-specific-small-language-models-p20",
      "context_note": "heading \"Part 2 Core domain-specific LLMs > 2 Tuning for a specific domain > 2.5\tRAG or fine-tuning?\"; chapter 2; ordinal 20/166; 5911 chars; mapped; replaces p71 (round 0); section 2.5 \"RAG or fine-tuning?\" is complete in this parent and is followed by the chapter 2 Summary bullets, which close the chapter (p21 is only the chapter 3 heading stub). The leading LoRA training/inference code is the chunker's overlap from section 2.4, not part of the unit's claims",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-15",
      "required_units": [
        "domain-specific-small-language-models-p32"
      ],
      "curator_unit_id": "domain-specific-small-language-models-p32",
      "context_note": "heading \"Part 2 Core domain-specific LLMs > 4 Running inference > 4.1.4\tEvaluating the generated content\"; chapter 2; ordinal 32/166; 4918 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-16",
      "required_units": [
        "domain-specific-small-language-models-p109"
      ],
      "curator_unit_id": "domain-specific-small-language-models-p109",
      "context_note": "heading \"Part 4 Advanced concepts > 11 Deployment and serving > 11.2\tFastAPI\"; chapter 4; ordinal 109/166; 4942 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-17",
      "required_units": [
        "domain-specific-small-language-models-p127"
      ],
      "curator_unit_id": "domain-specific-small-language-models-p127",
      "context_note": "heading \"Part 4 Advanced concepts > 12 Running on your laptop > 12.5\tRunning an LLM locally with Jan\"; chapter 4; ordinal 127/166; 4130 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-18",
      "required_units": [
        "hands-on-rag-production-p48"
      ],
      "curator_unit_id": "hands-on-rag-production-p48",
      "context_note": "heading \"Chapter 3. Scaling Your RAG Stack > Advanced Data Ingestion > Handling a Large Volume of Documents\"; chapter 3; ordinal 48/172; 8578 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-19",
      "required_units": [
        "hands-on-rag-production-p80"
      ],
      "curator_unit_id": "hands-on-rag-production-p80",
      "context_note": "heading \"Chapter 4. Deploying RAG to Production > Challenges with RAG in Production > Total Cost of Ownership\"; chapter 4; ordinal 80/172; 6103 chars; mapped; replaces p120 (round 0), whose heading was stale (chapter 7 tool-calling/MCP text labelled as a chapter 6 LLM-as-a-Judge continuation); this parent is chapter 4 text under a chapter 4 heading. The Total Cost of Ownership subsection is complete here (direct costs, indirect and ongoing costs, additional considerations, cost monitoring, cascading-model routing, Figure 4-1 caption); the next parent (p81) is only the RAG Evaluation heading stub. The leading two sentences are overlap from the Team and Expertise subsection",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-20",
      "required_units": [
        "hands-on-rag-production-p91"
      ],
      "curator_unit_id": "hands-on-rag-production-p91",
      "context_note": "heading \"Chapter 5. The RAG Platform > DIY Versus Platform RAG > RAG Sprawl and Centralized Governance\"; chapter 5; ordinal 91/172; 5354 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-21",
      "required_units": [
        "hands-on-rag-production-p103"
      ],
      "curator_unit_id": "hands-on-rag-production-p103",
      "context_note": "heading \"Chapter 6. Evaluating Your RAG Application > How Does RAG Fail? > Retrieval Failures\"; chapter 6; ordinal 103/172; 5457 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-22",
      "required_units": [
        "ai-powered-search-p48"
      ],
      "curator_unit_id": "ai-powered-search-p48",
      "context_note": "heading \"3 Ranking and content-based relevance > 3.2 Controlling the relevance calculation > 3.2.3 Choosing multiplicative vs. additive boosting for relevance functions\"; chapter 4; ordinal 48/280; 4270 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-23",
      "required_units": [
        "ai-powered-search-p103"
      ],
      "curator_unit_id": "ai-powered-search-p103",
      "context_note": "heading \"7 Interpreting query intent through semantic search > 7.1 The mechanics of query interpretation\"; chapter 9; ordinal 103/280; 5796 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-24",
      "required_units": [
        "ai-powered-search-p155"
      ],
      "curator_unit_id": "ai-powered-search-p155",
      "context_note": "heading \"10 Learning to rank for generalizable search relevance > 10.4 Step 3: Transforming LTR to a traditional machine learning problem > 10.4.1 SVMrank: Transforming ranking to binary classification\"; chapter 13; ordinal 155/280; 4203 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-25",
      "required_units": [
        "ai-powered-search-p227"
      ],
      "curator_unit_id": "ai-powered-search-p227",
      "context_note": "heading \"13 Semantic search with dense vectors > 13.7 Quantization and representation learning for more efficient vector search > 13.7.4 Matryoshka Representation Learning\"; chapter 17; ordinal 227/280; 6957 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-26",
      "required_units": [
        "designing-llm-applications-p35"
      ],
      "curator_unit_id": "designing-llm-applications-p35",
      "context_note": "heading \"Part I. LLM Ingredients > Chapter 2. Pre-Training Data > Data Mixtures\"; chapter 1; ordinal 35/232; 4332 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-27",
      "required_units": [
        "designing-llm-applications-p104"
      ],
      "curator_unit_id": "designing-llm-applications-p104",
      "context_note": "heading \"Part II. Utilizing LLMs > Chapter 6. Fine-Tuning > Batch Size\"; chapter 2; ordinal 104/232; 4167 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-28",
      "required_units": [
        "designing-llm-applications-p183"
      ],
      "curator_unit_id": "designing-llm-applications-p183",
      "context_note": "heading \"Part III. LLM Application Paradigms > Chapter 11. Representation Learning and Embeddings > Similarity Measures\"; chapter 3; ordinal 183/232; 5478 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-29",
      "required_units": [
        "generative-ai-in-action-p37"
      ],
      "curator_unit_id": "generative-ai-in-action-p37",
      "context_note": "heading \"3 Working through an API: Generating text > 3.1 Model categories\"; chapter 4; ordinal 37/257; 5441 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-30",
      "required_units": [
        "generative-ai-in-action-p111"
      ],
      "curator_unit_id": "generative-ai-in-action-p111",
      "context_note": "heading \"7 Retrieval-augmented generation: The secret weapon > 7.4 Retriever system\"; chapter 9; ordinal 111/257; 5878 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-31",
      "required_units": [
        "generative-ai-in-action-p150"
      ],
      "curator_unit_id": "generative-ai-in-action-p150",
      "context_note": "heading \"9 Tailoring models with model adaptation and fine-tuning > 9.7 RLHF overview\"; chapter 11; ordinal 150/257; 5588 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-32",
      "required_units": [
        "generative-ai-in-action-p216"
      ],
      "curator_unit_id": "generative-ai-in-action-p216",
      "context_note": "heading \"12 Evaluations and benchmarks > 12.4 New evaluation benchmarks\"; chapter 15; ordinal 216/257; 8686 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-33",
      "required_units": [
        "building-applications-ai-agents-p33"
      ],
      "curator_unit_id": "building-applications-ai-agents-p33",
      "context_note": "heading \"3. User Experience Design for Agentic Systems > Interaction Modalities > The Autonomy Slider\"; chapter 3; ordinal 33/196; 6241 chars; mapped; replaces p36 (round 0); The Autonomy Slider subsection is complete in this parent, from its definition (attributed to Andrej Karpathy) through the two worked examples and the five design principles to its closing question; the next parent (p34) opens a new H2. The leading two sentences are overlap from the preceding subsection. Locator kind is legacy-chunk (the catalog records page_mapping \"not found\" for this parent); it opens by chunk id through the evidence reader",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-34",
      "required_units": [
        "building-applications-ai-agents-p84",
        "building-applications-ai-agents-p85"
      ],
      "curator_unit_id": "building-applications-ai-agents-p84",
      "context_note": "heading \"6. Knowledge and Memory > GraphRAG > Promise and Peril of Dynamic Knowledge Graphs\"; chapter 6; ordinal 84/196; 5809 chars; mapped; scope extended by one parent (p85, 2191 chars) so that the mitigation strategies (validation, scalable architecture, security and privacy controls, human oversight) and the closing assessment are inside the read scope",
      "scope_bound": "The unit's claims end in building-applications-ai-agents-p85 at \"...driving forward the capabilities of intelligent systems in an ever-evolving digital landscape.\" (end of Promise and Peril of Dynamic Knowledge Graphs). The Note-Taking paragraph that follows inside p85 is the next subsection's opening and is outside the unit."
    },
    {
      "scope_id": "answer-benefit/section-35",
      "required_units": [
        "building-applications-ai-agents-p135"
      ],
      "curator_unit_id": "building-applications-ai-agents-p135",
      "context_note": "heading \"9. Validation and Measurement > Holistic Evaluation > Consistency\"; chapter 9; ordinal 135/196; 6121 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-36",
      "required_units": [
        "building-applications-ai-agents-p166",
        "building-applications-ai-agents-p167"
      ],
      "curator_unit_id": "building-applications-ai-agents-p166",
      "context_note": "heading \"11. Improvement Loops > Continuous Learning\"; chapter 11; ordinal 166/196; 8174 chars; mapped; scope extended by one parent (p167, 3680 chars, legacy-chunk locator) so that the offline-retraining use conditions and its relation to feedback and experimentation are inside the read scope; the chapter conclusion closes the span at a chapter boundary",
      "scope_bound": "The unit is the Continuous Learning section plus the chapter 11 Conclusion; it ends at the end of chapter 11 (\"...they thrive.\", last line of building-applications-ai-agents-p167). The next parent (p168) opens chapter 12."
    },
    {
      "scope_id": "answer-benefit/section-37",
      "required_units": [
        "illustrated-guide-ai-agents-p36"
      ],
      "curator_unit_id": "illustrated-guide-ai-agents-p36",
      "context_note": "heading \"The Paradigm Shift from Train-Time Compute to Test-Time Compute > Train-Time Compute Versus Test-Time Compute\"; chapter 15; ordinal 36/175; 4381 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-38",
      "required_units": [
        "illustrated-guide-ai-agents-p84"
      ],
      "curator_unit_id": "illustrated-guide-ai-agents-p84",
      "context_note": "heading \"Tool Learning > Reinforcement Learning\"; chapter 31; ordinal 84/175; 7076 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-39",
      "required_units": [
        "illustrated-guide-ai-agents-p134"
      ],
      "curator_unit_id": "illustrated-guide-ai-agents-p134",
      "context_note": "heading \"Agent Society > Emotional Intelligence\"; chapter 54; ordinal 134/175; 8313 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-40",
      "required_units": [
        "llms-in-production-p56"
      ],
      "curator_unit_id": "llms-in-production-p56",
      "context_note": "heading \"3 Large language model operations: Building a platform for LLMs > 3.4 Infrastructure, GPUs, and Vector Databases\"; chapter 3; ordinal 56/244; 5316 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-41",
      "required_units": [
        "llms-in-production-p113"
      ],
      "curator_unit_id": "llms-in-production-p113",
      "context_note": "heading \"5 Training large language models: How to generate the generator > 5.3 Advanced training techniques > 5.3.3 Reinforcement learning with human feedback\"; chapter 5; ordinal 113/244; 6651 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-42",
      "required_units": [
        "llms-in-production-p159"
      ],
      "curator_unit_id": "llms-in-production-p159",
      "context_note": "heading \"7 Prompt engineering: Becoming an LLM whisperer > 7.2 Prompt engineering basics > 7.2.2 Prompting hyperparameters\"; chapter 7; ordinal 159/244; 5297 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-43",
      "required_units": [
        "llmops-p37"
      ],
      "curator_unit_id": "llmops-p37",
      "context_note": "heading \"Chapter 3. LLM-Based Applications > The LLMOps Question > Choosing the Best Model for Your Application\"; chapter 3; ordinal 37/172; 5238 chars; mapped; replaces p31 (round 0); the Choosing the Best Model for Your Application subsection is complete in this parent (champion/challenger and A/A tests, distributions over repeated runs, significance testing, Example 3-1) and ends at \"...a worthwhile replacement for the champion.\"; the next parent (p38) opens Other Application Metrics. The leading request-JSON block is overlap from the preceding subsection",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-44",
      "required_units": [
        "llmops-p111"
      ],
      "curator_unit_id": "llmops-p111",
      "context_note": "heading \"Chapter 6. API-First LLM Deployment > API Implementation\"; chapter 6; ordinal 111/172; 4446 chars; mapped; replaces p109 (round 0); the API Implementation section is complete in this parent (Step 1 endpoints, Step 2 FastAPI implementation, Step 3 test, then the API-management activity list) and ends at \"...adding new features as needed.\"; the next parent (p112) opens Credential Management. The leading REST paragraph is overlap from Developing APIs for LLMs",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-45",
      "required_units": [
        "llmops-p135",
        "llmops-p136"
      ],
      "curator_unit_id": "llmops-p135",
      "context_note": "heading \"Chapter 7. Evaluation for LLMs > Traditional Metrics Aren’t Enough > Capturing Feedback\"; chapter 7; ordinal 135/172; 5750 chars; mapped; scope extended by one parent (p136, 2554 chars) so that the rest of Stage 3 (drift detection), Stage 4 (feedback signal monitoring) and the four-layer integration guidance are inside the read scope; the chapter conclusion closes the span at a chapter boundary",
      "scope_bound": "The unit is the Capturing Feedback subsection (four observability stages and the integration guidance) plus the chapter 7 Conclusion; it ends at the end of the chapter 7 body (\"...the principles will remain the same.\", last line of llmops-p136). The next parent (p137) is the chapter's References list."
    },
    {
      "scope_id": "answer-benefit/section-46",
      "required_units": [
        "building-reliable-ai-systems-p32"
      ],
      "curator_unit_id": "building-reliable-ai-systems-p32",
      "context_note": "heading \"3 Grounding outputs with RAG > 3.5 Building an effective RAG system\"; chapter 4; ordinal 32/222; 7019 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-47",
      "required_units": [
        "building-reliable-ai-systems-p94"
      ],
      "curator_unit_id": "building-reliable-ai-systems-p94",
      "context_note": "heading \"5 Fine-tuning LLMs for improved performance > 5.4 Knowledge distillation for LLMs\"; chapter 6; ordinal 94/222; 7143 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/section-48",
      "required_units": [
        "building-reliable-ai-systems-p164"
      ],
      "curator_unit_id": "building-reliable-ai-systems-p164",
      "context_note": "heading \"9 Evaluation and performance for LLMs and agents > 9.2 Essential architectural patterns for performance > 9.2.2 Handling surges with batching: System-level vs. OpenAI’s Batch API\"; chapter 12; ordinal 164/222; 7841 chars; mapped",
      "scope_bound": "Whole curator parent section; overlap convention in notes applies."
    },
    {
      "scope_id": "answer-benefit/hands-on-large-language-models",
      "required_units": [
        "hands-on-large-language-models-p59",
        "hands-on-large-language-models-p87",
        "hands-on-large-language-models-p91"
      ]
    },
    {
      "scope_id": "answer-benefit/natural-language-processing-transformers",
      "required_units": [
        "natural-language-processing-transformers-p34",
        "natural-language-processing-transformers-p82",
        "natural-language-processing-transformers-p122",
        "natural-language-processing-transformers-p170"
      ]
    },
    {
      "scope_id": "answer-benefit/transformers-in-action",
      "required_units": [
        "transformers-in-action-p26",
        "transformers-in-action-p69",
        "transformers-in-action-p104"
      ]
    },
    {
      "scope_id": "answer-benefit/build-reasoning-model",
      "required_units": [
        "build-reasoning-model-p38",
        "build-reasoning-model-p65",
        "build-reasoning-model-p106",
        "build-reasoning-model-p107"
      ]
    },
    {
      "scope_id": "answer-benefit/domain-specific-small-language-models",
      "required_units": [
        "domain-specific-small-language-models-p20",
        "domain-specific-small-language-models-p32",
        "domain-specific-small-language-models-p109",
        "domain-specific-small-language-models-p127"
      ]
    },
    {
      "scope_id": "answer-benefit/hands-on-rag-production",
      "required_units": [
        "hands-on-rag-production-p48",
        "hands-on-rag-production-p80",
        "hands-on-rag-production-p91",
        "hands-on-rag-production-p103"
      ]
    },
    {
      "scope_id": "answer-benefit/ai-powered-search",
      "required_units": [
        "ai-powered-search-p48",
        "ai-powered-search-p103",
        "ai-powered-search-p155",
        "ai-powered-search-p227"
      ]
    },
    {
      "scope_id": "answer-benefit/designing-llm-applications",
      "required_units": [
        "designing-llm-applications-p35",
        "designing-llm-applications-p104",
        "designing-llm-applications-p183"
      ]
    },
    {
      "scope_id": "answer-benefit/generative-ai-in-action",
      "required_units": [
        "generative-ai-in-action-p37",
        "generative-ai-in-action-p111",
        "generative-ai-in-action-p150",
        "generative-ai-in-action-p216"
      ]
    },
    {
      "scope_id": "answer-benefit/building-applications-ai-agents",
      "required_units": [
        "building-applications-ai-agents-p33",
        "building-applications-ai-agents-p84",
        "building-applications-ai-agents-p85",
        "building-applications-ai-agents-p135",
        "building-applications-ai-agents-p166",
        "building-applications-ai-agents-p167"
      ]
    },
    {
      "scope_id": "answer-benefit/illustrated-guide-ai-agents",
      "required_units": [
        "illustrated-guide-ai-agents-p36",
        "illustrated-guide-ai-agents-p84",
        "illustrated-guide-ai-agents-p134"
      ]
    },
    {
      "scope_id": "answer-benefit/llms-in-production",
      "required_units": [
        "llms-in-production-p56",
        "llms-in-production-p113",
        "llms-in-production-p159"
      ]
    },
    {
      "scope_id": "answer-benefit/llmops",
      "required_units": [
        "llmops-p37",
        "llmops-p111",
        "llmops-p135",
        "llmops-p136"
      ]
    },
    {
      "scope_id": "answer-benefit/building-reliable-ai-systems",
      "required_units": [
        "building-reliable-ai-systems-p32",
        "building-reliable-ai-systems-p94",
        "building-reliable-ai-systems-p164"
      ]
    },
    {
      "scope_id": "figure-trial/understanding-deep-learning",
      "required_units": [
        "understanding-deep-learning-p0",
        "understanding-deep-learning-p1",
        "understanding-deep-learning-p2",
        "understanding-deep-learning-p3",
        "understanding-deep-learning-p4",
        "understanding-deep-learning-p5",
        "understanding-deep-learning-p6",
        "understanding-deep-learning-p7",
        "understanding-deep-learning-p8",
        "understanding-deep-learning-p9",
        "understanding-deep-learning-p10",
        "understanding-deep-learning-p11",
        "understanding-deep-learning-p12",
        "understanding-deep-learning-p13",
        "understanding-deep-learning-p14",
        "understanding-deep-learning-p15",
        "understanding-deep-learning-p16",
        "understanding-deep-learning-p17",
        "understanding-deep-learning-p18",
        "understanding-deep-learning-p19",
        "understanding-deep-learning-p20",
        "understanding-deep-learning-p21",
        "understanding-deep-learning-p22",
        "understanding-deep-learning-p23",
        "understanding-deep-learning-p24",
        "understanding-deep-learning-p25",
        "understanding-deep-learning-p26",
        "understanding-deep-learning-p27",
        "understanding-deep-learning-p28",
        "understanding-deep-learning-p29",
        "understanding-deep-learning-p30",
        "understanding-deep-learning-p31",
        "understanding-deep-learning-p32",
        "understanding-deep-learning-p33",
        "understanding-deep-learning-p34",
        "understanding-deep-learning-p35",
        "understanding-deep-learning-p36",
        "understanding-deep-learning-p37",
        "understanding-deep-learning-p38",
        "understanding-deep-learning-p39",
        "understanding-deep-learning-p40",
        "understanding-deep-learning-p41",
        "understanding-deep-learning-p42",
        "understanding-deep-learning-p43",
        "understanding-deep-learning-p44",
        "understanding-deep-learning-p45",
        "understanding-deep-learning-p46",
        "understanding-deep-learning-p47",
        "understanding-deep-learning-p48",
        "understanding-deep-learning-p49",
        "understanding-deep-learning-p50",
        "understanding-deep-learning-p51",
        "understanding-deep-learning-p52",
        "understanding-deep-learning-p53",
        "understanding-deep-learning-p54",
        "understanding-deep-learning-p55",
        "understanding-deep-learning-p56",
        "understanding-deep-learning-p57",
        "understanding-deep-learning-p58",
        "understanding-deep-learning-p59",
        "understanding-deep-learning-p60",
        "understanding-deep-learning-p61",
        "understanding-deep-learning-p62",
        "understanding-deep-learning-p63",
        "understanding-deep-learning-p64",
        "understanding-deep-learning-p65",
        "understanding-deep-learning-p66",
        "understanding-deep-learning-p67",
        "understanding-deep-learning-p68",
        "understanding-deep-learning-p69",
        "understanding-deep-learning-p70",
        "understanding-deep-learning-p71",
        "understanding-deep-learning-p72",
        "understanding-deep-learning-p73",
        "understanding-deep-learning-p74",
        "understanding-deep-learning-p75",
        "understanding-deep-learning-p76",
        "understanding-deep-learning-p77",
        "understanding-deep-learning-p78",
        "understanding-deep-learning-p79",
        "understanding-deep-learning-p80",
        "understanding-deep-learning-p81",
        "understanding-deep-learning-p82",
        "understanding-deep-learning-p83",
        "understanding-deep-learning-p84",
        "understanding-deep-learning-p85",
        "understanding-deep-learning-p86",
        "understanding-deep-learning-p87",
        "understanding-deep-learning-p88",
        "understanding-deep-learning-p89",
        "understanding-deep-learning-p90",
        "understanding-deep-learning-p91",
        "understanding-deep-learning-p92",
        "understanding-deep-learning-p93",
        "understanding-deep-learning-p94",
        "understanding-deep-learning-p95",
        "understanding-deep-learning-p96",
        "understanding-deep-learning-p97",
        "understanding-deep-learning-p98",
        "understanding-deep-learning-p99",
        "understanding-deep-learning-p100",
        "understanding-deep-learning-p101",
        "understanding-deep-learning-p102",
        "understanding-deep-learning-p103",
        "understanding-deep-learning-p104",
        "understanding-deep-learning-p105",
        "understanding-deep-learning-p106",
        "understanding-deep-learning-p107",
        "understanding-deep-learning-p108",
        "understanding-deep-learning-p109",
        "understanding-deep-learning-p110",
        "understanding-deep-learning-p111",
        "understanding-deep-learning-p112",
        "understanding-deep-learning-p113",
        "understanding-deep-learning-p114",
        "understanding-deep-learning-p115",
        "understanding-deep-learning-p116",
        "understanding-deep-learning-p117",
        "understanding-deep-learning-p118",
        "understanding-deep-learning-p119",
        "understanding-deep-learning-p120",
        "understanding-deep-learning-p121",
        "understanding-deep-learning-p122",
        "understanding-deep-learning-p123",
        "understanding-deep-learning-p124",
        "understanding-deep-learning-p125",
        "understanding-deep-learning-p126",
        "understanding-deep-learning-p127",
        "understanding-deep-learning-p128",
        "understanding-deep-learning-p129",
        "understanding-deep-learning-p130",
        "understanding-deep-learning-p131",
        "understanding-deep-learning-p132",
        "understanding-deep-learning-p133",
        "understanding-deep-learning-p134",
        "understanding-deep-learning-p135",
        "understanding-deep-learning-p136",
        "understanding-deep-learning-p137",
        "understanding-deep-learning-p138",
        "understanding-deep-learning-p139",
        "understanding-deep-learning-p140",
        "understanding-deep-learning-p141",
        "understanding-deep-learning-p142",
        "understanding-deep-learning-p143",
        "understanding-deep-learning-p144",
        "understanding-deep-learning-p145",
        "understanding-deep-learning-p146",
        "understanding-deep-learning-p147",
        "understanding-deep-learning-p148",
        "understanding-deep-learning-p149",
        "understanding-deep-learning-p150",
        "understanding-deep-learning-p151",
        "understanding-deep-learning-p152",
        "understanding-deep-learning-p153",
        "understanding-deep-learning-p154",
        "understanding-deep-learning-p155",
        "understanding-deep-learning-p156",
        "understanding-deep-learning-p157",
        "understanding-deep-learning-p158",
        "understanding-deep-learning-p159",
        "understanding-deep-learning-p160",
        "understanding-deep-learning-p161",
        "understanding-deep-learning-p162",
        "understanding-deep-learning-p163",
        "understanding-deep-learning-p164",
        "understanding-deep-learning-p165",
        "understanding-deep-learning-p166",
        "understanding-deep-learning-p167",
        "understanding-deep-learning-p168",
        "understanding-deep-learning-p169",
        "understanding-deep-learning-p170",
        "understanding-deep-learning-p171",
        "understanding-deep-learning-p172",
        "understanding-deep-learning-p173",
        "understanding-deep-learning-p174",
        "understanding-deep-learning-p175",
        "understanding-deep-learning-p176",
        "understanding-deep-learning-p177",
        "understanding-deep-learning-p178",
        "understanding-deep-learning-p179",
        "understanding-deep-learning-p180",
        "understanding-deep-learning-p181",
        "understanding-deep-learning-p182",
        "understanding-deep-learning-p183",
        "understanding-deep-learning-p184",
        "understanding-deep-learning-p185",
        "understanding-deep-learning-p186",
        "understanding-deep-learning-p187",
        "understanding-deep-learning-p188",
        "understanding-deep-learning-p189",
        "understanding-deep-learning-p190",
        "understanding-deep-learning-p191",
        "understanding-deep-learning-p192",
        "understanding-deep-learning-p193",
        "understanding-deep-learning-p194",
        "understanding-deep-learning-p195",
        "understanding-deep-learning-p196",
        "understanding-deep-learning-p197",
        "understanding-deep-learning-p198",
        "understanding-deep-learning-p199",
        "understanding-deep-learning-p200",
        "understanding-deep-learning-p201",
        "understanding-deep-learning-p202",
        "understanding-deep-learning-p203",
        "understanding-deep-learning-p204",
        "understanding-deep-learning-p205",
        "understanding-deep-learning-p206",
        "understanding-deep-learning-p207",
        "understanding-deep-learning-p208",
        "understanding-deep-learning-p209",
        "understanding-deep-learning-p210",
        "understanding-deep-learning-p211",
        "understanding-deep-learning-p212",
        "understanding-deep-learning-p213",
        "understanding-deep-learning-p214",
        "understanding-deep-learning-p215",
        "understanding-deep-learning-p216",
        "understanding-deep-learning-p217",
        "understanding-deep-learning-p218",
        "understanding-deep-learning-p219",
        "understanding-deep-learning-p220",
        "understanding-deep-learning-p221",
        "understanding-deep-learning-p222",
        "understanding-deep-learning-p223",
        "understanding-deep-learning-p224",
        "understanding-deep-learning-p225",
        "understanding-deep-learning-p226",
        "understanding-deep-learning-p227",
        "understanding-deep-learning-p228",
        "understanding-deep-learning-p229",
        "understanding-deep-learning-p230",
        "understanding-deep-learning-p231",
        "understanding-deep-learning-p232",
        "understanding-deep-learning-p233",
        "understanding-deep-learning-p234",
        "understanding-deep-learning-p235",
        "understanding-deep-learning-p236",
        "understanding-deep-learning-p237",
        "understanding-deep-learning-p238",
        "understanding-deep-learning-p239",
        "understanding-deep-learning-p240",
        "understanding-deep-learning-p241",
        "understanding-deep-learning-p242",
        "understanding-deep-learning-p243",
        "understanding-deep-learning-p244",
        "understanding-deep-learning-p245",
        "understanding-deep-learning-p246",
        "understanding-deep-learning-p247",
        "understanding-deep-learning-p248",
        "understanding-deep-learning-p249",
        "understanding-deep-learning-p250",
        "understanding-deep-learning-p251",
        "understanding-deep-learning-p252",
        "understanding-deep-learning-p253",
        "understanding-deep-learning-p254",
        "understanding-deep-learning-p255",
        "understanding-deep-learning-p256",
        "understanding-deep-learning-p257",
        "understanding-deep-learning-p258",
        "understanding-deep-learning-p259",
        "understanding-deep-learning-p260",
        "understanding-deep-learning-p261",
        "understanding-deep-learning-p262",
        "understanding-deep-learning-p263",
        "understanding-deep-learning-p264",
        "understanding-deep-learning-p265",
        "understanding-deep-learning-p266",
        "understanding-deep-learning-p267",
        "understanding-deep-learning-p268",
        "understanding-deep-learning-p269",
        "understanding-deep-learning-p270",
        "understanding-deep-learning-p271",
        "understanding-deep-learning-p272",
        "understanding-deep-learning-p273",
        "understanding-deep-learning-p274",
        "understanding-deep-learning-p275"
      ]
    },
    {
      "scope_id": "figure-trial/generative-deep-learning",
      "required_units": [
        "generative-deep-learning-p0",
        "generative-deep-learning-p1",
        "generative-deep-learning-p2",
        "generative-deep-learning-p3",
        "generative-deep-learning-p4",
        "generative-deep-learning-p5",
        "generative-deep-learning-p6",
        "generative-deep-learning-p7",
        "generative-deep-learning-p8",
        "generative-deep-learning-p9",
        "generative-deep-learning-p10",
        "generative-deep-learning-p11",
        "generative-deep-learning-p12",
        "generative-deep-learning-p13",
        "generative-deep-learning-p14",
        "generative-deep-learning-p15",
        "generative-deep-learning-p16",
        "generative-deep-learning-p17",
        "generative-deep-learning-p18",
        "generative-deep-learning-p19",
        "generative-deep-learning-p20",
        "generative-deep-learning-p21",
        "generative-deep-learning-p22",
        "generative-deep-learning-p23",
        "generative-deep-learning-p24",
        "generative-deep-learning-p25",
        "generative-deep-learning-p26",
        "generative-deep-learning-p27",
        "generative-deep-learning-p28",
        "generative-deep-learning-p29",
        "generative-deep-learning-p30",
        "generative-deep-learning-p31",
        "generative-deep-learning-p32",
        "generative-deep-learning-p33",
        "generative-deep-learning-p34",
        "generative-deep-learning-p35",
        "generative-deep-learning-p36",
        "generative-deep-learning-p37",
        "generative-deep-learning-p38",
        "generative-deep-learning-p39",
        "generative-deep-learning-p40",
        "generative-deep-learning-p41",
        "generative-deep-learning-p42",
        "generative-deep-learning-p43",
        "generative-deep-learning-p44",
        "generative-deep-learning-p45",
        "generative-deep-learning-p46",
        "generative-deep-learning-p47",
        "generative-deep-learning-p48",
        "generative-deep-learning-p49",
        "generative-deep-learning-p50",
        "generative-deep-learning-p51",
        "generative-deep-learning-p52",
        "generative-deep-learning-p53",
        "generative-deep-learning-p54",
        "generative-deep-learning-p55",
        "generative-deep-learning-p56",
        "generative-deep-learning-p57",
        "generative-deep-learning-p58",
        "generative-deep-learning-p59",
        "generative-deep-learning-p60",
        "generative-deep-learning-p61",
        "generative-deep-learning-p62",
        "generative-deep-learning-p63",
        "generative-deep-learning-p64",
        "generative-deep-learning-p65",
        "generative-deep-learning-p66",
        "generative-deep-learning-p67",
        "generative-deep-learning-p68",
        "generative-deep-learning-p69",
        "generative-deep-learning-p70",
        "generative-deep-learning-p71",
        "generative-deep-learning-p72",
        "generative-deep-learning-p73",
        "generative-deep-learning-p74",
        "generative-deep-learning-p75",
        "generative-deep-learning-p76",
        "generative-deep-learning-p77",
        "generative-deep-learning-p78",
        "generative-deep-learning-p79",
        "generative-deep-learning-p80",
        "generative-deep-learning-p81",
        "generative-deep-learning-p82",
        "generative-deep-learning-p83",
        "generative-deep-learning-p84",
        "generative-deep-learning-p85",
        "generative-deep-learning-p86",
        "generative-deep-learning-p87",
        "generative-deep-learning-p88",
        "generative-deep-learning-p89",
        "generative-deep-learning-p90",
        "generative-deep-learning-p91",
        "generative-deep-learning-p92",
        "generative-deep-learning-p93",
        "generative-deep-learning-p94",
        "generative-deep-learning-p95",
        "generative-deep-learning-p96",
        "generative-deep-learning-p97",
        "generative-deep-learning-p98",
        "generative-deep-learning-p99",
        "generative-deep-learning-p100",
        "generative-deep-learning-p101",
        "generative-deep-learning-p102",
        "generative-deep-learning-p103",
        "generative-deep-learning-p104",
        "generative-deep-learning-p105",
        "generative-deep-learning-p106",
        "generative-deep-learning-p107",
        "generative-deep-learning-p108",
        "generative-deep-learning-p109",
        "generative-deep-learning-p110",
        "generative-deep-learning-p111",
        "generative-deep-learning-p112",
        "generative-deep-learning-p113",
        "generative-deep-learning-p114",
        "generative-deep-learning-p115",
        "generative-deep-learning-p116",
        "generative-deep-learning-p117",
        "generative-deep-learning-p118",
        "generative-deep-learning-p119",
        "generative-deep-learning-p120",
        "generative-deep-learning-p121",
        "generative-deep-learning-p122",
        "generative-deep-learning-p123",
        "generative-deep-learning-p124",
        "generative-deep-learning-p125",
        "generative-deep-learning-p126",
        "generative-deep-learning-p127",
        "generative-deep-learning-p128",
        "generative-deep-learning-p129",
        "generative-deep-learning-p130",
        "generative-deep-learning-p131",
        "generative-deep-learning-p132",
        "generative-deep-learning-p133",
        "generative-deep-learning-p134",
        "generative-deep-learning-p135",
        "generative-deep-learning-p136",
        "generative-deep-learning-p137",
        "generative-deep-learning-p138",
        "generative-deep-learning-p139",
        "generative-deep-learning-p140",
        "generative-deep-learning-p141",
        "generative-deep-learning-p142",
        "generative-deep-learning-p143",
        "generative-deep-learning-p144",
        "generative-deep-learning-p145",
        "generative-deep-learning-p146",
        "generative-deep-learning-p147",
        "generative-deep-learning-p148",
        "generative-deep-learning-p149",
        "generative-deep-learning-p150",
        "generative-deep-learning-p151",
        "generative-deep-learning-p152",
        "generative-deep-learning-p153",
        "generative-deep-learning-p154",
        "generative-deep-learning-p155",
        "generative-deep-learning-p156",
        "generative-deep-learning-p157",
        "generative-deep-learning-p158",
        "generative-deep-learning-p159",
        "generative-deep-learning-p160",
        "generative-deep-learning-p161",
        "generative-deep-learning-p162",
        "generative-deep-learning-p163",
        "generative-deep-learning-p164",
        "generative-deep-learning-p165",
        "generative-deep-learning-p166",
        "generative-deep-learning-p167",
        "generative-deep-learning-p168",
        "generative-deep-learning-p169",
        "generative-deep-learning-p170",
        "generative-deep-learning-p171",
        "generative-deep-learning-p172",
        "generative-deep-learning-p173",
        "generative-deep-learning-p174",
        "generative-deep-learning-p175",
        "generative-deep-learning-p176",
        "generative-deep-learning-p177",
        "generative-deep-learning-p178",
        "generative-deep-learning-p179",
        "generative-deep-learning-p180",
        "generative-deep-learning-p181"
      ]
    },
    {
      "scope_id": "figure-trial/strengthening-deep-neural-networks",
      "required_units": [
        "strengthening-deep-neural-networks-p0",
        "strengthening-deep-neural-networks-p1",
        "strengthening-deep-neural-networks-p2",
        "strengthening-deep-neural-networks-p3",
        "strengthening-deep-neural-networks-p4",
        "strengthening-deep-neural-networks-p5",
        "strengthening-deep-neural-networks-p6",
        "strengthening-deep-neural-networks-p7",
        "strengthening-deep-neural-networks-p8",
        "strengthening-deep-neural-networks-p9",
        "strengthening-deep-neural-networks-p10",
        "strengthening-deep-neural-networks-p11",
        "strengthening-deep-neural-networks-p12",
        "strengthening-deep-neural-networks-p13",
        "strengthening-deep-neural-networks-p14",
        "strengthening-deep-neural-networks-p15",
        "strengthening-deep-neural-networks-p16",
        "strengthening-deep-neural-networks-p17",
        "strengthening-deep-neural-networks-p18",
        "strengthening-deep-neural-networks-p19",
        "strengthening-deep-neural-networks-p20",
        "strengthening-deep-neural-networks-p21",
        "strengthening-deep-neural-networks-p22",
        "strengthening-deep-neural-networks-p23",
        "strengthening-deep-neural-networks-p24",
        "strengthening-deep-neural-networks-p25",
        "strengthening-deep-neural-networks-p26",
        "strengthening-deep-neural-networks-p27",
        "strengthening-deep-neural-networks-p28",
        "strengthening-deep-neural-networks-p29",
        "strengthening-deep-neural-networks-p30",
        "strengthening-deep-neural-networks-p31",
        "strengthening-deep-neural-networks-p32",
        "strengthening-deep-neural-networks-p33",
        "strengthening-deep-neural-networks-p34",
        "strengthening-deep-neural-networks-p35",
        "strengthening-deep-neural-networks-p36",
        "strengthening-deep-neural-networks-p37",
        "strengthening-deep-neural-networks-p38",
        "strengthening-deep-neural-networks-p39",
        "strengthening-deep-neural-networks-p40",
        "strengthening-deep-neural-networks-p41",
        "strengthening-deep-neural-networks-p42",
        "strengthening-deep-neural-networks-p43",
        "strengthening-deep-neural-networks-p44",
        "strengthening-deep-neural-networks-p45",
        "strengthening-deep-neural-networks-p46",
        "strengthening-deep-neural-networks-p47",
        "strengthening-deep-neural-networks-p48",
        "strengthening-deep-neural-networks-p49",
        "strengthening-deep-neural-networks-p50",
        "strengthening-deep-neural-networks-p51",
        "strengthening-deep-neural-networks-p52",
        "strengthening-deep-neural-networks-p53",
        "strengthening-deep-neural-networks-p54",
        "strengthening-deep-neural-networks-p55",
        "strengthening-deep-neural-networks-p56",
        "strengthening-deep-neural-networks-p57",
        "strengthening-deep-neural-networks-p58",
        "strengthening-deep-neural-networks-p59",
        "strengthening-deep-neural-networks-p60",
        "strengthening-deep-neural-networks-p61",
        "strengthening-deep-neural-networks-p62",
        "strengthening-deep-neural-networks-p63",
        "strengthening-deep-neural-networks-p64",
        "strengthening-deep-neural-networks-p65",
        "strengthening-deep-neural-networks-p66",
        "strengthening-deep-neural-networks-p67",
        "strengthening-deep-neural-networks-p68",
        "strengthening-deep-neural-networks-p69",
        "strengthening-deep-neural-networks-p70",
        "strengthening-deep-neural-networks-p71",
        "strengthening-deep-neural-networks-p72",
        "strengthening-deep-neural-networks-p73",
        "strengthening-deep-neural-networks-p74",
        "strengthening-deep-neural-networks-p75",
        "strengthening-deep-neural-networks-p76",
        "strengthening-deep-neural-networks-p77",
        "strengthening-deep-neural-networks-p78",
        "strengthening-deep-neural-networks-p79",
        "strengthening-deep-neural-networks-p80",
        "strengthening-deep-neural-networks-p81",
        "strengthening-deep-neural-networks-p82",
        "strengthening-deep-neural-networks-p83",
        "strengthening-deep-neural-networks-p84",
        "strengthening-deep-neural-networks-p85",
        "strengthening-deep-neural-networks-p86",
        "strengthening-deep-neural-networks-p87",
        "strengthening-deep-neural-networks-p88",
        "strengthening-deep-neural-networks-p89",
        "strengthening-deep-neural-networks-p90",
        "strengthening-deep-neural-networks-p91",
        "strengthening-deep-neural-networks-p92",
        "strengthening-deep-neural-networks-p93",
        "strengthening-deep-neural-networks-p94",
        "strengthening-deep-neural-networks-p95",
        "strengthening-deep-neural-networks-p96",
        "strengthening-deep-neural-networks-p97",
        "strengthening-deep-neural-networks-p98",
        "strengthening-deep-neural-networks-p99",
        "strengthening-deep-neural-networks-p100",
        "strengthening-deep-neural-networks-p101",
        "strengthening-deep-neural-networks-p102",
        "strengthening-deep-neural-networks-p103",
        "strengthening-deep-neural-networks-p104",
        "strengthening-deep-neural-networks-p105",
        "strengthening-deep-neural-networks-p106",
        "strengthening-deep-neural-networks-p107",
        "strengthening-deep-neural-networks-p108",
        "strengthening-deep-neural-networks-p109",
        "strengthening-deep-neural-networks-p110",
        "strengthening-deep-neural-networks-p111",
        "strengthening-deep-neural-networks-p112",
        "strengthening-deep-neural-networks-p113",
        "strengthening-deep-neural-networks-p114",
        "strengthening-deep-neural-networks-p115",
        "strengthening-deep-neural-networks-p116",
        "strengthening-deep-neural-networks-p117",
        "strengthening-deep-neural-networks-p118",
        "strengthening-deep-neural-networks-p119",
        "strengthening-deep-neural-networks-p120"
      ]
    }
  ],
  "requirements": [],
  "transport_bound_review": {
    "reviewer": "coordinator on Huy's delegation (2026-10-31)",
    "profile_sha256": "c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b",
    "evidence_record": "research/FP/units/P6q-dispatch-checks.json sha256:4c935b5b3534d37ed8d310cf2886e9408e68e25ca273b2118ffc6b1f09ba7051",
    "invocation_bound_verified": true,
    "per_unit_input_bound_verified": true,
    "max_dispatches_per_invocation": 2,
    "single_request_bound_verified": false,
    "historical_subscription_attestation": "research/FP/units/P6m-live-attestation.json sha256:969cb92763acdee19ca6a064543a1117e78b15e878f4d4b0e5d27cb7f460e175",
    "basis": "Unchanged v5 prompt/transport/accounting; recorded P6q bounds plus recomputed admissions for every full-scope original. Output safety patch pinned separately in scope.py."
  },
  "notes": {
    "curator_input": {
      "path": "/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1/research/FP/answer-benefit/curation/source-curator.json",
      "sha256": "f2616be711c69e3e370f9df05d650cfd7400de3e8018fcaa2f49b6b872c95733"
    },
    "source_checks": [
      {
        "path": "/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1/research/FP/answer-benefit/curation/source-check-round0.json",
        "sha256": "9a394190489b09a0b19ed0efaa252ae5d7cbd5b1e76eaf052019b9fc3da545e4"
      },
      {
        "path": "/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1/research/FP/answer-benefit/curation/source-check-round1.json",
        "sha256": "f4da9a8670a0aec2b90ed4f281ed93813ec8a9fecb5ff6e493565185e36695f8"
      },
      {
        "path": "/Users/GaryT/Documents/Work/tools/knowledge-base-wt/AB1/research/FP/answer-benefit/curation/source-check.json",
        "sha256": "9a394190489b09a0b19ed0efaa252ae5d7cbd5b1e76eaf052019b9fc3da545e4"
      }
    ],
    "mapping": "The 14 works and 48 primary section IDs retain curator order. Each primary parent is immediately followed by its explicitly listed continuation parents, in curator order: 48 sections become 52 extraction parents. The first 48 subscopes preserve the 48 study units and their bounds; no neighbouring parent was inferred.",
    "claim_bounds": "All selected parents are read in full. Leading overlap from preceding sections and trailing openings of subsequent sections are outside the study unit claims, as defined by curator context_note and scope_bound. Parent granularity does not expand those claims; semantic review must honor the section bounds.",
    "trials": "The three books explicitly named in the P6i instruction replace the stale d2l-en/lbdl candidates in the old P6-scope.md. Exact revisions are checked against registry, revision manifests and the read-only catalog. All frozen parents, in ordered_membership order, are selected for each trial book, in the requested book order.",
    "limitations": "Books only. Exactness means frozen derived indexed text, not an original-edition/page or complete multimodal archive. Per-unit omissions preserve catalog gaps; missing modalities are unavailable, not evidence of absence. Parse, extraction and semantic review remain pending.",
    "requirements": "Empty: no source-grounded topic/predicate requirement set was supplied. This scope does not invent C078 labels, study questions or requirement claims.",
    "counts": {
      "answer_benefit_works": 14,
      "answer_benefit_sections": 48,
      "answer_benefit_parents": 52,
      "figure_trial_books": 3,
      "figure_trial_parents": 579,
      "extraction_parents": 631
    },
    "transport_v2": "Gary decision 2026-10-20: two requests per invocation, 2,128,000 reservation, canonical UTF-8 byte admission; unchanged ordered source/unit membership."
  },
  "profile_file": "profile-v5.json",
  "approved_token_cap": 6141862,
  "selection_notes": [
    "Full rebuild: original raw extractions and graph were lost after the ignored unit worktree was removed.",
    "Exactly the ordered P6-selection-v3 sources, revisions, units, subscopes and requirements; one v5 run, no retry provenance."
  ],
  "rebuild": {
    "original_selection_sha256": "fc6b06d846f61e8a3cfda825844bcf56a4ee49a643a4342e2d5898846593cbb1",
    "original_scope_sha256": "bac9e15b66bb6500be3e8806657c619118dae720cd552741b383628aaef8fecf",
    "reason": "The original data was lost when the git-ignored unit worktree was removed."
  },
  "schema_version": "fp-graph-scope/v1",
  "status": "frozen-for-approval",
  "pending": [],
  "profile_sha256": "c374ca2bbbb267cf8c8064d1f205c1ea5a054d3053b99355469db0fca260c52b",
  "calibration_sha256": "d8bcce02db0122b27b92421f1542c674deac0a6c9f7da7af484daaa984e8d813",
  "input_admissions": {
    "hands-on-large-language-models-p59": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11422,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61422,
      "input_limit": 1000000,
      "admitted": true
    },
    "hands-on-large-language-models-p87": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7255,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57255,
      "input_limit": 1000000,
      "admitted": true
    },
    "hands-on-large-language-models-p91": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7300,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57300,
      "input_limit": 1000000,
      "admitted": true
    },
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
    "natural-language-processing-transformers-p170": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8234,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58234,
      "input_limit": 1000000,
      "admitted": true
    },
    "transformers-in-action-p26": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11964,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61964,
      "input_limit": 1000000,
      "admitted": true
    },
    "transformers-in-action-p69": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7732,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57732,
      "input_limit": 1000000,
      "admitted": true
    },
    "transformers-in-action-p104": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10022,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60022,
      "input_limit": 1000000,
      "admitted": true
    },
    "build-reasoning-model-p38": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9906,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59906,
      "input_limit": 1000000,
      "admitted": true
    },
    "build-reasoning-model-p65": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9094,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59094,
      "input_limit": 1000000,
      "admitted": true
    },
    "build-reasoning-model-p106": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10805,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60805,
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
    "domain-specific-small-language-models-p109": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8232,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58232,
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
    "hands-on-rag-production-p48": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11907,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61907,
      "input_limit": 1000000,
      "admitted": true
    },
    "hands-on-rag-production-p80": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9390,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59390,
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
    "ai-powered-search-p48": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7537,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57537,
      "input_limit": 1000000,
      "admitted": true
    },
    "ai-powered-search-p103": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9015,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59015,
      "input_limit": 1000000,
      "admitted": true
    },
    "ai-powered-search-p155": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7417,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57417,
      "input_limit": 1000000,
      "admitted": true
    },
    "ai-powered-search-p227": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10224,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60224,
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
    "designing-llm-applications-p104": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7398,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57398,
      "input_limit": 1000000,
      "admitted": true
    },
    "designing-llm-applications-p183": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8718,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58718,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-ai-in-action-p37": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8625,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58625,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-ai-in-action-p111": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9055,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59055,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-ai-in-action-p150": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8797,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58797,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-ai-in-action-p216": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11898,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61898,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p33": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9534,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59534,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p84": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9063,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59063,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p85": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5365,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55365,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p135": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9399,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59399,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-applications-ai-agents-p166": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11479,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61479,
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
    "illustrated-guide-ai-agents-p36": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7627,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57627,
      "input_limit": 1000000,
      "admitted": true
    },
    "illustrated-guide-ai-agents-p84": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10293,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60293,
      "input_limit": 1000000,
      "admitted": true
    },
    "illustrated-guide-ai-agents-p134": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11588,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61588,
      "input_limit": 1000000,
      "admitted": true
    },
    "llms-in-production-p56": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8534,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58534,
      "input_limit": 1000000,
      "admitted": true
    },
    "llms-in-production-p113": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9850,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59850,
      "input_limit": 1000000,
      "admitted": true
    },
    "llms-in-production-p159": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8510,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58510,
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
    "building-reliable-ai-systems-p32": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10372,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60372,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-reliable-ai-systems-p94": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10500,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60500,
      "input_limit": 1000000,
      "admitted": true
    },
    "building-reliable-ai-systems-p164": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11130,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61130,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p0": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9667,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59667,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p1": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9174,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59174,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p2": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3148,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53148,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p3": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11184,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61184,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p4": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7422,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57422,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p5": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11977,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61977,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p6": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5403,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55403,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p7": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9051,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59051,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p8": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7010,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57010,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p9": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10182,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60182,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p10": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5366,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55366,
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
    "understanding-deep-learning-p13": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10150,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60150,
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
    "understanding-deep-learning-p16": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7415,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57415,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p17": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6179,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56179,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p18": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7758,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57758,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p19": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9846,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59846,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p20": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6579,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56579,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p21": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9598,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59598,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p22": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8551,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58551,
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
    "understanding-deep-learning-p25": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10480,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60480,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p26": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7222,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57222,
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
    "understanding-deep-learning-p29": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8345,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58345,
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
    "understanding-deep-learning-p31": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7023,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57023,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p32": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8040,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58040,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p33": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5167,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55167,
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
    "understanding-deep-learning-p35": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10538,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60538,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p36": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3150,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53150,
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
    "understanding-deep-learning-p41": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8537,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58537,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p42": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3447,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53447,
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
    "understanding-deep-learning-p45": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5657,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55657,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p46": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10857,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60857,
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
    "understanding-deep-learning-p48": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5483,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55483,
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
    "understanding-deep-learning-p52": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7019,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57019,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p53": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3510,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53510,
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
    "understanding-deep-learning-p57": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6400,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56400,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p58": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9249,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59249,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p59": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6112,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56112,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p60": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10136,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60136,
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
    "understanding-deep-learning-p62": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5166,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55166,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p63": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5716,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55716,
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
    "understanding-deep-learning-p66": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5153,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55153,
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
    "understanding-deep-learning-p69": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10802,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60802,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p70": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11559,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61559,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p71": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9574,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59574,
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
    "understanding-deep-learning-p73": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6357,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56357,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p74": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8197,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58197,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p75": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8083,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58083,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p76": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6373,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56373,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p77": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7309,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57309,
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
    "understanding-deep-learning-p79": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10871,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60871,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p80": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6527,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56527,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p81": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8597,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58597,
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
    "understanding-deep-learning-p84": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7583,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57583,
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
    "understanding-deep-learning-p86": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11312,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61312,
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
    "understanding-deep-learning-p89": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9759,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59759,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p90": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11858,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61858,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p91": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10228,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60228,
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
    "understanding-deep-learning-p93": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3384,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53384,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p94": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8836,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58836,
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
    "understanding-deep-learning-p96": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11309,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61309,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p97": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10177,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60177,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p98": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5289,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55289,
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
    "understanding-deep-learning-p100": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5840,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55840,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p101": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8179,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58179,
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
    "understanding-deep-learning-p105": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6568,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56568,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p106": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4920,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54920,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p107": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5138,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55138,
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
    "understanding-deep-learning-p112": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7233,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57233,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p113": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8067,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58067,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p114": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7956,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57956,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p115": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6242,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56242,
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
    "understanding-deep-learning-p119": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10866,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60866,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p120": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5750,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55750,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p121": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4997,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54997,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p122": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9979,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59979,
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
    "understanding-deep-learning-p124": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6504,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56504,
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
    "understanding-deep-learning-p127": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7777,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57777,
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
    "understanding-deep-learning-p131": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8540,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58540,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p132": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3167,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53167,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p133": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8154,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58154,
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
    "understanding-deep-learning-p138": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7262,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57262,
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
    "understanding-deep-learning-p140": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3934,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53934,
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
    "understanding-deep-learning-p143": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7998,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57998,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p144": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10402,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60402,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p145": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8317,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58317,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p146": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7426,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57426,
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
    "understanding-deep-learning-p148": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9128,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59128,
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
    "understanding-deep-learning-p151": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8300,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58300,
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
    "understanding-deep-learning-p153": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7793,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57793,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p154": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8001,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58001,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p155": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9230,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59230,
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
    "understanding-deep-learning-p157": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8457,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58457,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p158": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7514,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57514,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p159": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10081,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60081,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p160": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4836,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54836,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p161": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9908,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59908,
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
    "understanding-deep-learning-p163": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7563,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57563,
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
    "understanding-deep-learning-p168": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9290,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59290,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p169": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5574,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55574,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p170": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7840,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57840,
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
    "understanding-deep-learning-p172": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8095,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58095,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p173": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7880,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57880,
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
    "understanding-deep-learning-p176": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7568,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57568,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p177": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10145,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60145,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p178": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4845,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54845,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p179": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3158,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53158,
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
    "understanding-deep-learning-p181": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4967,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54967,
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
    "understanding-deep-learning-p183": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6521,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56521,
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
    "understanding-deep-learning-p186": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10444,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60444,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p187": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8130,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58130,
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
    "understanding-deep-learning-p191": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11133,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61133,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p192": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8122,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58122,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p193": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11032,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61032,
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
    "understanding-deep-learning-p195": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5389,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55389,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p196": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9405,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59405,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p197": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9260,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59260,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p198": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11291,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61291,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p199": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5005,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55005,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p200": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8748,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58748,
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
    "understanding-deep-learning-p203": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6570,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56570,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p204": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8266,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58266,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p205": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3160,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53160,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p206": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11584,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61584,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p207": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10058,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60058,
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
    "understanding-deep-learning-p209": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8695,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58695,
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
    "understanding-deep-learning-p212": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6710,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56710,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p213": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6754,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56754,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p214": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6727,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56727,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p215": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10316,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60316,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p216": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9658,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59658,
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
    "understanding-deep-learning-p218": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9714,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59714,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p219": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6970,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56970,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p220": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5105,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55105,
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
    "understanding-deep-learning-p223": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5039,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55039,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p224": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8905,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58905,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p225": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8801,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58801,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p226": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6638,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56638,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p227": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7857,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57857,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p228": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7794,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57794,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p229": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7837,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57837,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p230": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7680,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57680,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p231": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7873,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57873,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p232": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7931,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57931,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p233": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7981,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57981,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p234": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7712,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57712,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p235": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7761,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57761,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p236": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7810,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57810,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p237": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7824,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57824,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p238": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8112,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58112,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p239": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7694,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57694,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p240": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7816,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57816,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p241": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7838,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57838,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p242": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7864,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57864,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p243": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7776,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57776,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p244": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7724,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57724,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p245": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7917,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57917,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p246": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7825,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57825,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p247": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7800,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57800,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p248": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7863,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57863,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p249": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7758,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57758,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p250": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7829,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57829,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p251": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7828,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57828,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p252": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7695,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57695,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p253": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7775,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57775,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p254": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7822,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57822,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p255": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7861,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57861,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p256": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7732,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57732,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p257": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7900,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57900,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p258": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7763,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57763,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p259": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7755,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57755,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p260": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8028,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58028,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p261": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7815,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57815,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p262": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7798,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57798,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p263": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7925,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57925,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p264": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7901,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57901,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p265": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7708,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57708,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p266": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7773,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57773,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p267": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7868,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57868,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p268": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7919,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57919,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p269": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7838,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57838,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p270": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7672,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57672,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p271": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7952,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57952,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p272": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7829,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57829,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p273": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7769,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57769,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p274": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7735,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57735,
      "input_limit": 1000000,
      "admitted": true
    },
    "understanding-deep-learning-p275": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5014,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55014,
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
    "generative-deep-learning-p1": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3462,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53462,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p2": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5105,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55105,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p3": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7141,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57141,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p4": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6208,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56208,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p5": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8566,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58566,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p6": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8060,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58060,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p7": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8968,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58968,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p8": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4791,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54791,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p9": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8137,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58137,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p10": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8393,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58393,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p11": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5654,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55654,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p12": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5244,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55244,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p13": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8950,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58950,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p14": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7513,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57513,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p15": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5321,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55321,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p16": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3309,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53309,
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
    "generative-deep-learning-p18": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5148,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55148,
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
    "generative-deep-learning-p20": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3364,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53364,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p21": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6147,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56147,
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
    "generative-deep-learning-p23": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6881,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56881,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p24": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5311,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55311,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p25": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6639,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56639,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p26": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3755,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53755,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p27": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10296,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60296,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p28": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10984,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60984,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p29": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5157,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55157,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p30": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9252,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59252,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p31": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5094,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55094,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p32": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3491,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53491,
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
    "generative-deep-learning-p35": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3446,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53446,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p36": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5687,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55687,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p37": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7064,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57064,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p38": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5618,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55618,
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
    "generative-deep-learning-p40": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57517,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p41": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3353,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53353,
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
    "generative-deep-learning-p43": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5832,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55832,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p44": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5701,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55701,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p45": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4555,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54555,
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
    "generative-deep-learning-p47": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5149,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55149,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p48": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4186,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54186,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p49": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5351,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55351,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p50": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4776,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54776,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p51": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5833,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55833,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p52": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3392,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53392,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p53": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5728,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55728,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p54": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5620,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55620,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p55": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5041,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55041,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p56": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6537,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56537,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p57": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9712,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59712,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p58": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10360,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60360,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p59": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3346,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53346,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p60": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5076,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55076,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p61": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4774,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54774,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p62": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3238,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53238,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p63": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4696,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54696,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p64": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3440,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53440,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p65": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3461,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53461,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p66": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7155,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57155,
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
    "generative-deep-learning-p69": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5185,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55185,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p70": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5011,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55011,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p71": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3370,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53370,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p72": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10533,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60533,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p73": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5902,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55902,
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
    "generative-deep-learning-p76": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5660,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55660,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p77": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7620,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57620,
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
    "generative-deep-learning-p79": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3311,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53311,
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
    "generative-deep-learning-p82": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7437,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57437,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p83": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7239,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57239,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p84": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6407,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56407,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p85": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6568,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56568,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p86": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5264,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55264,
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
    "generative-deep-learning-p90": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7284,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57284,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p91": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10503,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60503,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p92": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3293,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53293,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p93": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4977,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54977,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p94": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4405,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54405,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p95": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5584,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55584,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p96": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5398,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55398,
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
    "generative-deep-learning-p98": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6007,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56007,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p99": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3572,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53572,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p100": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8542,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58542,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p101": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4614,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54614,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p102": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3407,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53407,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p103": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5412,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55412,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p104": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5462,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55462,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p105": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7730,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57730,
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
    "generative-deep-learning-p107": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3418,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53418,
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
    "generative-deep-learning-p109": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5253,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55253,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p110": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3434,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53434,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p111": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7328,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57328,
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
    "generative-deep-learning-p113": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5111,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55111,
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
    "generative-deep-learning-p119": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3452,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53452,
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
    "generative-deep-learning-p121": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4248,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54248,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p122": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7047,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57047,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p123": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9997,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59997,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p124": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8711,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58711,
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
    "generative-deep-learning-p126": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3337,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53337,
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
    "generative-deep-learning-p128": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7318,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57318,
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
    "generative-deep-learning-p130": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6485,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56485,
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
    "generative-deep-learning-p132": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7427,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57427,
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
    "generative-deep-learning-p136": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5390,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55390,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p137": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5767,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55767,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p138": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6727,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56727,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p139": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3966,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53966,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p140": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4535,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54535,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p141": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3240,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53240,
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
    "generative-deep-learning-p144": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3477,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53477,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p145": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9246,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59246,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p146": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3794,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53794,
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
    "generative-deep-learning-p148": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5375,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55375,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p149": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5729,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55729,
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
    "generative-deep-learning-p151": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4855,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54855,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p152": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3335,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53335,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p153": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6201,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56201,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p154": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6660,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56660,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p155": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3879,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53879,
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
    "generative-deep-learning-p157": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5444,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55444,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p158": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4427,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54427,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p159": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6109,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56109,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p160": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5336,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55336,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p161": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5258,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55258,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p162": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4058,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54058,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p163": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3565,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53565,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p164": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5486,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55486,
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
    "generative-deep-learning-p167": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7128,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57128,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p168": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3319,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53319,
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
    "generative-deep-learning-p170": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3242,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53242,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p171": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5953,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55953,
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
    "generative-deep-learning-p173": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3501,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53501,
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
    "generative-deep-learning-p175": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5405,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55405,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p176": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5336,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55336,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p177": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8614,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58614,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p178": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3386,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53386,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p179": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4851,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54851,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p180": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4650,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54650,
      "input_limit": 1000000,
      "admitted": true
    },
    "generative-deep-learning-p181": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9690,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59690,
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
    "strengthening-deep-neural-networks-p1": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3407,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53407,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p2": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7213,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57213,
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
    "strengthening-deep-neural-networks-p5": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7383,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57383,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p6": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6344,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56344,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p7": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5356,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55356,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p8": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4805,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54805,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p9": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8158,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58158,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p10": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3506,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53506,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p11": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58517,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p12": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5180,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55180,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p13": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6577,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56577,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p14": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5360,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55360,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p15": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6310,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56310,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p16": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3288,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53288,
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
    "strengthening-deep-neural-networks-p18": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6744,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56744,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p19": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3468,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53468,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p20": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8015,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58015,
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
    "strengthening-deep-neural-networks-p23": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5106,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55106,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p24": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9874,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59874,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p25": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10311,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60311,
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
    "strengthening-deep-neural-networks-p27": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9741,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59741,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p28": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9233,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59233,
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
    "strengthening-deep-neural-networks-p30": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3345,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53345,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p31": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8544,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58544,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p32": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4452,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54452,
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
    "strengthening-deep-neural-networks-p35": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5998,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55998,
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
    "strengthening-deep-neural-networks-p37": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6981,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56981,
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
    "strengthening-deep-neural-networks-p39": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5043,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55043,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p40": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3367,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53367,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p41": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3404,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53404,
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
    "strengthening-deep-neural-networks-p44": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10497,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60497,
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
    "strengthening-deep-neural-networks-p47": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10517,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60517,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p48": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9143,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59143,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p49": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4780,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54780,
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
    "strengthening-deep-neural-networks-p51": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8793,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58793,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p52": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5256,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55256,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p53": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3391,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53391,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p54": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10096,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60096,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p55": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8748,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58748,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p56": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8095,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58095,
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
    "strengthening-deep-neural-networks-p58": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3374,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53374,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p59": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9100,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59100,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p60": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10152,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60152,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p61": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5336,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55336,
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
    "strengthening-deep-neural-networks-p63": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 9417,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 59417,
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
    "strengthening-deep-neural-networks-p65": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6987,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56987,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p66": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7617,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57617,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p67": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3413,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53413,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p68": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11056,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61056,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p69": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6412,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56412,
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
    "strengthening-deep-neural-networks-p71": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6284,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56284,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p72": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4731,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54731,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p73": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3326,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53326,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p74": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5821,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55821,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p75": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6086,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56086,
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
    "strengthening-deep-neural-networks-p78": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4754,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54754,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p79": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10541,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60541,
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
    "strengthening-deep-neural-networks-p81": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5750,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55750,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p82": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6093,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56093,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p83": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7999,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57999,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p84": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 12085,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 62085,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p85": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5212,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55212,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p86": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3276,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53276,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p87": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4920,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54920,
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
    "strengthening-deep-neural-networks-p90": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4466,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54466,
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
    "strengthening-deep-neural-networks-p92": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3531,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53531,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p93": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11870,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61870,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p94": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6186,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56186,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p95": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6301,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56301,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p96": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 11636,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 61636,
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
    "strengthening-deep-neural-networks-p98": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5738,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55738,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p99": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4780,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54780,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p100": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5540,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55540,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p101": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7635,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57635,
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
    "strengthening-deep-neural-networks-p104": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 6015,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 56015,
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
    "strengthening-deep-neural-networks-p106": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 10259,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 60259,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p107": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8167,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58167,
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
    "strengthening-deep-neural-networks-p111": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 8783,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 58783,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p112": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3481,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53481,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p113": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5519,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55519,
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
    "strengthening-deep-neural-networks-p115": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 3527,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 53527,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p116": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 7170,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 57170,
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
    },
    "strengthening-deep-neural-networks-p119": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 4290,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 54290,
      "input_limit": 1000000,
      "admitted": true
    },
    "strengthening-deep-neural-networks-p120": {
      "instrument": "canonical UTF-8 bytes plus pinned CLI overhead allowance/v2",
      "controlled_input_bytes": 5322,
      "cli_overhead_allowance_bytes": 50000,
      "input_upper_bound": 55322,
      "input_limit": 1000000,
      "admitted": true
    }
  },
  "budget": {
    "estimated_tokens_in": 2230728,
    "estimated_tokens_out": 1831562,
    "recommendation": 5330032,
    "formula": "ceil(1.25 * sum(unit_source_tokens * medium_provider_tokens / medium_source_tokens)) + per_invocation_reserve",
    "per_unit_reservation_min": 234296,
    "per_unit_reservation_max": 252170,
    "approved_total_cap": 6141862,
    "reservation_policy": "2 x (unit admitted input byte-token upper bound + 64,000); drawn from the approved total, never added to it"
  },
  "token_cap": 6141862
}
```
