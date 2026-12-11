"""Send the calib02 evidence review package to the OpenAI Responses API once.

Default is a dry run that only assembles the payload and reports its size.  ``--send``
checks the key and model with a free call, then makes one request with no retry.  The
key is read from the OPENAI_API_KEY environment variable or the user-level Windows
variable.  It is never printed or written.  Files are pinned in FILE_MANIFEST.txt.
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
B = HERE.parent.parent
R = B.parent
L = R / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031"
TOOLS = R.parents[2] / "tools"
PREVIOUS_REVIEW = (R.parents[3] / ".aris" / "traces" / "experiment-bridge" / "2026-10-27_run02" /
                   "135-calib01-evidence-recheck-aris-config-cross-family.response.md")
PREVIOUS_REVIEW_SHA256 = "5ab76957a0c82a3059f45b96d33a0d4ccc5855ea9062f05746bd73763b2711cb"
MODEL = "gpt-6-astra"
EFFORT = "xhigh"
MAX_OUTPUT_TOKENS = 40000
URL = "https://api.openai.com/v1/responses"
C = B / "calib02"
A = C / "BATCH_EXTRACT_ATTEMPT1"
PARENTS = ["2021.06.14.13.29.49_veh-16", "2021.09.30.07.54.03_veh-50"]
FILES = [B / "BATCH_EXECUTION_REQUEST_V4.md", C / "CONTROL_UPLOAD_ACCEPTANCE_REPORT.md", C / "BATCH_EXTRACT_ACCEPTANCE_REPORT.md", C / "batch_spec.json", C / "HOLD_TEXT.txt",
         C / "CONTROL_UPLOAD_APPROVAL_TEXT.txt", C / "BATCH_EXTRACT_APPROVAL_TEXT.txt", C / "APPROVAL_RECEIVED_AT.txt", C / "CONTROL_UPLOAD_RUNNER_START_AT.txt", C / "BATCH_EXTRACT_RUNNER_START_AT.txt",
         HERE / "RELEASE_TEXT.txt", C / "bundle" / "plan.json", A / "batch_summary.json"]
for index, parent in enumerate(PARENTS, 1):
    attempt = A / ("%03d_%s_calib02-%s" % (index, parent, parent))
    FILES += [C / "bundle" / parent / "worker_request.json", C / "bundle" / parent / "extraction_request.json", C / "bundle" / parent / "control_policy.json",
              attempt / "limits.json", attempt / "handshake_timing.json", attempt / "worker_argv.json", attempt / "worker.stderr.bin", attempt / "worker.stdout.bin", attempt / "parent_receipt.json"]
FILES += sorted(item for item in (C / "CONTROL_UPLOAD_ATTEMPT1").iterdir() if item.is_file())
FILES += sorted(item for item in C.iterdir() if item.name.endswith(("_audit.json", "_approval.json")))
L0 = B / "ledgers" / "V0"
FILES += sorted(L0.glob("transition_*.json")) + [L0 / "ledger_plan.json"] + sorted(L0.glob("ledger_revision_*.json"))
FILES += [HERE / "EVIDENCE_RECHECK.txt", HERE / "verify_calib02.py", HERE / "GRID_RECHECK.txt", HERE / "tail_check2.py", TOOLS / "formal_scaleout_driver_v11.py",
          TOOLS / "formal_data_extract_v3.py", TOOLS / "lab_timeline_probe_v2.py",
          R / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031" / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json"]
HOST = re.compile(r"[A-Za-z0-9_.-]+@[0-9]{1,3}(?:\.[0-9]{1,3}){3}")
ADDRESS = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
FORBIDDEN = re.compile(r"sk-[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY|id_(?:ed25519|rsa|ecdsa)")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def elide_bodies(text):
    def short(match):
        return "%s<base64 body of %d characters elided>\n%s" % (match.group(1), len(match.group(2)), match.group(3))
    return re.sub(r"(<<'SKILLFORMER_END_OF_FILE'\n)(.*?)(^SKILLFORMER_END_OF_FILE$)", short, text, flags=re.M | re.S)


def redacted(raw):
    return HOST.sub("<SERVER_USER_AT_HOST>", raw.decode("utf-8", "replace"))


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
    request = urllib.request.Request(URL.rsplit("/", 1)[0] + "/models/" + MODEL, headers={"Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            if response.status != 200:
                raise SystemExit("key/model check returned %s; nothing sent" % response.status)
    except urllib.error.HTTPError as exc:
        raise SystemExit("key/model check returned HTTP %s; nothing sent" % exc.code)


def assemble():
    parts, manifest = [(HERE / "REVIEW_PROMPT_EVIDENCE_V1.md").read_text(encoding="utf-8")], {}

    def add(title, raw, text):
        manifest[title] = sha(raw)
        parts.append("\n\n===== %s (%d bytes, sha256 of the file %s) =====\n%s" % (title, len(raw), sha(raw), text))

    raw = PREVIOUS_REVIEW.read_bytes()
    if sha(raw) != PREVIOUS_REVIEW_SHA256:
        raise SystemExit("SHA differs, not sending: previous review")
    add("PREVIOUS_REVIEW", raw, raw.decode("utf-8"))
    for path in FILES:
        raw = path.read_bytes()
        add(str(path.relative_to(C)) if C in path.parents else path.name, raw, redacted(raw))
    text = "".join(parts)
    if ADDRESS.search(text) or FORBIDDEN.search(text):
        found = (ADDRESS.search(text) or FORBIDDEN.search(text)).group(0)
        raise SystemExit("an address or secret shape is in the package, not sending: shape length %d" % len(found))
    return text, manifest


def main(argv):
    if argv not in ([], ["--send"]):
        raise SystemExit("usage: send_cross_family_review_evidence_v1.py [--send]")
    text, manifest = assemble()
    record = {"model": MODEL, "reasoning_effort": EFFORT, "max_output_tokens": MAX_OUTPUT_TOKENS, "store": False,
              "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if not argv:
        print(json.dumps({"mode": "dry-run", "model": MODEL, "reasoning_effort": EFFORT, "input_characters": len(text), "files": len(manifest)}, indent=1, sort_keys=True))
        return 0
    key = read_key()
    preflight(key)
    out = HERE / "API_REVIEW_ATTEMPT1"
    out.mkdir()  # Refuses to run a second time over an existing attempt.
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "INPUT.txt").write_bytes(text.encode("utf-8"))
    body = json.dumps({"model": MODEL, "input": text, "store": False, "reasoning": {"effort": EFFORT},
                       "max_output_tokens": MAX_OUTPUT_TOKENS}).encode("utf-8")
    request = urllib.request.Request(URL, data=body, method="POST", headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=3000) as response:
            status, raw = response.status, response.read()
    except urllib.error.HTTPError as exc:
        status, raw = exc.code, exc.read()
    (out / "RESPONSE_RAW.json").write_bytes(raw)
    value = json.loads(raw)
    print(json.dumps({"http_status": status, "model": value.get("model"), "status": value.get("status"), "reasoning": value.get("reasoning"),
                      "usage": value.get("usage"), "error": value.get("error")}, indent=1, sort_keys=True))
    if status != 200:
        return 2
    texts = [item["text"] for block in value.get("output", []) if block.get("type") == "message"
             for item in block.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
