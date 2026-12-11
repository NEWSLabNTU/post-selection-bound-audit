#!/usr/bin/env python3
"""CL660: final read-only state check. Prints observed vs expected for: packet digest unchanged, send script digest
unchanged, verdict lines in the review (parsed exactly as send_packet_cl660.py does), no send outputs present."""
import hashlib
from pathlib import Path
here = Path(__file__).resolve().parent.parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
checks = [
    ("packet sha", sha(here / "PACKET_MTR_DETERMINISM_r3.md"), "d3ed241032056680f663ff7e145a2ca54f85c47295e41bbb9eb539c3b5c65e53"),
    ("send script sha", sha(here / "send_packet_cl660.py"), "24701523681cf53b44eb64deabe54252a7d57117afb9ea365b4d89ed7606909d"),
]
review = (here / "PRE_SEND_REVIEW_CL660.md").read_text(encoding="utf-8")
verdicts = [l.strip() for l in review.splitlines() if l.strip().startswith("VERDICT:")]
checks.append(("verdict lines", str(verdicts), str(["VERDICT: REVISE"])))
for name in ("fable.reserved", "fable_response.json", "fable_response.md"):
    checks.append((f"{name} exists", str((here / name).exists()), "False"))
bad = 0
for name, obs, exp in checks:
    ok = obs == exp; bad += not ok
    print(f"{'OK  ' if ok else 'DIFF'} {name}: observed {obs} expected {exp}")
print(f"review sha256 {sha(here / 'PRE_SEND_REVIEW_CL660.md')}")
print(f"SUMMARY checks={len(checks)} diff={bad}")
