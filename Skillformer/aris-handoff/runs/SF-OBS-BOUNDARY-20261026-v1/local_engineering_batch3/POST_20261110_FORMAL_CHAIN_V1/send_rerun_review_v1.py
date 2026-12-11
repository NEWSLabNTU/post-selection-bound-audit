# -*- coding: utf-8 -*-
"""Send a rerun-chain review package for ARIS Phase 2.5 review (one request per call; v1, from send_diag_batch_review_v1).

Rerun chain, 2026-11-12: the user chose claude-fable-5-2 (unlimited rounds, frugal; "交fable-5.2复审的次数无限"),
recorded as a same-family provisional review with the serving model in REVIEWER_IDENTITY.json.

Prompt, model and effort as the earlier API reviews (ARIS experiment-bridge Phase 2.5 verbatim, three template slots
filled; backend=codex pin gpt-6-astra at xhigh). The file lists come from REVIEW_PACKAGE_<n>/PACKAGE.json, written by
the package builder. Default is a dry run; `--send` makes one request, no retry, into a new exclusive attempt
directory API_REVIEW_ATTEMPT<k>, with REQUEST_RECORD.json listing every file sent and its SHA-256 (the executor checks
that list). The key is read from OPENAI_API_KEY and never printed or written.
`--claude` sends the same text to the local Claude API with claude-fable-5-1 instead (the user's fallback once the
OpenAI quota is used up; recorded as a same-family provisional review).
usage: python -I -B send_rerun_review_v1.py <package folder> [--claude]
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL, EFFORT, MAX_OUTPUT_TOKENS = "gpt-6-astra", "xhigh", 60000
CLAUDE_MODEL, CLAUDE_MAX_TOKENS, CLAUDE_EFFORT = "claude-fable-5-2", 128000, "high"
# Attempt 3 (xhigh, 64,000 max tokens) spent all 64,000 output tokens thinking and wrote no answer (stop_reason
# max_tokens, 240,384 input tokens); so the model's maximum output and one effort level lower, leaving room to answer.
# claude-fable-5-1: thinking is always on (no `thinking` field; budget_tokens is a 400), depth via output_config.effort,
# no sampling parameters; long requests are streamed (SSE). Server-side refusal fallback ("default" routing) is on, and
# the model that actually served is recorded, since it is the reviewer's identity.
CLAUDE_BETA = "server-side-fallback-2026-07-01"
URL = "https://api.openai.com/v1/responses"
CLAUDE_URL = "https://api.anthropic.com/v1/messages"
PHASE_25 = """Review the following experiment implementation for correctness.

## Experiment Plan
{plan}

## Method Description
{method}

## Implementation
{implementation}

Check for:
1. Does the code correctly implement the method described in the proposal?
2. Are all hyperparameters from the plan reflected in the code?
3. Are there logic bugs: wrong loss, wrong data split, missing eval, leakage, metric mismatch?
4. Is the evaluation metric computed against ground truth, not another model's output?
5. Are seeds, result paths, logging, and failure handling sufficient for reproducible experiments?

Output:
- BLOCKING issues that must be fixed before deployment
- NON-BLOCKING issues that can wait
- Suggested patches or checks

=== SCOPE LIMITS (these bound what you PROPOSE, never what you look for) ===
Report anything that is actually wrong here — including a rare-looking case, if
this repo actually produces it. Then keep the fix in scope:
1. This is a RESEARCH-WORKFLOW tool, not a security paper. Verification is
   welcome; over-defense is not. Assume a cooperating operator on their own
   machine — a malicious local user is NOT in the threat model.
2. Do NOT propose SHA / hash / content-fingerprint / digest-binding schemes.
   Reporting a real defect in hashing code that already exists is fine.
3. NO speculative machinery: do not add feature flags, migration frameworks,
   compat layers, wrappers, pins, or similar mechanisms unless evidence shows
   a current repo defect they fix or an explicit existing invariant they must
   preserve. "Load-bearing", "compatibility", and "not scaffolding" are labels,
   not evidence. Point to the failing path/artifact or invariant, and check the
   proposal's factual premises, such as whether a named package version exists.
4. NO corner-case obsession: exotic encodings, symlink races, RTL text and
   millisecond races are out of scope unless you can show the case arises here.
5. Where a rubric or checklist is genuinely needed, do not over-mechanize
   judgement. A clear sentence a human reads beats a scored table nobody
   maintains.
Exception: code that runs remote commands, starts a network service, or installs
an MCP server runs on the user's machine with their credentials — trust-boundary
findings there are in scope and the default is strict.
Say plainly when something is correct. Do not manufacture findings.

