"""Derive edet_report_v3.py from the frozen edet_report_v2.py (asserted replacements). PACKAGE2B_DESIGN_ADDENDUM_V3.md
sections 5 and 7: roster v2 (plan schema skillformer_e_plan_v3), stage v20's batch schemas (skillformer_stage2_batch_v3
and _result_v3), report schema v3; the release rule (a)-(c) is unchanged.
usage: python -I -B derive_edet_report_v3.py <edet_report_v2.py> <out edet_report_v3.py>
"""
import hashlib
import sys
from pathlib import Path

V2 = "3f4d458282cb859ef2a1d42fe7e477ebf0d3d6e11c0841cb92e525891bc2ae4f"
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V2, "not the frozen edet_report_v2"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('# -*- coding: utf-8 -*-\n"""', '''# -*- coding: utf-8 -*-
"""E-det determinism report, version 3 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7,
design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen edet_report_v2 (3f4d4582...) by
P2B_BUILD_PARTS/derive_edet_report_v3.py. Changes: imports e_roster_v2 (plan schema skillformer_e_plan_v3); reads stage
v20's batch spec and result schemas (skillformer_stage2_batch_v3, skillformer_stage2_batch_result_v3); report schema
skillformer_edet_determinism_report_v3. The release rule is unchanged. The release decides only the lane count:
whether Q2 may proceed at all is edet_triple_state_v1's COMPLETE_VALID (design section 5), never this report alone.

v2 text follows.

''')
swap("import e_roster_v1 as roster\n", "import e_roster_v2 as roster\n")
swap('SCHEMA = "skillformer_edet_determinism_report_v2"', 'SCHEMA = "skillformer_edet_determinism_report_v3"')
swap('SPEC_SCHEMA = "skillformer_stage2_batch_v2"', 'SPEC_SCHEMA = "skillformer_stage2_batch_v3"')
swap('RESULT_SCHEMA = "skillformer_stage2_batch_result_v2"', 'RESULT_SCHEMA = "skillformer_stage2_batch_result_v3"')
swap('"not an E plan v2")', '"not an E plan v3")')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
