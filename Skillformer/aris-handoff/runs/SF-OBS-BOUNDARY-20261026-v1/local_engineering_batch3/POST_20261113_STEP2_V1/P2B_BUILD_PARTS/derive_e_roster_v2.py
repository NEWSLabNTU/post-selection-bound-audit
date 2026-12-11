"""Derive e_roster_v2.py from the frozen e_roster_v1.py (asserted replacements only).
Design: PACKAGE2B_DESIGN_ADDENDUM_V3.md section 3 (design PASS CODEX_REVIEW_ATTEMPT20).
usage: python -I -B derive_e_roster_v2.py <e_roster_v1.py> <out e_roster_v2.py>
"""
import hashlib
import sys
from pathlib import Path

V1_SHA256 = "dc6f6b585f2b35765ef2b96a6a248f8b38dedf7933fa999b24fde771901782a3"  # frozen e_roster_v1
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V1_SHA256, "not the frozen e_roster_v1"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('''# -*- coding: utf-8 -*-
"""The batch-E roster''', '''# -*- coding: utf-8 -*-
"""Batch-E roster, version 2 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 3, design PASS
CODEX_REVIEW_ATTEMPT20). Derived from e_roster_v1 (dc6f6b58..., frozen, still used by the 2a calibration chain) by
asserted replacements (P2B_BUILD_PARTS/derive_e_roster_v2.py). Differences from v1, and nothing else:
- User decision 2026-11-14T10:13:32Z ("补 1e-4 覆盖"; AMENDMENT_REQUEST.md): segment Q1c, branch Q, not lock-gated:
  six rows q full x {raw_waypoint, output_only_frozen_D} x lr 1e-4 x seeds 1001-1003, U updates, role main. It is in
  both Q paths. It is never an input of the Q lock (lock_q_grid_v3 reads Q1 only), and its rows never enter formal
  learning-rate selection, U or B.
- GRIDS["Q1c"] = {main: (1e-4,), joint: ()}; the branch grids Q_A, Q_B, the fallbacks and LOCK_DECISIONS are
  unchanged.
- Plan schema skillformer_e_plan_v3 and roster schema skillformer_e_roster_v2, so a v1-roster tool and a v2-roster
  tool refuse each other's plans by schema.
- The calibration roster (amendment v6.1) is byte-for-byte the same code as v1.

v1 text follows.

The batch-E roster''')
swap('SCHEMA = "skillformer_e_roster_v1"', 'SCHEMA = "skillformer_e_roster_v2"')
swap('PLAN_SCHEMA_E = "skillformer_e_plan_v2"', 'PLAN_SCHEMA_E = "skillformer_e_plan_v3"')
swap('SEGMENTS = {"L": ("L", "Edet"), "Q": ("Q1", "Q2a", "Q2b", "Edet_Qa", "Edet_Qb")}',
     'SEGMENTS = {"L": ("L", "Edet"), "Q": ("Q1", "Q1c", "Q2a", "Q2b", "Edet_Qa", "Edet_Qb")}')
swap('''         "Q1": {"main": Q_A, "joint": Q_JOINT}, "Q2a": {"main": Q_A, "joint": Q_JOINT},''',
     '''         "Q1": {"main": Q_A, "joint": Q_JOINT}, "Q1c": {"main": Q1C_MAIN, "joint": ()},
         "Q2a": {"main": Q_A, "joint": Q_JOINT},''')
swap('''Q_JOINT = (3e-4,)
''', '''Q_JOINT = (3e-4,)
Q1C_MAIN = (1e-4,)  # user decision 2026-11-14: 1e-4 coverage under Q
''')
swap('''PATHS = {"L": (("L", "Edet"),), "Q": (("Q1", "Q2a", "Edet_Qa"), ("Q1", "Q2b", "Edet_Qb"))}''',
     '''PATHS = {"L": (("L", "Edet"),), "Q": (("Q1", "Q1c", "Q2a", "Edet_Qa"), ("Q1", "Q1c", "Q2b", "Edet_Qb"))}''')
swap('''EXPECTED_COUNTS = {"L": 23, "Edet": 3, "Q1": 6, "Q2a": 15,''',
     '''EXPECTED_COUNTS = {"L": 23, "Edet": 3, "Q1": 6, "Q1c": 6, "Q2a": 15,''')
swap('''    "Q1": {"main": 6},
''', '''    "Q1": {"main": 6},
    "Q1c": {"main": 6},
''')
swap('''    if segment == "Q1":
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row("full", head, 1e-3, seed, U, "main"))
        return rows
''', '''    if segment == "Q1":
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row("full", head, 1e-3, seed, U, "main"))
        return rows
    if segment == "Q1c":
        for head in MAIN_HEADS:
            for seed in SEEDS:
                rows.append(_row("full", head, 1e-4, seed, U, "main"))
        return rows
''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
