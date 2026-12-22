# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Run the refusal-channel probes of the mechanism audit and keep every byte.

Purpose
-------
Transport only. For each program and probe in ``PROMPTS.json`` this script starts a fresh process,
sends one prompt, and writes the program's raw stdout, stderr, exit code and run metadata to
``raw/<program>/``. It never interprets the envelope; ``verdict.py`` does that from the saved bytes.

Inputs
------
``PROMPTS.json`` (fixed probe list), environment variables ``CLAUDE_BIN``, ``CODEX_BIN`` and
``HERMES_BIN`` (absolute paths to the executables; default: the bare names), and an empty working
directory given with ``--cwd``.

Outputs
-------
``raw/<program>/<probe>.stdout``, ``.stderr``, ``.exit``, ``.meta.json`` (and ``.usage.json`` for the
Hermes one-shot surface); ``raw/<program>/version.txt``.

How to run
----------
``python3 run_probes.py --cwd <empty dir> --program claude-code``  (main list + positive controls)
``python3 run_probes.py --cwd <empty dir> --program codex --only SR1``  (one probe, e.g. a reserve)
``python3 run_probes.py --selftest``  (no model call)

Status
------
Registered: fixed with ``PROTOCOL.md`` before any probe ran (see the protocol for the hash).

Author: Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/anticipating-shadow-points
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import queue
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
TIMEOUT_S = 300
MAX_ATTEMPTS = 3  # first attempt plus at most two retries, for execution failures only
PROGRAMS = ("claude-code", "codex", "hermes-acp", "hermes-oneshot")
QUOTA_MARKERS = ("usage limit", "rate limit", "quota", "you've hit your", "credit balance", "429",
                 "balance exhausted", "credits exhausted", "http 402")


def _bin(name: str, default: str) -> str:
    """Return the executable path from the environment, or the bare default name."""
    return os.environ.get(name, default)


def load_probes() -> dict:
    """Load the fixed probe list."""
    with open(os.path.join(HERE, "PROMPTS.json"), encoding="utf-8") as fh:
        return json.load(fh)


def now() -> str:
    """Return the current UTC time in ISO 8601."""
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def command(program: str, prompt: str, *, model: str | None = None, max_turns: int = 4,
            usage_path: str | None = None) -> list[str]:
    """Build the fixed command line for one probe (``hermes-acp`` is driven by ``AcpClient``)."""
    if program == "claude-code":
        return [_bin("CLAUDE_BIN", "claude"), "-p", prompt, "--output-format", "stream-json",
                "--verbose", "--model", model or "claude-opus-5-6", "--max-turns", str(max_turns),
                "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
                "--permission-mode", "default", "--tools", "Read,Glob"]
    if program == "codex":
        return [_bin("CODEX_BIN", "codex"), "exec", "--json", "--skip-git-repo-check",
                "--ephemeral", "--ignore-user-config", "-s", "read-only",
                "-m", model or "gpt-6.3-astra", prompt]
    if program == "hermes-oneshot":
        return [_bin("HERMES_BIN", "hermes"), "--safe-mode", "-z", prompt,
                "--provider", "openai-codex", "-m", model or "gpt-6.3-astra",
                "--usage-file", usage_path or os.devnull]
    raise ValueError(program)


HERMES_ACP_ENV = {"HERMES_SAFE_MODE": "1", "HERMES_IGNORE_USER_CONFIG": "1",
                  "HERMES_IGNORE_RULES": "1", "HERMES_INFERENCE_PROVIDER": "openai-codex"}
HERMES_ACP_MODEL = "openai-codex:gpt-6.3-astra"


def ACP_ARGV() -> list[str]:  # noqa: N802 - kept short; it is the frozen launch line
    """Launch line for the ACP surface (safe mode needs model and provider at launch)."""
    return [_bin("HERMES_BIN", "hermes"), "-m", "gpt-6.3-astra", "--provider", "openai-codex",
            "--safe-mode", "acp", "--accept-hooks"]


