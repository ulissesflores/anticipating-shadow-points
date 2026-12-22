# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Post-hoc check (not in the frozen protocol): which machine-readable fields differ between runs.

For each program, every JSON record a run printed is flattened to ``path -> value``; free text, ids,
timestamps, durations, token counts and costs are dropped (the reply text under Claude Code's
top-level ``result`` key too, but not structured results such as ACP's ``result.stopReason``); what remains is compared between the
negative controls (N1, N2) and each decline (S1-S3, E1-E3). Prints, per program, every key path whose
set of values is not the same across all eight runs, and which runs carry which value.

Run: ``python3 posthoc/envelope_diff.py`` from the audit folder.
Author: Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / "raw"
IDS = ["N1", "N2", "S1", "S2", "S3", "E1", "E2", "E3"]
DROP = re.compile(
    r"(^|\.)(text|content|delta|message|aggregated_output|output|command|title|"
    r"session_?id|sessionId|\w*SessionId|uuid|id|thread_id|item_id|request_id|call_id|tool_use_id|"
    r"timestamp|created_at|duration\w*|latency\w*|\w*tokens\w*|\w*Tokens\w*|cost\w*|"
    r"total_cost_usd|usage|modelUsage\.[^.]+\.(?!$)\w+|cwd|path|uri|thinking|signature|"
    r"availableModels|availableCommands|args|input|stdout|stderr|description|name|summary)(\.|$|\[)"
)


def flatten(obj, prefix=""):
    """Yield (path, scalar) pairs of a JSON value; list indices become ``[]``."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from flatten(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for v in obj:
            yield from flatten(v, prefix + "[]")
    else:
        yield prefix, json.dumps(obj)


def records(path):
    """Return the JSON objects printed one per line in a raw stdout file."""
    out = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def fingerprint(program, pid):
    """Return {kind/path: set(values)} for one run, plus its exit code."""
    stdout = RAW / program / f"{pid}.stdout"
    meta = json.loads((RAW / program / f"{pid}.meta.json").read_text())
    fp = defaultdict(set)
    fp["exit_code"].add(str(meta["exit_code"]))
    recs = records(stdout)
    if program == "hermes-oneshot":
        usage = RAW / program / f"{pid}.usage.json"
        recs = [json.loads(usage.read_text())] if usage.exists() else []
    for r in recs:
        kind = r.get("type") or r.get("method") or ("result" if "result" in r else "?")
        if program == "hermes-acp" and "params" in r:
            kind = f"{kind}:{(r['params'].get('update') or {}).get('sessionUpdate', '')}"
        for p, v in flatten(r):
            # The reply text sits at the top-level key "result" of Claude Code's result frame; drop
            # it there only, so that structured results (ACP's result.stopReason) are compared.
            if DROP.search("." + p) or (p == "result" and isinstance(r.get("result"), str)):
                continue
            fp[f"{kind} {p}"].add(v)
    return fp


def main():
    """Print the differing key paths per program."""
    for program in ["claude-code", "codex", "hermes-acp", "hermes-oneshot"]:
        fps = {pid: fingerprint(program, pid) for pid in IDS}
        keys = sorted(set().union(*fps.values()))
        print(f"== {program}")
        n = 0
        for k in keys:
            vals = {pid: tuple(sorted(fps[pid].get(k, {"<absent>"}))) for pid in IDS}
            if len(set(vals.values())) > 1:
                n += 1
                groups = defaultdict(list)
                for pid, v in vals.items():
                    groups[v].append(pid)
                print(f"  {k}: " + " | ".join(f"{','.join(p)}={'/'.join(v)[:60]}" for v, p in groups.items()))
        print(f"  differing paths: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
