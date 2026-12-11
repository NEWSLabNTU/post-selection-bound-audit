"""Recompute digests of the CL839 send outputs and compare with META_CL839.json. Read-only.
Same checks as cl834 verify_r2_outputs.py (46b81285), with CL839 names and packet digest.
Usage: python -I verify_cl839_outputs.py <fable dir>"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
F = Path(sys.argv[1])
h = lambda p: hashlib.sha256((F / p).read_bytes()).hexdigest()
meta = json.loads((F / "META_CL839.json").read_text(encoding="utf-8"))
packet = Path(F.parent, "PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md").read_bytes()
body = packet[: packet.index(b"\n```claims") + 1]
raw = json.loads((F / "RESPONSE_CL839.raw.json").read_text(encoding="utf-8"))
answer = "".join(b.get("text", "") for b in raw["content"] if b.get("type") == "text").encode("utf-8")
checks = [
    ("REQUEST sha == META", h("REQUEST_CL839.txt"), meta["request_body_sha256"]),
    ("REQUEST == packet head before claims fence", h("REQUEST_CL839.txt"), hashlib.sha256(body).hexdigest()),
    ("packet sha", hashlib.sha256(packet).hexdigest(), "7592a4579e4d9a82d3c3bbaf1252e3c60e597c30a1fce9036d920a4da20633a8"),
    ("params sha == META", h("REQUEST_CL839.params.json"), meta["params_sha256"]),
    ("params user content == REQUEST",
     json.loads((F / "REQUEST_CL839.params.json").read_text(encoding="utf-8"))["messages"][0]["content"].encode("utf-8") == (F / "REQUEST_CL839.txt").read_bytes(), True),
    ("RESPONSE md sha == META", h("RESPONSE_CL839.md"), meta["response_md_sha256"]),
    ("RESPONSE md == text blocks of raw", (F / "RESPONSE_CL839.md").read_bytes() == answer, True),
    ("raw sha == META", h("RESPONSE_CL839.raw.json"), meta["response_raw_sha256"]),
    ("stop_reason", raw["stop_reason"], "end_turn"),
    ("model", raw["model"], "claude-fable-5-2"),
]
ok = 0
for label, obs, exp in checks:
    good = obs == exp
    ok += good
    print(f"{'OK  ' if good else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}")
print(f"SUMMARY checks {len(checks)} ok {ok}")
