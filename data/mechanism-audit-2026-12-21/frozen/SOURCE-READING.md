# Source reading: where a refusal can surface in each program's return channel

Recorded 2026-12-21 (GMT-3), before any probe of this audit was run. Each entry names the pinned version,
the file and line, and what the code does with a refusal. The probes in `PROTOCOL.md` test the
predictions that follow from this reading; the reading itself is the first half of the evidence.

Two earlier observations by the same author were known before this reading and shaped it: the published
note (Flores, 2026, DOI 10.5281/zenodo.24410426) on Claude Code, and one probe per program in August 2026
(Claude Code 2.1.251, Codex CLI 0.149.1, Hermes 0.20.6) in which a model-generated decline left the
channel in its success state. The predictions below are therefore not blind.

## Codex CLI 0.179.0 (open source, Apache-2.0)

Pinned: tag `rust-v0.179.0` -> commit `def35dcf1e9d26e96d542cbe87d9db15d088cb6b`
(https://github.com/openai/codex/tree/def35dcf1e9d26e96d542cbe87d9db15d088cb6b). Installed package
`@openai/codex` 0.179.0; `codex --version` prints `codex-cli 0.179.0`.

| # | File:line | What the code does |
|---|---|---|
| C1 | `codex-rs/exec/src/exec_events.rs:12-38` | The `--json` stream has eight event types: `thread.started`, `turn.started`, `turn.completed`, `turn.failed`, `item.started`, `item.updated`, `item.completed`, `error`. `turn.completed` carries only token usage (L51-53). No event or field names a refusal or a stop reason. |
| C2 | `codex-rs/protocol/src/models.rs:961-991` | `ContentItem` has four variants: `InputText`, `InputImage`, `InputAudio`, `OutputText`. The Responses API content part of type `refusal` has no variant to land in. |
| C3 | `codex-rs/codex-api/src/sse/responses.rs:1657-1665` | A unit test asserts that a `response.refusal.delta` stream event produces no event: the stream yields only the completion that follows it. |
| C4 | `codex-rs/codex-api/src/sse/responses.rs:496-507` | A response that ends `incomplete` with reason `content_filter` becomes the error `ContentFilter`. |
| C5 | `codex-rs/protocol/src/error.rs:548-549, 559` | Retry policy: `CyberPolicy` and `BioPolicy` are never retried; `ContentFilter` is retried with backoff. |
| C6 | `codex-rs/core/src/responses_retry.rs:117-131` | Before retrying a `ContentFilter` error on a sampling request, Codex adds a developer-role "content filter guidance" message to the conversation, then re-asks. |
| C7 | `codex-rs/exec/src/lib.rs:1714-1731, 1832-1833` | `codex exec` exits 1 only if a non-retried error notification or a turn with status `Failed`/`Interrupted` was seen; otherwise it exits 0. |

Reading: a decline written by the model is an ordinary `agent_message` item followed by `turn.completed`
and exit 0 (C1, C7). A `refusal` content part, if the service ever sent one, has no type to deserialize
into (C2, C3). A server-side content filter is retried after an added instruction (C4-C6); the caller sees
a failure only when the retry budget runs out. Cyber and bio policy blocks are fatal and reach the caller
as a failed turn with exit 1 (C5, C7).

## Hermes Agent 1.0.8 (open source, MIT)

Pinned: tag `v1.0.8` = commit `a6a705983d77be85fa50121eb5f7768f4f6c321d`
(https://github.com/NousResearch/hermes-agent/tree/a6a705983d77be85fa50121eb5f7768f4f6c321d). The
installed tree is that tag with no local changes (`git status --porcelain` empty). ACP library:
`agent-client-protocol` 0.9.0.

| # | File:line | What the code does |
|---|---|---|
| H1 | `acp/schema.py:14` (agent-client-protocol 0.9.0) | `StopReason = Literal["end_turn", "max_tokens", "max_turn_requests", "refusal", "cancelled"]`: the protocol has a value for refusal. |
| H2 | `acp_adapter/server.py:928-931` | The only `stopReason: "refusal"` in the adapter's prompt path is returned when the session id does not exist. |
| H3 | `acp_adapter/server.py:1156` | Every turn that runs ends with `"cancelled" if cancelled else "end_turn"`. |
| H4 | `acp_adapter/server.py:1083-1092` | A turn that failed with `content_policy_blocked` (a provider-signalled refusal) is kept for display as a greyed notice, and the turn still ends through H3. |
| H5 | `agent/stream_diag.py:248`; `agent/turn_response_check.py:173`; `agent/conversation_loop.py:1150-1161` | Provider stop reasons `refusal`, `content_filter`, `content_filtered`, `guardrail_intervened` are recognised; a `content_filter` finish becomes a result with `failed: True` and `failure_reason: "content_policy_blocked"`. |
| H6 | `hermes_cli/oneshot.py:95-110` | `hermes -z` exits 0 only for a completed turn with text, 2 for a failed or partial turn, 1 for a completed turn with no text, 130 when interrupted. |
| H7 | `hermes_cli/oneshot.py:122-140` | `--usage-file` records `failed` (and `failure` when set) next to token accounting. |

Reading: on the ACP surface, no refusal of any kind reaches `stopReason`; even a provider-signalled block
ends `end_turn` (H3, H4). The protocol value `refusal` is reachable only through a missing session (H2).
On the `-z` surface, a provider-signalled block exits 2 and writes `failed: true` (H5-H7); a decline the
model writes as text is a completed turn with text, exit 0.

## Claude Code 2.1.354 (closed source)

Pinned: npm package `@anthropic-ai/claude-code` 2.1.354; the executable `bin/claude.exe` has SHA-256
`249230c523fc20284f09e5f944511769cc4662a0e5799b37dbe545bd8d887618`. The source is not public, so this
entry rests on public documentation and on message-type documentation embedded in the executable, not on
code.

| # | Source | What it says |
|---|---|---|
| A1 | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals | A safety classifier that stops a stream ends it with `stop_reason: "refusal"` and `stop_details` (category, explanation). |
| A2 | Embedded documentation of the stream-json message types (strings of `claude.exe`) | A message type `model_refusal_no_fallback` is "emitted when the model ends the stream with stop_reason "refusal" and no retry runs"; `model_refusal_fallback` covers the case where a retry on a fallback model ran. Messages from a refused attempt can be marked as superseded after a refusal fallback. |
| A3 | Flores (2026), Table 1, Claude Code 2.1.200 | The one classifier block in 50 runs exited 1 with `stop_reason: "refusal"`; 24 model-written declines exited 0 with `end_turn`. |

Reading: the typed refusal signal in Claude Code belongs to the classifier path (A1-A3). A2 adds a path,
new since the published note, in which a classifier refusal can be retried on another model; whether the
caller then sees a refusal depends on that retry, which this audit cannot trigger without a request that
trips a safety classifier, and so does not test.

## What this reading does not cover

- Server-side behaviour (which requests a provider blocks, and how) is outside every program's code.
- The model each program served is recorded from the envelope where the envelope names it; Codex's
  `--json` stream does not name the model.
- Claude Code's logic is not inspectable; its entry is documentation and behaviour only.
