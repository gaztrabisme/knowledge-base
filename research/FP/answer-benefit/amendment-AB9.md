# AB9 generation and session amendment

Settled by the coordinator on Huy's delegation, 2026-10-31. Append this wording
to PLAN.md before the coordinator approves and registers the final freeze.

The answer model remains Swift 1.5 IQ3_S (Qwen). Sampling is supplied by a
separate engine config `engine-ab12.json`, identical to the normal config except
for `sampling: {temperature: 0, top_p: 1.0, top_k: 1, seed: 42}`. The inspected
Strata server validates config-level seed and forwards it to the engine. Config
defaults are overridden by shared Chat settings and then non-null request values;
shared settings must therefore be empty. Neither sandbox relay is changed. The
answer runner supplies no request sampling or output-limit fields.

Admission retains `/props` effective defaults, model/context/template, the running
config's SHA-256 and empty shared-settings report, and the exact outputs from two
identical synthetic prompts through the real relay. Visible assistant messages
and reported reasoning text must both match; timing/usage metadata need not match.
Nonmatching outputs refuse
admission. Repeat equality is a probe, not a general determinism guarantee. Each
later daytime session checks effective settings and pins again before study calls.

The inspected engine has no config-level default output limit. An omitted request
limit uses the remaining native context (`n_predict: -1`); it is not a 1,024-token
limit. The adapter streams, counts cumulative **visible answer text** using the
frozen engine tokenizer (whole visible prefix per turn), and closes the stream
when that allowance reaches 1,024. It discards any excess suffix from the crossing
stream fragment and records `output_cap_reached`, receiving failure credit 0.
Intermediate visible assistant text counts too. Tool-call JSON and reasoning
text are separate from visible answer text. A chunk can already contain generated
text beyond the retained prefix: this is a bound on retained answer text, not a
claim that the engine never computes another token before cancellation propagates.
The native total/reasoning usage is retained when reported; a cancelled stream
can lack final provider usage. Reasoning has no separate token cap: the **600-second
wall-clock attempt limit**, including all turns, reasoning and evidence reads,
bounds it. The 6,000-token evidence cap retains its independent gateway counter.

Both arms are checked with the engine's actual OpenAI prompt encoder, tokenizer
and chat template without constructing or loading an engine. The preflight uses
synthetic context with both full tool lists and 6,000 evidence words. Every live
request also must fit its full native input plus 1,024 answer tokens and the
engine's 8-token margin, with no input clipping. A context failure invalidates
the run; it is not shortened to fit. Both arms retain the same 600-second limit,
32 tool attempts, frozen sequential schedule and zero automatic retries.

`--until HH:MM` stops before the next fresh attempt once today's local deadline
is reached, finishing a current attempt. Latest accepted deadline is **20:50**,
reserving 600 seconds before bppc must be quiet at 21:00. A deadline already past
does not roll to tomorrow. Resuming preserves the schedule and every completed
record; interrupted reserved attempts become terminal crashes without a call.
The coordinator uses Asia/Ho_Chi_Minh local time and books each GPU window.
