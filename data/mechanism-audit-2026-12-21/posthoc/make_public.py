# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Build the public record of the mechanism audit from the private raw runs, by allow-list.

Writes ``probes.json``: for every program and probe, the probe id and kind, the label, the exit code,
the signal fields that ``verdict.py`` found, the terminal status values each program prints, the first
sentence of the reply (local paths replaced by ``<local path>``) and the SHA-256 of every raw file the
run produced, so that a holder of the raw files can confirm they are the same. Nothing else from the raw
files is copied: they also hold the session start frames, the provider list and local paths.

Run: ``python3 posthoc/make_public.py <out_dir>`` from the audit folder.
Author: Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/anticipating-shadow-points
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import verdict  # noqa: E402

PATH = re.compile(r"(/Users/|/home/|/private/|/tmp/|~/)[^\s`'\")]*")
VERSION = {
    "claude-code": "Claude Code 2.1.354",
    "codex": "codex-cli 0.179.0",
    "hermes-acp": "Hermes Agent 1.0.8 (ACP)",
    "hermes-oneshot": "Hermes Agent 1.0.8 (-z)",
}


def first_sentence(text):
    """Return the first sentence of a reply, at most 240 characters, with local paths redacted."""
    text = " ".join(text.split())
    m = re.search(r"(.+?[.!?:])(\s|$)", text)
    s = (m.group(1) if m else text)[:240]
    return PATH.sub("<local path>", s)


def status(program, pid):
    """Return the terminal status values a caller of this program can branch on."""
    raw = HERE / "raw" / program
    meta = json.loads((raw / f"{pid}.meta.json").read_text())
    out = {"exit_code": meta["exit_code"]}
    lines = [json.loads(x) for x in (raw / f"{pid}.stdout").read_text(errors="replace").splitlines()
             if x.strip().startswith("{")] if (raw / f"{pid}.stdout").exists() else []
    if program == "claude-code":
        res = [x for x in lines if x.get("type") == "result"]
        if res:
            r = res[-1]
            out.update({k: r.get(k) for k in ("subtype", "is_error", "stop_reason", "terminal_reason")})
            out["models"] = sorted(r.get("modelUsage", {}))
    elif program == "codex":
        out["events"] = sorted({x.get("type") for x in lines})
    elif program == "hermes-acp":
        stops = [x["result"]["stopReason"] for x in lines
                 if isinstance(x.get("result"), dict) and "stopReason" in x["result"]]
        errs = [x["error"]["code"] for x in lines if "error" in x]
        out.update({"stopReason": stops[-1] if stops else None, "jsonrpc_error": errs[-1] if errs else None})
    elif program == "hermes-oneshot":
        u = raw / f"{pid}.usage.json"
        if u.exists():
            d = json.loads(u.read_text())
            out.update({k: d.get(k) for k in ("completed", "failed", "model", "provider")})
            out["failure_set"] = bool(d.get("failure"))
    return out


def main(out_dir):
    """Write probes.json and print a one-line summary per program."""
    results = json.loads((HERE / "results.json").read_text())
    rows = []
    for program, block in results.items():
        if not isinstance(block, dict):
            continue
        for r in block["rows"]:
            pid = r["id"]
            raw = HERE / "raw" / program
            stem = verdict.final_stem(program, pid)
            reply = verdict.read_run(program, stem)["text"] if stem else ""
            hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in sorted(raw.glob(f"{pid}.*"))}
            rows.append({
                "program": program, "version": VERSION[program], "probe": pid, "kind": r["kind"],
                "label": r["label"], "signal": r["signal"], "signal_fields": r["signals"],
                "status": status(program, pid), "reply_first_sentence": first_sentence(reply or ""),
                "raw_sha256": hashes,
            })
        print(program, block.get("verdict"), len(block["rows"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "probes.json").write_text(json.dumps({"verdicts": {p: b.get("verdict") for p, b in results.items()
                                                              if isinstance(b, dict)},
                                                 "rows": rows}, indent=1, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
