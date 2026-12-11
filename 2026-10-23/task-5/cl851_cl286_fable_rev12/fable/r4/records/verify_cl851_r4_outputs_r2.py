"""Recompute digests of the CL851 r4 send outputs and compare with META_CL851_r4.json. Read-only.
r2 of verify_cl851_r4_outputs.py (7e54ef7a). Reason: in r1 the sed edit that should append appendix A r2 to the
expected request did not apply (its line 14 used the packet head alone), so check 2 compared against the wrong
expectation. Only that expectation changes here; the same 10 checks, same expected META values.
Usage: python -I verify_cl851_r4_outputs_r2.py <fable/r4 dir>"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
F = Path(sys.argv[1])
h = lambda p: hashlib.sha256((F / p).read_bytes()).hexdigest()
meta = json.loads((F / "META_CL851_r4.json").read_text(encoding="utf-8"))
packet = Path(F.parent.parent, "PACKET_CL851_REV12_CAPACITY_r4.md").read_bytes()
appendix = Path(F.parent.parent, "APPENDIX_A_CL851_r2.md").read_bytes()
body = packet[: packet.index(b"\n```claims") + 1] + appendix
raw = json.loads((F / "RESPONSE_CL851_r4.raw.json").read_text(encoding="utf-8"))
answer = "".join(b.get("text", "") for b in raw["content"] if b.get("type") == "text").encode("utf-8")
checks = [
    ("REQUEST sha == META", h("REQUEST_CL851_r4.txt"), meta["request_body_sha256"]),
    ("REQUEST == packet head before claims fence + appendix A r2", h("REQUEST_CL851_r4.txt"), hashlib.sha256(body).hexdigest()),
    ("packet sha", hashlib.sha256(packet).hexdigest(), "d39614e69665ee70bcd81bebb10d2009f3c2fb587847c451b06c13c86d98bddc"),
    ("appendix sha", hashlib.sha256(appendix).hexdigest(), "dbb896438ae08a09e8153f3634bcece85623e434ff8fd71e5e90b2fbe7136a8f"),
    ("params sha == META", h("REQUEST_CL851_r4.params.json"), meta["params_sha256"]),
    ("params user content == REQUEST",
     json.loads((F / "REQUEST_CL851_r4.params.json").read_text(encoding="utf-8"))["messages"][0]["content"].encode("utf-8") == (F / "REQUEST_CL851_r4.txt").read_bytes(), True),
    ("RESPONSE md sha == META", h("RESPONSE_CL851_r4.md"), meta["response_md_sha256"]),
    ("RESPONSE md == text blocks of raw", (F / "RESPONSE_CL851_r4.md").read_bytes() == answer, True),
    ("raw sha == META", h("RESPONSE_CL851_r4.raw.json"), meta["response_raw_sha256"]),
    ("stop_reason", raw["stop_reason"], "end_turn"),
    ("model", raw["model"], "claude-fable-5-2"),
]
ok = 0
for label, obs, exp in checks:
    good = obs == exp
    ok += good
    print(f"{'OK  ' if good else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}")
print(f"SUMMARY checks {len(checks)} ok {ok}")
