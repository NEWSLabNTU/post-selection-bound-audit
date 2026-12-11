# -*- coding: utf-8 -*-
"""(v2 follow-up, 2026-11-08: section 5 only, after ATTEMPT1 stopped at the 40,000-token output limit;
same files plus the follow-up prompt and the truncated answer, max_output_tokens 100,000.)
Send the raw-instability consultation package to the OpenAI Responses API once.

Default is a dry run that assembles the payload and reports its size and file SHAs.
``--send`` makes exactly one request with no retry and writes into a new, exclusive
ATTEMPT directory.  The key is read from OPENAI_API_KEY (process or user-level Windows
environment); it is never printed or written.  Optional ``--extra <file>`` appends one
additional local evidence file (for example the zeroed-step log analysis) and pins it.
Model and effort follow the ARIS research-review constants (gpt-6-astra, ultra).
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
ROOT = HERE.parents[3]          # aris-handoff
BATCH = HERE.parent             # local_engineering_batch3
DIAG = BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1"
ANA = BATCH / "POST_20261108_RAW_FAILURE_ANALYSIS_V1"
PREV = BATCH / "POST_20261107_EXTERNAL_CONSULT_V1"
R3 = BATCH / "POST_20261108_STABILIZED_DEPLOY_V1/A4_ACTIONS/a4_raw_readback_20261108_v1/ATTEMPT1/RETURNED"
BUNDLE = BATCH / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V2/bundle"
MODEL = "gpt-6-astra"
# ARIS research-review pins `ultra` (Codex CLI deep-audit tier, above xhigh). The Responses
# API rejected `ultra` on ATTEMPT1 (HTTP 400, unprocessed); its highest level is `max`.
EFFORT = "max"
MAX_OUTPUT_TOKENS = 100000
URL = "https://api.openai.com/v1/responses"
FILES = [
    HERE / "CONSULT_FOLLOWUP_PROMPT_V2.md",
    HERE / "CONSULT_PROMPT_V2.md",
    ROOT / "idea-stage/docs/research_contract.md",
    HERE / "PREREG_EXCERPT_V2.json",
    ANA / "RAW_FAILURE_ANALYSIS_V1.md",
    ANA / "ANALYSIS_RESULT_V1.json",
    ANA / "analyze_raw_failures_v1.py",
    PREV / "API_CONSULT_ATTEMPT2/RESPONSE_TEXT.md",
    PREV / "CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md",
    BATCH / "POST_20261107_STABILIZATION_V1/AMENDMENT_ENTRY_EXCERPT_V1.md",
    DIAG / "CLAUDE_RAW_REPLAY_DIAGNOSIS_V1.md",
    DIAG / "A4_ACTIONS/a4_raw_replay_readback_20261107_v2/ATTEMPT2/RETURNED/replay/diag.json",
    BATCH / "POST_20261106_DETACHED_LAUNCH_V1/A4_ACTIONS/a4_raw_diag_readback_20261107_v1/ATTEMPT1/RETURNED/progress/progress.jsonl",
    HERE / "R2_ZEROED_EXCERPT_V1.jsonl",
    R3 / "training/prefix/prefix_curve.json",
    HERE / "R3_LOSS_COMPACT_V1.csv",
    R3 / "training/gradient_norm_rescaled.jsonl",
    BUNDLE / "formal_s6_train_v5.py",
    BUNDLE / "formal_s6_train_v2.py",
    BUNDLE / "formal_native_model_v3.py",
    BUNDLE / "formal_native_model_v2.py",
    BUNDLE / "model_utils.py",
    BUNDLE / "model_fourier.py",
    ROOT / "audit/source-text/current-wayformer-wayformer.py",
    ROOT / "audit/source-text/batch1_approved_source/config/wayformer.1.json",
    HERE / "API_CONSULT_ATTEMPT1/RESPONSE_TEXT.md",
]
HOST = re.compile(r"[A-Za-z0-9_.-]+@[0-9]{1,3}(?:\.[0-9]{1,3}){3}")
ADDRESS = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
FORBIDDEN = re.compile(r"sk-[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY|id_(?:ed25519|rsa|ecdsa)")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_key():
    key = os.environ.get("OPENAI_API_KEY")
    if not key and os.name == "nt":
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
            key = winreg.QueryValueEx(handle, "OPENAI_API_KEY")[0]
    if not key:
        raise SystemExit("OPENAI_API_KEY is not set")
    return key


def assemble(extra):
    files = list(FILES) + ([Path(extra).resolve()] if extra else [])
    parts, manifest = [], {}
    for path in files:
        raw = path.read_bytes()
        text = raw.decode("utf-8", "replace")
        if FORBIDDEN.search(text):
            raise SystemExit("credential-like content found, not sending: " + path.name)
        text = ADDRESS.sub("<ADDRESS>", HOST.sub("<USER_AT_HOST>", text))
        manifest[str(path)] = sha(raw)
        label = ("PROMPT" if path.name == "CONSULT_FOLLOWUP_PROMPT_V2.md" else "ORIGINAL_REQUEST" if path.name == "CONSULT_PROMPT_V2.md"
                 else "PREVIOUS_RESPONSE" if path.parent.name == "API_CONSULT_ATTEMPT1" else "FILE")
        parts.append("\n\n===== %s %s (sha256 %s) =====\n%s" % (label, path.name, manifest[str(path)], text))
    return "".join(parts).lstrip(), manifest


def main(argv):
    extra = None
    if argv[:1] == ["--extra"] or argv[1:2] == ["--extra"]:
        idx = argv.index("--extra")
        extra = argv[idx + 1]
        argv = argv[:idx] + argv[idx + 2:]
    if argv not in ([], ["--send"]):
        raise SystemExit("usage: send_external_consult_v2_followup.py [--send] [--extra FILE]")
    text, manifest = assemble(extra)
    record = {"model": MODEL, "reasoning_effort": EFFORT, "max_output_tokens": MAX_OUTPUT_TOKENS,
              "store": False, "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")),
              "files": manifest, "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if not argv:
        print(json.dumps({**record, "mode": "dry-run"}, indent=1, sort_keys=True))
        return 0
    key = read_key()
    attempt = 1
    while (HERE / ("API_CONSULT_FOLLOWUP_ATTEMPT%d" % attempt)).exists():
        attempt += 1
    out = HERE / ("API_CONSULT_FOLLOWUP_ATTEMPT%d" % attempt)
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
    texts = [item["text"] for block in value.get("output", []) if block.get("type") == "message"
             for item in block.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
