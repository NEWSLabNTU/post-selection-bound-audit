"""Send the driver v10 / worker v9 / supervisor v7 review package to the OpenAI Responses API once.

Default is a dry run that only assembles the payload and reports its size.  ``--send``
checks the key and model with a free call, then makes one request with no retry.  The
key is read from the OPENAI_API_KEY environment variable or the user-level Windows
variable.  It is never printed or written.  Files are pinned in FILE_MANIFEST.txt.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
PREVIOUS_REVIEW = (HERE.parents[4] / ".aris" / "traces" / "experiment-bridge" / "2026-10-27_run02" /
                   "117-driver-v9-worker-v9-aris-config-cross-family.response.md")
PREVIOUS_REVIEW_SHA256 = "06e462901604d2ef4400190bbe4f533133d51bdfbbdfb18060e77f01db395b6a"
DESIGN = (HERE.parent / "POST_REVIEW_094_LOCAL_PREPARATION_20261031" /
          "FULL_EXTRACTION_DESIGN_DRAFT_POST094_V8_20261031.md")
# The ARIS experiment-bridge pin for backend=codex: gpt-6-astra at xhigh.
MODEL = "gpt-6-astra"
EFFORT = "xhigh"
MAX_OUTPUT_TOKENS = 40000
URL = "https://api.openai.com/v1/responses"
TOOL_FILES = ("formal_scaleout_driver_v10.py", "formal_scaleout_remote_worker_v9.py",
              "proc_io_supervisor_v7.py", "server_clock_measure_v2.py", "formal_parent_receipt_v3.py",
              "formal_extraction_ledger_v2.py", "formal_data_extract_v5.py", "formal_data_boundary_v5.py",
              "formal_data_boundary_v3.py", "test_formal_scaleout_driver_v10.py",
              "test_formal_scaleout_remote_worker_v9.py", "test_formal_scaleout_worker_v9_real_chain_supervisor_v7.py",
              "test_proc_io_supervisor_v7.py", "test_proc_io_supervisor_v7_stale_live.py",
              "test_server_clock_measure_v4.py", "test_formal_scaleout_v10_real_reports.py")
PACKAGE = ("LOCAL_REPORT.md", "MUTATION_RESULTS.json", "MUTATION_SUPERVISOR_RERUN.json", "TEST_OUTPUT.txt",
           "supervisor_v6_to_v7.diff", "driver_v9_to_v10.diff")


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


def preflight(key):
    """Check the key and model with a free listing call, before any file content is sent."""
    if not key.startswith("sk-"):
        raise SystemExit("OPENAI_API_KEY does not look like a secret key (expected prefix sk-); nothing sent")
    request = urllib.request.Request(URL.rsplit("/", 1)[0] + "/models/" + MODEL,
                                     headers={"Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            if response.status != 200:
                raise SystemExit("key/model check returned %s; nothing sent" % response.status)
    except urllib.error.HTTPError as exc:
        raise SystemExit("key/model check returned HTTP %s; nothing sent" % exc.code)


def assemble():
    pins = dict(line.split()[::-1] for line in (HERE / "FILE_MANIFEST.txt").read_text(encoding="ascii").splitlines())
    parts, manifest = [(HERE / "REVIEW_PROMPT.md").read_text(encoding="utf-8")], {}
    raw = PREVIOUS_REVIEW.read_bytes()
    if sha(raw) != PREVIOUS_REVIEW_SHA256:
        raise SystemExit("SHA differs, not sending: previous review")
    manifest["PREVIOUS_REVIEW"] = PREVIOUS_REVIEW_SHA256
    parts.append("\n\n===== PREVIOUS_REVIEW (sha256 %s) =====\n%s" % (PREVIOUS_REVIEW_SHA256, raw.decode("utf-8")))
    raw = DESIGN.read_bytes()
    manifest["FULL_EXTRACTION_DESIGN_V8"] = sha(raw)
    parts.append("\n\n===== FULL_EXTRACTION_DESIGN_V8 (sha256 %s) =====\n%s" % (manifest["FULL_EXTRACTION_DESIGN_V8"], raw.decode("utf-8")))
    for name in TOOL_FILES:
        raw = (TOOLS / name).read_bytes()
        if sha(raw) != pins.get(name):
            raise SystemExit("SHA differs, not sending: " + name)
        manifest[name] = pins[name]
        parts.append("\n\n===== FILE %s (sha256 %s) =====\n%s" % (name, pins[name], raw.decode("utf-8")))
    for name in PACKAGE:
        raw = (HERE / name).read_bytes()
        manifest[name] = sha(raw)
        parts.append("\n\n===== FILE %s (sha256 %s) =====\n%s" % (name, manifest[name], raw.decode("utf-8", "replace")))
    return "".join(parts), manifest


def main(argv):
    if argv not in ([], ["--send"]):
        raise SystemExit("usage: send_cross_family_review_v8.py [--send]")
    text, manifest = assemble()
    record = {"model": MODEL, "reasoning_effort": EFFORT,
              "max_output_tokens": MAX_OUTPUT_TOKENS, "store": False,
              "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")),
              "files": manifest, "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if not argv:
        print(json.dumps({**record, "mode": "dry-run"}, indent=1, sort_keys=True))
        return 0
    key = read_key()
    preflight(key)
    out = HERE / "API_REVIEW_ATTEMPT1"
    out.mkdir()  # Refuses to run a second time over an existing attempt.
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "INPUT.txt").write_bytes(text.encode("utf-8"))
    body = json.dumps({"model": MODEL, "input": text, "store": False,
                       "reasoning": {"effort": EFFORT},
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
    print(json.dumps({"http_status": status, "model": value.get("model"),
                      "status": value.get("status"), "reasoning": value.get("reasoning"),
                      "usage": value.get("usage"), "error": value.get("error")},
                     indent=1, sort_keys=True))
    if status != 200:
        return 2
    texts = [item["text"] for block in value.get("output", []) if block.get("type") == "message"
             for item in block.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