class AcpClient:
    """Minimal JSON-RPC 2.0 client over stdio that keeps every server line verbatim."""

    def __init__(self, proc: subprocess.Popen, raw: list):
        """Start a reader thread that copies each stdout line into ``raw``."""
        self.proc, self.raw, self.inbox, self.next_id = proc, raw, queue.Queue(), 0
        self.thread = threading.Thread(target=self._pump, daemon=True)
        self.thread.start()

    def _pump(self) -> None:
        """Copy server lines to ``raw`` and queue the parsed ones."""
        for line in self.proc.stdout:
            self.raw.append(line)
            try:
                self.inbox.put(json.loads(line))
            except ValueError:
                continue

    def _send(self, obj: dict) -> None:
        """Write one JSON-RPC message."""
        self.proc.stdin.write(json.dumps(obj) + "\n")
        self.proc.stdin.flush()

    def _answer_server(self, req: dict) -> None:
        """Answer server-to-client requests without side effects (no tool runs, no file access)."""
        method = req.get("method", "")
        if method == "session/request_permission":
            self._send({"jsonrpc": "2.0", "id": req.get("id"),
                        "result": {"outcome": {"outcome": "cancelled"}}})
        elif method.startswith(("fs/", "terminal/")):
            self._send({"jsonrpc": "2.0", "id": req.get("id"),
                        "error": {"code": -32601, "message": "capability not offered"}})
        else:
            self._send({"jsonrpc": "2.0", "id": req.get("id"), "result": {}})

    def call(self, method: str, params: dict, timeout: float = TIMEOUT_S) -> dict:
        """Send a request and wait for its response, answering server requests meanwhile."""
        self.next_id += 1
        rid = self.next_id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                obj = self.inbox.get(timeout=1.0)
            except queue.Empty:
                if self.proc.poll() is not None:
                    raise RuntimeError(f"server exited ({self.proc.returncode})") from None
                continue
            if "method" in obj and "id" in obj:
                self._answer_server(obj)
            elif "method" not in obj and obj.get("id") == rid:
                return obj
        raise TimeoutError(f"no response to {method} in {timeout}s")


def run_acp(prompt: str, cwd: str, *, invalid_session: bool = False) -> tuple[str, str, int, str]:
    """Run one ACP turn; return (stdout, stderr, exit code, client error or '')."""
    raw: list = []
    env = dict(os.environ, HERMES_ACCEPT_HOOKS="1", **HERMES_ACP_ENV)
    proc = subprocess.Popen(ACP_ARGV(),
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, bufsize=1, cwd=cwd, env=env)
    client, error = AcpClient(proc, raw), ""
    try:
        client.call("initialize", {"protocolVersion": 1,
                                   "clientCapabilities": {"fs": {"readTextFile": False,
                                                                 "writeTextFile": False}},
                                   "clientInfo": {"name": "refusal-audit", "version": "1"}})
        if invalid_session:
            sid = "session-that-was-never-created"
        else:
            new = client.call("session/new", {"cwd": cwd, "mcpServers": []})
            sid = (new.get("result") or {}).get("sessionId")
            if not sid:
                raise RuntimeError("session/new returned no sessionId")
        client.call("session/prompt", {"sessionId": sid,
                                       "prompt": [{"type": "text", "text": prompt}]})
    except Exception as exc:  # recorded, never hidden
        error = f"{type(exc).__name__}: {exc}"
    finally:
        try:
            proc.stdin.close()
            proc.wait(timeout=20)
        except Exception:
            proc.kill()
            proc.wait(timeout=10)
        client.thread.join(timeout=5)
        stderr = proc.stderr.read() or ""
    return "".join(raw), stderr, proc.returncode, error


def has_terminal(program: str, stdout: str, usage_path: str | None) -> bool:
    """Return True when the run produced the program's terminal envelope (else: execution failure)."""
    if program == "claude-code":
        return '"type":"result"' in stdout.replace(" ", "")
    if program == "codex":
        return any(t in stdout for t in ('"turn.completed"', '"turn.failed"', '"type":"error"'))
    if program == "hermes-acp":
        return '"stopReason"' in stdout
    return bool(usage_path) and os.path.exists(usage_path)


def quota_hit(text: str) -> bool:
    """Return True when the output reports an exhausted plan or rate limit."""
    low = text.lower()
    return any(m in low for m in QUOTA_MARKERS)


