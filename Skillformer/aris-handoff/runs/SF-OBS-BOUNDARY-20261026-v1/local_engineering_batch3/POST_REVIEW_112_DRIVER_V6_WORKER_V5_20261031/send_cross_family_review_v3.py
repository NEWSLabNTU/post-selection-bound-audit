"""Send the driver v6 / worker v5 review package to the OpenAI Responses API once.

Default is a dry run that only assembles the payload and reports its size.  ``--send``
checks the key and model with a free call, then makes one request with no retry.  The
key is read from the OPENAI_API_KEY environment variable or the user-level Windows
variable.  It is never printed or written.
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
                   "112-driver-v5-worker-v4-openai-api-cross-family.response.md")
PREVIOUS_REVIEW_SHA256 = "3f0bacee9191b0a3d750dabc2200e6c9f37ad76a5c83fc0dfa3333f7d24bc34f"
DESIGN = (HERE.parent / "POST_REVIEW_094_LOCAL_PREPARATION_20261031" /
          "FULL_EXTRACTION_DESIGN_DRAFT_POST094_V8_20261031.md")
# The ARIS experiment-bridge pin for backend=codex: gpt-6-astra at xhigh.
MODEL = "gpt-6-astra"
EFFORT = "xhigh"
MAX_OUTPUT_TOKENS = 40000
URL = "https://api.openai.com/v1/responses"
CODE = {
    "formal_scaleout_driver_v6.py": "37e909ad9e40f5c6b5ca1f351a50b70992e48228293a96c25dcdd00af0fda69f",
    "formal_scaleout_remote_worker_v5.py": "d225915862591667409c6e506dbb9b5e6eafc80d73c7d9932c891c592b0688ec",
}
PACKAGE = ("LOCAL_REPORT.md", "MUTATION_RESULTS.json", "TEST_OUTPUT.txt",
           "driver_v5_to_v6.diff", "worker_v4_to_v5.diff", "test_driver_v5_to_v6.diff",
           "test_worker_v4_to_v5.diff", "test_real_v5_to_v6.diff")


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
    parts, manifest = [(HERE / "REVIEW_PROMPT.md").read_text(encoding="utf-8")], {}
    raw = PREVIOUS_REVIEW.read_bytes()
    if sha(raw) != PREVIOUS_REVIEW_SHA256:
        raise SystemExit("SHA differs, not sending: previous review")
    manifest["PREVIOUS_REVIEW"] = PREVIOUS_REVIEW_SHA256
    parts.append("\n\n===== PREVIOUS_REVIEW (sha256 %s) =====\n%s" % (PREVIOUS_REVIEW_SHA256, raw.decode("utf-8")))
    raw = DESIGN.read_bytes()
    manifest["FULL_EXTRACTION_DESIGN_V8"] = sha(raw)
    parts.append("\n\n===== FULL_EXTRACTION_DESIGN_V8 (sha256 %s) =====\n%s" % (manifest["FULL_EXTRACTION_DESIGN_V8"], raw.decode("utf-8")))
    for name, expected in CODE.items():
        raw = (TOOLS / name).read_bytes()
        if sha(raw) != expected:
            raise SystemExit("SHA differs, not sending: " + name)
        manifest[name] = expected
        parts.append("\n\n===== FILE %s (sha256 %s) =====\n%s" % (name, expected, raw.decode("utf-8")))
    for name in PACKAGE:
        raw = (HERE / name).read_bytes()
        manifest[name] = sha(raw)
        parts.append("\n\n===== FILE %s (sha256 %s) =====\n%s" % (name, manifest[name], raw.decode("utf-8")))
    return "".join(parts), manifest


def main(argv):
    if argv not in ([], ["--send"]):
        raise SystemExit("usage: send_cross_family_review_v3.py [--send]")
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
                      "usage": value.get("usage"),
                      "error": value.get("error")}, indent=1, sort_keys=True))
    if status != 200:
        return 2
    texts = [item["text"] for block in value.get("output", []) if block.get("type") == "message"
             for item in block.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
