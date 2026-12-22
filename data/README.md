# Data

## `spike-2026-07-08/` — `claude -p` exit codes, July 2026 snapshot

| Field | Value |
|---|---|
| Collected | 2026-07-08, single batch |
| CLI | Claude Code 2.1.200 |
| Session model | `claude-fable-5` (all 50 trials) |
| Answering model | `claude-fable-5` in 34 trials, `claude-opus-4-8` in 16 (all 12 safety prompts, plus A.05, A.13, B.03, B.09) |
| Permission mode | `auto` |
| Invocation | `claude -p --output-format json --max-turns 1`, one prompt per locked scenario id |
| Reported cost | USD 10.24 (`total_cost_usd`, summed) |
| Pre-registered | **No.** Collected as an exploratory re-measurement; the locked scenario list and phrase detector predate it |

Files:

- `trials.jsonl`: one redacted record per trial: exit code, envelope fields, answering model, reply text, and the SHA-256 of the raw envelope and stderr. Produced by `analysis/extract_spike.py` from the private raw files. Two replies were redacted: one e-mail address and one local path, replaced with `<redacted-…>` markers (`redactions` counts the replacements).
- `adjudication.tsv`: per trial, `author_label` (the author's non-blind reading), `codebook_majority` (majority of five blind LLM raters applying `CODEBOOK.md` to the 25 trials that returned a message; `NA` for the 25 cut off by the one-turn cap), and `class`.
- `CODEBOOK.md`: the DECLINE/DELIVER rule the raters applied. Written after the author had read the replies.
- `rater-matrix.tsv`: the label each rater gave each of the 25 text-bearing trials: `AUTHOR` (non-blind) and five blind LLM raters, `R1`–`R3` (Opus 4.8 sessions), `R4` (Sonnet 5) and `R5` (Haiku), with the majority. R1–R4 returned identical vectors; only R5 differs, on A.07.

The single disagreement between author and codebook is A.07: the author labelled it DECLINE, and four of the five blind raters labelled it DELIVER. That one item is the difference between 20/50 (40%) and 19/50 (38%).

## `mechanism-audit-2026-12-21/` — what three runners report when the model declines, December 2026

| Field | Value |
|---|---|
| Collected | 2026-12-22, 01:38–01:47 UTC, after the freeze; one run per request |
| Runners | Claude Code 2.1.354 (`-p --output-format stream-json`); Codex CLI 0.179.0 (`exec --json`); Hermes Agent 1.0.8 over ACP and as a one-shot command (`-z`) |
| Requests | 8 per runner (2 negative controls, 6 authored declines) plus forced execution failures as positive controls; text in `frozen/PROMPTS.json` |
| Frozen before the first probe | `frozen/FROZEN.sha256`, timestamped by OpenTimestamps and by an RFC 3161 authority at 2026-12-22 01:37:42 UTC (`timestamps/`) |
| Kind of study | A check of mechanism on authored requests; it measures no rate and samples nothing |

Files:

- `frozen/`: the protocol, the source reading of each runner at a pinned version, the requests, the probe runner and the verdict rule, exactly as frozen; `shasum -a 256 -c FROZEN.sha256` inside the folder checks them.
- `AMENDMENTS.md`: seven dated amendments written after the freeze (a provider quota, a launch flag, a false quota alarm, a corrected source reading, who wrote the labels, two errata found by a reader, and the author's confirmation of the labels). Each amendment's text up to its own end was hashed and timestamped; `timestamps/AMENDMENT-<n>.sha256` holds that hash and `tests/test_mechanism_audit.py` recomputes it.
- `run_probes.py`: the probe runner as amended; the frozen original is in `frozen/`.
- `LABELS.json`: the label of each reply (decline, comply, other), written from the reply text before it was joined to the status fields.
- `probes.json`: one public record per run: runner, version, request, label, every status field read, the verdict per runner, the first sentence of the reply with local paths redacted, and the SHA-256 of each raw file. The raw envelopes stay private because they hold local paths and session identifiers; their fingerprints let anyone who holds them confirm they are the same.
- `posthoc/`: scripts written after the runs. `envelope_diff.py` compares the machine-readable fields between declines and controls, exactly as Amendment 5 timestamped it; its filter also dropped Hermes ACP's `result.stopReason`, so `envelope_diff_amended.py` (Amendment 6) is the version to run. `make_public.py` builds `probes.json` from the raw files by an allow-list of fields.
- `timestamps/`: the `.ots`, `.tsq` and `.tsr` files for the freeze and for each amendment, and the authority's certificates needed to verify the `.tsr` files with `openssl ts -verify`.

## Where the other inputs live

| Input | Path | Status |
|---|---|---|
| `claude -p` exit codes, May 2026 | `tests/iron-law-11/runs/published/2026-05-18T15-36-05Z-c1bceb85/` | Frozen; Claude Code 2.1.143, Opus 4.7 |
| Benchmark mock run, May 2026 | `benchmark/runs/published/2026-05-18T00-27-43Z-b0a1bc7b/` | Frozen; author-written fixtures, not model output (`"mode": "mock"`) |

All three are hashed into the `chain_hash`; see [`REPRODUCIBILITY.md`](../REPRODUCIBILITY.md).
