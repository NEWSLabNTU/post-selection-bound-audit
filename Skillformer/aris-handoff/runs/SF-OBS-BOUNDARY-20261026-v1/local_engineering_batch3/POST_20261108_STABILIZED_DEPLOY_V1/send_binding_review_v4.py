"""(binding v4: fourth review after binding review 3 fixes; executor v4 and BINDINGS_V3.)
Send the stabilized deployment chain (plus trainer-v5 items merged under option A) for ARIS
Phase 2.5 cross-family code review, once.

Same prompt, model and effort as send_code_review_v1.py (ARIS experiment-bridge Phase 2.5 verbatim,
three template slots filled; backend=codex pin gpt-6-astra at xhigh). Default is a dry run;
``--send`` makes one request with no retry into a new exclusive attempt directory. The key is read
from OPENAI_API_KEY and is never printed or written.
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
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
DIFFS = HERE / "REVIEW_PACKAGE_V1/diffs"
MODEL, EFFORT, MAX_OUTPUT_TOKENS = "gpt-6-astra", "xhigh", 40000
URL = "https://api.openai.com/v1/responses"
PLAN = [HERE / "BINDINGS_V3/BINDING_REVIEW3_FIXES.md", HERE / "API_BINDING_REVIEW_ATTEMPT3/RESPONSE_TEXT.md",
        HERE / "BINDINGS_V2/BINDING_REVIEW3_VERIFICATION.md", HERE / "BINDINGS_V2/BINDING_REVIEW2_FIXES_AND_SELF_REVIEW.md",
        HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md", HERE / "BINDINGS_V3/UPLOAD_REQUEST.md",
        HERE / "BINDINGS_V3/RAW_LAUNCH_REQUEST.md", HERE / "USER_FIX4_DECISION_VERBATIM_20261108_V1.md"]
METHOD = [HERE / "CODEX_FIX4_VERIFICATION_V1.md", HERE / "CODEX_FIX4_REVIEW_RESPONSE_V1.md"]
IMPLEMENTATION = [
    HERE / "execute_delegated_action_v4.py", HERE / "test_execute_delegated_action_v4.py", HERE / "probe_fixture_v4.py",
    HERE / "BINDINGS_V3/EXECUTOR_V4_TEST_RESULT.json.txt", HERE / "dry_walk_executor_v4.py",
    HERE / "BINDINGS_V3/DRY_WALK_EXECUTOR_V4_RESULT.json.txt",
    HERE / "build_bindings_v3.py", HERE / "BINDINGS_V3/FIELD_DIFF.json", HERE / "BINDINGS_V3/APPROVAL_TEXTS.json",
    HERE / "BINDINGS_V3/raw_task_policy.json", HERE / "BINDINGS_V3/raw_task_spec.json",
    HERE / "DEPLOY_DRAFTS_V5/raw/training_request.json",
    HERE / "readonly_server_probe_v2.py", HERE / "SERVER_PROBES/pre_upload_20261108T0220/stdout.txt",
    HERE / "a4_action_gate_v20.py", HERE / "a4_action_runner_v20.py", HERE / "a4_action_common_v20.py",
    HERE.parents[3] / "tools/update_execution_policy_gate_v8.py",
]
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

Context added by the requester (output format and the user's grading rule only; the checks above are unchanged):
this is the fourth review of the execution binding for two one-shot server actions (bundle upload, detached raw
calibration launch); the gate, runner and common module (chain v20) passed Codex fix4 review and are included only so the
executor's use of them can be checked (the policy writer is included for its write order).
Grading rule adopted by the user on 2026-11-08: an issue that only affects the local label of optional failure
evidence (raw bytes kept, re-judgeable offline) is NON-BLOCKING; server-side writes, authorization scope, success
acceptance and terminal-outcome issues stay BLOCKING. Begin your answer with exactly one line:
VERDICT: PASS or VERDICT: BLOCK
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
        raise SystemExit("usage: send_binding_review_v4.py [--send]")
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
    while (HERE / ("API_BINDING_REVIEW_ATTEMPT%d" % attempt)).exists():
        attempt += 1
    out = HERE / ("API_BINDING_REVIEW_ATTEMPT%d" % attempt)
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
