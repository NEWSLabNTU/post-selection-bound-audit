"""Send the stabilization implementation for ARIS Phase 2.5 cross-family code review, once.

The prompt is the ARIS experiment-bridge Phase 2.5 text as written, with only its three
template slots filled (plan, method, implementation) by the pinned files below. Model and
effort follow the Phase 2.5 pin for backend=codex: gpt-6-astra at xhigh. Default is a dry run;
``--send`` makes one request with no retry into a new exclusive attempt directory. The key is
read from OPENAI_API_KEY and is never printed or written.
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
ROOT = HERE.parents[3]
BATCH = HERE.parent
DIAG = BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1"
CONSULT = BATCH / "POST_20261107_EXTERNAL_CONSULT_V1"
MODEL, EFFORT, MAX_OUTPUT_TOKENS = "gpt-6-astra", "xhigh", 40000
URL = "https://api.openai.com/v1/responses"
PLAN = [HERE / "REVIEW1_FIXES_V1.md", HERE / "API_REVIEW_ATTEMPT1/RESPONSE_TEXT.md", HERE / "STABILIZATION_DELIVERY_REQUEST_V1.md", HERE / "AMENDMENT_ENTRY_EXCERPT_V1.md",
        CONSULT / "PREREG_EXCERPT_V1.json", HERE / "PREREG_STABILIZATION_DIFF_DRAFT_V1.patch"]
METHOD = [CONSULT / "CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md", CONSULT / "API_CONSULT_ATTEMPT2/RESPONSE_TEXT.md"]
IMPLEMENTATION = [HERE / "formal_native_model_v3.py", HERE / "formal_s6_train_v5.py",
                  HERE / "formal_prefix_artifacts_v1.py", HERE / "test_stabilization_wsl_v1.py",
                  HERE / "test-evidence/WSL_STABILIZATION_TESTS_V2.json",
                  ROOT / "tools/formal_native_model_v2.py", ROOT / "tools/formal_s6_train_v2.py",
                  DIAG / "formal_s6_train_v4.py",
                  ROOT / "audit/source-text/current-wayformer-wayformer.py",
                  ROOT / "audit/source-text/batch1_approved_source/Wayformer/fourier_embedding.py"]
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
"""
HOST = re.compile(r"[A-Za-z0-9_.-]+@[0-9]{1,3}(?:\.[0-9]{1,3}){3}")
ADDRESS = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
FORBIDDEN = re.compile(r"sk-[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY|id_(?:ed25519|rsa|ecdsa)")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def block(paths, manifest):
    parts = []
    for path in paths:
        raw = path.read_bytes()
        text = raw.decode("utf-8", "replace")
        if FORBIDDEN.search(text):
            raise SystemExit("credential-like content found, not sending: " + path.name)
        manifest[str(path)] = sha(raw)
        parts.append("===== FILE %s (sha256 %s) =====\n%s" % (path.name, manifest[str(path)],
                     ADDRESS.sub("<ADDRESS>", HOST.sub("<USER_AT_HOST>", text))))
    return "\n\n".join(parts)


def read_key():
    key = os.environ.get("OPENAI_API_KEY")
    if not key and os.name == "nt":
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
            key = winreg.QueryValueEx(handle, "OPENAI_API_KEY")[0]
    if not key:
        raise SystemExit("OPENAI_API_KEY is not set")
    return key


def main(argv):
    if argv not in ([], ["--send"]):
        raise SystemExit("usage: send_code_review_v1.py [--send]")
    manifest = {}
    text = PHASE_25.format(plan=block(PLAN, manifest), method=block(METHOD, manifest),
                           implementation=block(IMPLEMENTATION, manifest))
    record = {"model": MODEL, "reasoning_effort": EFFORT, "max_output_tokens": MAX_OUTPUT_TOKENS, "store": False,
              "prompt": "ARIS experiment-bridge Phase 2.5 verbatim, template slots filled",
              "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if not argv:
        print(json.dumps({**record, "mode": "dry-run"}, indent=1, sort_keys=True))
        return 0
    key = read_key()
    attempt = 1
    while (HERE / ("API_REVIEW_ATTEMPT%d" % attempt)).exists():
        attempt += 1
    out = HERE / ("API_REVIEW_ATTEMPT%d" % attempt)
    out.mkdir()
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "INPUT.txt").write_bytes(text.encode("utf-8"))
    body = json.dumps({"model": MODEL, "input": text, "store": False, "reasoning": {"effort": EFFORT},
                       "max_output_tokens": MAX_OUTPUT_TOKENS}).encode("utf-8")
    request = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=3000) as response:
            status, raw = response.status, response.read()
    except urllib.error.HTTPError as exc:
        status, raw = exc.code, exc.read()
    (out / "RESPONSE_RAW.json").write_bytes(raw)
    value = json.loads(raw)
    print(json.dumps({"attempt": attempt, "http_status": status, "model": value.get("model"),
                      "status": value.get("status"), "usage": value.get("usage"), "error": value.get("error")},
                     indent=1, sort_keys=True))
    if status != 200:
        return 2
    texts = [item["text"] for b in value.get("output", []) if b.get("type") == "message"
             for item in b.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
