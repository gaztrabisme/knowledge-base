# P5F deep-learning figure-search trial

Status: protocol fixed before any P5F figure extraction, embedding or retrieval.
Question/label packet is pending Fable authorship and Astra verification. This file
is not an approval and no trial may run until Gary approves the final frozen packet.

## Subject and sources

Deep learning. Use these exact frozen catalog identities; original asset SHA-256
revisions are separately recorded in `P5F/originals.json` before authoring.

| Source ID | Catalog revision |
|---|---|
| book:understanding-deep-learning | sha256:0576f47fcf8cf4feb755655a459c19e92671b4062c63852d3be38037532b26e1 |
| book:generative-deep-learning | sha256:3e6cb06f5709721f30ebae3a00a1bb0f179e2588923cd73d474a80b67b842a26 |
| book:strengthening-deep-neural-networks | sha256:5e3304d6c08fc20396c81dfde9c9768afa90650cde2b2022403b0e8ff7f52e30 |

## Frozen authoring and review

Fable 5.1 (`claude -p --model claude-fable-5-1`) writes 24 fresh, visually
dependent questions and gold answers from the originals only, with 8 per book.
Each label identifies physical (1-based) PDF pages, visible figure numbers,
required visual observations, answer facts and supporting source spans. Do not
consult M2's 24 queries or any retrieval output. Astra (`codex exec -m gpt-6-astra`)
checks every label against the original pages. One reconciliation round is allowed.
Any unresolved label is retained and scores 0 for both arms. Hash questions, labels,
reviews and protocol together; Gary approves that exact packet hash.

## Arms and scoring

The coordinator runs both arms against one frozen collection/snapshot in a booked
GPU window. Control: matched Gemma text search with preserved page/figure access
from text hits (C118). Treatment: the same text/page tools plus explicitly invoked,
separate Gemma figure search. Same answer model, prompts, question order, maximum
10 text hits, 10 image hits (treatment only), 10 preserved pages, 12 image reads and
60 seconds per question; record all calls, snapshots and budget exhaustion.
Render preserved pages and composite figure crops at 2 pixels per PDF point;
raster figures retain their decoded native pixel dimensions. Account for tool
latency and image decoding inside the same elapsed-time allowance in both arms.

Remove arm/tool names, randomize answer IDs with a recorded seed and keep the key
from the reviewers. Fable and Astra each score all answers blind: 1 only for a
correct answer whose required visual facts are supported by valid original-page
and figure citations; otherwise 0. One reconciliation round; remaining disagreement
scores 0. No post-result question replacement, relabelling or threshold changes.

## Pass rule (fixed before results)

Treatment must have at least 20/24 correct, source-supported answers, strictly more
correct answers than the matched control, and zero invalid locators. Report paired
counts (wins/losses/ties) and uncertainty; this is a one-subject decision and does
not authorize ordinary visual ranking. Report M2-style exact figure access@10,
answer-page hits@10 and invalid-locator count alongside answer benefit. M2's 24
published queries are a separately named sanity set, never part of the 24 trial
questions. Missing runs, reviews, approval or packet hashes are PENDING, never PASS.

Uncertainty method: calculate the mean treatment-minus-control score within each
book, resample the three whole books with replacement 10,000 times using NumPy
default_rng seed 20261015, and report the 2.5th/97.5th percentile interval of the
mean paired difference. The interval is descriptive under this one-subject pass
rule and is not a claim that expanded ranking meets C118's proposed positive-lower-
bound criterion. Gary approves the proposed protocol and pass rule at packet freeze.

## Coordinator handoff

Pending: fresh questions/labels, every-label Astra check, reconciliation, frozen
packet fingerprint and Gary approval. GPU collection build and both blind arm runs
are coordinator-owned. Preserve raw responses, calls, anonymous scores, reveal key,
reconciliation and result hashes. The representation checker must recompute scores
from those artifacts rather than trust an asserted `pass` field.
