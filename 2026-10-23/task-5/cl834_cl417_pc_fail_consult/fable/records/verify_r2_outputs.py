"""Recompute digests of the r2 send outputs and compare with META_r2.json. Read-only.
Usage: python -I verify_r2_outputs.py <fable dir>"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
F = Path(sys.argv[1])
h = lambda p: hashlib.sha256((F / p).read_bytes()).hexdigest()
meta = json.loads((F / "META_r2.json").read_text(encoding="utf-8"))
packet = Path(F.parent, "PACKET_CL834_CL417_PC_FAIL_r2.md").read_bytes()
body = packet[: packet.index(b"\n```claims") + 1]
raw = json.loads((F / "RESPONSE_r2.raw.json").read_text(encoding="utf-8"))
answer = "".join(b.get("text", "") for b in raw["content"] if b.get("type") == "text").encode("utf-8")
checks = [
    ("REQUEST_r2.txt sha == META", h("REQUEST_r2.txt"), meta["request_body_sha256"]),
    ("REQUEST_r2.txt == packet head before claims fence", h("REQUEST_r2.txt"), hashlib.sha256(body).hexdigest()),
    ("packet sha", hashlib.sha256(packet).hexdigest(), "56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c"),
    ("params sha == META", h("REQUEST_r2.params.json"), meta["params_sha256"]),
    ("params user content == REQUEST_r2.txt",
     json.loads((F / "REQUEST_r2.params.json").read_text(encoding="utf-8"))["messages"][0]["content"].encode("utf-8") == (F / "REQUEST_r2.txt").read_bytes(), True),
    ("RESPONSE_r2.md sha == META", h("RESPONSE_r2.md"), meta["response_md_sha256"]),
    ("RESPONSE_r2.md == text blocks of raw", (F / "RESPONSE_r2.md").read_bytes() == answer, True),
    ("raw sha == META", h("RESPONSE_r2.raw.json"), meta["response_raw_sha256"]),
    ("stop_reason", raw["stop_reason"], "end_turn"),
    ("model", raw["model"], "claude-fable-5-2"),
]
ok = 0
for label, obs, exp in checks:
    good = obs == exp
    ok += good
    print(f"{'OK  ' if good else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}")
print(f"SUMMARY checks {len(checks)} ok {ok}")
