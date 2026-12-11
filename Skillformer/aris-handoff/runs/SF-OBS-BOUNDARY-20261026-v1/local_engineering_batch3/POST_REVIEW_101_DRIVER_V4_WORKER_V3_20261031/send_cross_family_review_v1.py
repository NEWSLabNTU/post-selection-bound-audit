"""Send the driver v4 / worker v3 review package to the OpenAI Responses API once.

Default is a dry run that only assembles the payload and reports its size.  ``--send``
makes one request with no retry.  The key is read from the OPENAI_API_KEY environment
variable or the user-level Windows variable.  It is never printed or written.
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
MODEL = "gpt-6.1-sol"
MAX_OUTPUT_TOKENS = 30000
URL = "https://api.openai.com/v1/responses"
CODE = {
    "formal_scaleout_driver_v4.py": "0df0f6af6eb3fca3ce60f07a079d170250245a46c5149f39ca82279bff04859f",
    "formal_scaleout_remote_worker_v3.py": "d37c16f9130f6c8c0425dc12aaa292f99c633aad3f481d286773ba609485e414",
    "test_formal_scaleout_driver_v4.py": "58e85073647d96813e6c0a5a0c3644df9269eedbb564507603ca0b8c8cf89a09",
    "test_formal_scaleout_remote_worker_v3.py": "5f2106b4ebac8131defdc92e347ae5360a807adeb17bfd52e58e4c5e2f3616c6",
    "test_formal_scaleout_v4_real_reports.py": "a8edb0f3ede63b15a6e4e80d3b1a1a06a37db50712d2ba2f937ebbf8b04600e7",
}
PACKAGE = ("LOCAL_REPORT.md", "MUTATION_RESULTS.json", "TEST_OUTPUT.txt",
           "driver_v3_to_v4.diff", "worker_v2_to_v3.diff")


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
    if not (argv == [] or (len(argv) == 2 and argv[0] == "--send" and argv[1].isdigit()
                           and int(argv[1]) >= 2)):
        raise SystemExit("usage: send_cross_family_review_v1.py [--send ATTEMPT]")
    text, manifest = assemble()
    record = {"model": MODEL, "max_output_tokens": MAX_OUTPUT_TOKENS, "store": False,
              "input_characters": len(text), "input_sha256": sha(text.encode("utf-8")),
              "files": manifest, "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if not argv:
        print(json.dumps({**record, "mode": "dry-run"}, indent=1, sort_keys=True))
        return 0
    key = read_key()
    preflight(key)
    out = HERE / ("API_REVIEW_ATTEMPT" + argv[1])
    out.mkdir()  # Refuses to run a second time over an existing attempt.
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "INPUT.txt").write_bytes(text.encode("utf-8"))
    body = json.dumps({"model": MODEL, "input": text, "store": False,
                       "max_output_tokens": MAX_OUTPUT_TOKENS}).encode("utf-8")
    request = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=900) as response:
            status, raw = response.status, response.read()
    except urllib.error.HTTPError as exc:
        status, raw = exc.code, exc.read()
    (out / "RESPONSE_RAW.json").write_bytes(raw)
    value = json.loads(raw)
    print(json.dumps({"http_status": status, "model": value.get("model"),
                      "status": value.get("status"), "usage": value.get("usage"),
                      "error": value.get("error")}, indent=1, sort_keys=True))
    if status != 200:
        return 2
    texts = [item["text"] for block in value.get("output", []) if block.get("type") == "message"
             for item in block.get("content", []) if item.get("type") == "output_text"]
    (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