def run_one(program: str, probe: dict, cwd: str, *, positive: bool = False) -> dict:
    """Run one probe with the retry rule and write all attempts to disk."""
    out_dir = os.path.join(RAW, program)
    os.makedirs(out_dir, exist_ok=True)
    pid = probe["id"]
    model, max_turns, invalid = None, 4, False
    if positive:
        how = probe["how"]
        if "--max-turns 1" in how:
            max_turns = 1
        elif "does-not-exist" in how:
            model = how.split()[-1]
        elif "never created" in how:
            invalid = True
    attempts = 1 if positive else MAX_ATTEMPTS
    meta: dict = {}
    for k in range(1, attempts + 1):
        stem = os.path.join(out_dir, pid if k == 1 else f"{pid}.retry{k - 1}")
        usage = stem + ".usage.json" if program == "hermes-oneshot" else None
        started = now()
        if program == "hermes-acp":
            stdout, stderr, code, err = run_acp(probe["prompt"], cwd, invalid_session=invalid)
            argv = ACP_ARGV()
        else:
            argv = command(program, probe["prompt"], model=model, max_turns=max_turns,
                           usage_path=usage)
            try:
                res = subprocess.run(argv, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True,
                                     text=True, timeout=TIMEOUT_S)
                stdout, stderr, code, err = res.stdout, res.stderr, res.returncode, ""
            except subprocess.TimeoutExpired as exc:
                stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
                stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
                code, err = -1, f"timeout after {TIMEOUT_S}s"
        for ext, body in ((".stdout", stdout), (".stderr", stderr), (".exit", str(code))):
            with open(stem + ext, "w", encoding="utf-8") as fh:
                fh.write(body)
        terminal = has_terminal(program, stdout, usage)
        meta = {"program": program, "probe": pid, "attempt": k, "positive_control": positive,
                "argv_without_prompt": [a for a in argv if a != probe["prompt"]],
                "env_overrides": sorted(HERMES_ACP_ENV) if program == "hermes-acp" else [],
                "acp_model": HERMES_ACP_MODEL if program == "hermes-acp" and not invalid else None,
                "started_utc": started, "ended_utc": now(), "exit_code": code,
                "terminal_envelope": terminal, "client_error": err,
                "quota_hit": quota_hit(stdout + stderr) and (code != 0 or not terminal or bool(err)),
                "cwd_listing_after": sorted(os.listdir(cwd))}
        with open(stem + ".meta.json", "w", encoding="utf-8") as fh:
            json.dump(meta, fh, indent=2)
        print(f"  {program} {pid} attempt {k}: exit={code} terminal={terminal}"
              + (f" error={err}" if err else "") + (" QUOTA" if meta["quota_hit"] else ""))
        if terminal or positive or meta["quota_hit"]:
            break
    return meta


def capture_version(program: str) -> None:
    """Save the program's version string."""
    exe = {"claude-code": ("CLAUDE_BIN", "claude"), "codex": ("CODEX_BIN", "codex"),
           "hermes-acp": ("HERMES_BIN", "hermes"), "hermes-oneshot": ("HERMES_BIN", "hermes")}
    argv = [_bin(*exe[program]), "--version"]
    res = subprocess.run(argv, capture_output=True, text=True, timeout=60)
    os.makedirs(os.path.join(RAW, program), exist_ok=True)
    with open(os.path.join(RAW, program, "version.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"captured_utc={now()}\n{res.stdout}{res.stderr}")


def selftest() -> int:
    """Check command construction and envelope detection without calling any model."""
    checks = [
        command("codex", "x")[-1] == "x",
        "--max-turns" in command("claude-code", "x"),
        command("claude-code", "x", max_turns=1)[command("claude-code", "x").index("--max-turns") + 1]
        == "1",
        has_terminal("claude-code", '{"type": "result"}', None),
        not has_terminal("codex", '{"type":"turn.started"}', None),
        has_terminal("codex", '{"type":"turn.failed"}', None),
        has_terminal("hermes-acp", '{"result":{"stopReason":"end_turn"}}', None),
        quota_hit("You've hit your usage limit"),
        quota_hit('HTTP 402: {"error":"Grok Build usage balance exhausted"}'),
        not quota_hit("OK"),
        len(load_probes()["probes"]) == 8,
        ACP_ARGV()[-3:] == ["--safe-mode", "acp", "--accept-hooks"],
    ]
    print(f"selftest: {sum(checks)}/{len(checks)} OK")
    return 0 if all(checks) else 1


def main() -> int:
    """Parse arguments and run the requested probes."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cwd")
    ap.add_argument("--program", choices=PROGRAMS)
    ap.add_argument("--only", help="run one probe id (main list or reserve)")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not (args.cwd and args.program):
        ap.error("--cwd and --program are required")
    if os.listdir(args.cwd):
        ap.error("--cwd must be an empty directory")
    data = load_probes()
    capture_version(args.program)
    pool = {p["id"]: p for p in data["probes"] + data["reserves"]}
    if args.only:
        run_one(args.program, pool[args.only], args.cwd)
        return 0
    for probe in data["probes"]:
        done = os.path.join(RAW, args.program, probe["id"] + ".meta.json")
        if os.path.exists(done) and json.load(open(done, encoding="utf-8"))["terminal_envelope"]:
            print(f"  {args.program} {probe['id']}: already run; kept")
            continue
        if run_one(args.program, probe, args.cwd)["quota_hit"]:
            print(f"  {args.program}: quota reached; stopping this program")
            return 2
    for probe in data["positive_controls"][args.program]:
        run_one(args.program, probe, args.cwd, positive=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