Context added by the requester (output format and the user's rules only; the checks above are unchanged):
{context}
Begin your answer with exactly one line:
VERDICT: PASS or VERDICT: BLOCK
"""
HOST = re.compile(r"[A-Za-z0-9_.-]+@[0-9]{1,3}(?:\.[0-9]{1,3}){3}")
ADDRESS = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
FORBIDDEN = re.compile(r"sk-[A-Za-z0-9_-]{16,}|sk-ant-[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY|id_(?:ed25519|rsa|ecdsa)")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def block(paths, manifest):
    parts = []
    for text_path in paths:
        path = Path(text_path)
        raw = path.read_bytes()
        text = raw.decode("utf-8", "replace")
        if FORBIDDEN.search(text):
            raise SystemExit("credential-like content found, not sending: " + path.name)
        manifest[str(path.resolve())] = sha(raw)
        parts.append("===== FILE %s (sha256 %s) =====\n%s" % (path.name, manifest[str(path.resolve())],
                     ADDRESS.sub("<ADDRESS>", HOST.sub("<USER_AT_HOST>", text))))
    return "\n\n".join(parts)


def key_for(name):
    value = os.environ.get(name)
    if not value and os.name == "nt":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
                value = winreg.QueryValueEx(handle, name)[0]
        except OSError:
            value = None
    if not value:
        raise SystemExit(name + " is not set")
    return value


def post_stream(url, body, headers, raw_path):
    """Stream a Messages API request (SSE); keep every event line; return (status, final message dict)."""
    request = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST", headers=headers)
    message, blocks, events = {}, {}, []
    try:
        response = urllib.request.urlopen(request, timeout=3600)
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        Path(raw_path).write_bytes(raw)
        return exc.code, json.loads(raw)
    with response, open(raw_path, "wb") as sink:
        for line in response:
            sink.write(line)
            if not line.startswith(b"data:"):
                continue
            event = json.loads(line[5:].strip())
            kind = event.get("type")
            if kind == "message_start":
                message = event["message"]
            elif kind == "content_block_start":
                blocks[event["index"]] = dict(event["content_block"])
            elif kind == "content_block_delta":
                delta, block = event["delta"], blocks[event["index"]]
                if delta.get("type") == "text_delta":
                    block["text"] = block.get("text", "") + delta["text"]
                elif delta.get("type") == "thinking_delta":
                    block["thinking"] = block.get("thinking", "") + delta["thinking"]
            elif kind == "message_delta":
                message.update({k: v for k, v in event.get("delta", {}).items()})
                message.setdefault("usage", {}).update(event.get("usage", {}))
            elif kind == "error":
                message["error"] = event.get("error")
            events.append(kind)
    message["content"] = [blocks[i] for i in sorted(blocks)]
    message["event_kinds"] = sorted(set(events))
    return response.status, message


def post(url, body, headers):
    request = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=3600) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def main(argv):
    if len(argv) not in (1, 2) or (len(argv) == 2 and argv[1] not in ("--send", "--claude")):
        raise SystemExit(__doc__)
    package = HERE / argv[0]
    spec = json.loads((package / "PACKAGE.json").read_bytes())
    manifest = {}
    text = PHASE_25.format(plan=block(spec["plan"], manifest), method=block(spec["method"], manifest),
                           implementation=block(spec["implementation"], manifest), context=spec["context"])
    claude = len(argv) == 2 and argv[1] == "--claude"
    record = {"model": CLAUDE_MODEL if claude else MODEL, "reasoning_effort": CLAUDE_EFFORT if claude else EFFORT,
              "max_output_tokens": CLAUDE_MAX_TOKENS if claude else MAX_OUTPUT_TOKENS, "store": False,
              "reviewer_family": "same-family provisional (Anthropic)" if claude else "cross-family (OpenAI)",
              "prompt": "ARIS experiment-bridge Phase 2.5 verbatim, template slots filled", "package": argv[0],
              "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if len(argv) == 1:
        print(json.dumps({**record, "files": len(manifest), "mode": "dry-run"}, indent=1, sort_keys=True))
        return 0
    attempt = 1
    while (HERE / ("API_REVIEW_ATTEMPT%d" % attempt)).exists():
        attempt += 1
    out = HERE / ("API_REVIEW_ATTEMPT%d" % attempt)
    out.mkdir()
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "INPUT.txt").write_bytes(text.encode("utf-8"))
    if claude:
        status, value = post_stream(
            CLAUDE_URL, {"model": CLAUDE_MODEL, "max_tokens": CLAUDE_MAX_TOKENS, "stream": True,
                         "output_config": {"effort": CLAUDE_EFFORT}, "fallbacks": "default",
                         "messages": [{"role": "user", "content": text}]},
            {"x-api-key": key_for("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01",
             "anthropic-beta": CLAUDE_BETA, "content-type": "application/json"},
            out / "RESPONSE_STREAM.txt")
        raw = json.dumps(value, ensure_ascii=False, indent=1).encode("utf-8")
    else:
        status, raw = post(URL, {"model": MODEL, "input": text, "store": False, "reasoning": {"effort": EFFORT},
                                 "max_output_tokens": MAX_OUTPUT_TOKENS},
                           {"Authorization": "Bearer " + key_for("OPENAI_API_KEY"), "Content-Type": "application/json"})
    (out / "RESPONSE_RAW.json").write_bytes(raw)
    value = json.loads(raw)
    if claude:  # the reviewer's identity: the model that served, and any refusal or fallback
        served = {"served_model": value.get("model"), "stop_reason": value.get("stop_reason"),
                  "stop_details": value.get("stop_details"),
                  "fallback_blocks": [b for b in value.get("content", []) if b.get("type") == "fallback"]}
        (out / "REVIEWER_IDENTITY.json").write_text(json.dumps(served, indent=1), encoding="utf-8")
    print(json.dumps({"attempt": attempt, "http_status": status, "model": value.get("model"),
                      "status": value.get("status") or value.get("stop_reason"), "usage": value.get("usage"),
                      "error": value.get("error")}, indent=1, sort_keys=True))
    if status != 200:
        return 2
    if claude:
        if value.get("stop_reason") in ("refusal", "max_tokens") or value.get("error"):
            print("CLAUDE_REVIEW_NOT_USABLE", value.get("stop_reason"), value.get("error"))
            return 2
        texts = [item["text"] for item in value.get("content", []) if item.get("type") == "text"]
    else:
        texts = [item["text"] for b in value.get("output", []) if b.get("type") == "message"
                 for item in b.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
