"""Derive formal_eng_coverage_run_v3.py from the frozen formal_eng_coverage_run_v2.py (asserted replacements).
PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7: imports roster v2, schema v2, lock v3 (gates v3 in the closure); E plans
(skillformer_e_plan_v3) only; the calibration plan kind stays with entry v2 / stage v19; Q1c is not lock-gated (roster
v2's SEGMENT_LOCK is unchanged); the joint gating is unchanged.
usage: python -I -B derive_entry_v3.py <formal_eng_coverage_run_v2.py> <out formal_eng_coverage_run_v3.py>
"""
import hashlib
import sys
from pathlib import Path

V2 = "a96db35cb365e432d9bbbecf5f4f377d858200393db5d5529742cefb875ec97a"
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V2, "not the frozen entry v2"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('# -*- coding: utf-8 -*-\n"""', '''# -*- coding: utf-8 -*-
"""Dedicated gate for one run of batch E, version 3 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7,
design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen entry v2 (a96db35c...) by
P2B_BUILD_PARTS/derive_entry_v3.py. Changes, and nothing else:
- imports e_roster_v2, e_attempt_schema_v2 and lock_q_grid_v3; ENTRY_FILES names them and eng_gates_v3;
- E plans only (schema skillformer_e_plan_v3, roster v2 with segment Q1c, not lock-gated). A calibration plan is
  refused: the pre-U calibration batch stays with entry v2 and stage v19 (package 2a, frozen);
- runs execute only through stage v20 run-one.
The U approval (u_approval_check_v2), the lock binding check, the joint gating and the common gate are unchanged.

v2 text follows.

''')
swap("import e_attempt_schema_v1 as sch\nimport e_roster_v1 as roster\nimport lock_q_grid_v2 as qlock\n",
     "import e_attempt_schema_v2 as sch\nimport e_roster_v2 as roster\nimport lock_q_grid_v3 as qlock\n")
swap('''ENTRY_FILES = ("formal_eng_coverage_run_v2.py", "u_approval_check_v2.py", "e_roster_v1.py", "e_attempt_schema_v1.py",
               "lock_q_grid_v2.py", "eng_gates_v2.py")''',
     '''ENTRY_FILES = ("formal_eng_coverage_run_v3.py", "u_approval_check_v2.py", "e_roster_v2.py", "e_attempt_schema_v2.py",
               "lock_q_grid_v3.py", "eng_gates_v3.py")''')
swap('''    roster_sha = hashlib.sha256((here / "e_roster_v1.py").read_bytes()).hexdigest()''',
     '''    roster_sha = hashlib.sha256((here / "e_roster_v2.py").read_bytes()).hexdigest()''')
swap('''    if plan.get("schema") == roster.PLAN_SCHEMA_E:
        identity = _e_gate(scope, plan_raw, plan_sha256, plan)
    else:
        require(plan.get("schema") == roster.PLAN_SCHEMA_UCAL, "unknown plan schema")
        identity = _ucal_gate(scope, plan_sha256, plan)''',
     '''    require(plan.get("schema") == roster.PLAN_SCHEMA_E,
            "entry v3 serves batch-E plans (skillformer_e_plan_v3) only; the calibration batch uses entry v2")
    identity = _e_gate(scope, plan_raw, plan_sha256, plan)''')
swap('''    """NB(b): no standalone execution route. Runs execute only through stage v19 run-one, which carries the startup GPU
    evidence and admission control."""
    print("formal_eng_coverage_run_v2 is a gate only; batch E and the calibration batch execute only through "
          "a4_remote_stage_v19 run-one", file=sys.stderr)''',
     '''    """NB(b): no standalone execution route. Runs execute only through stage v20 run-one, which carries the startup GPU
    evidence and admission control."""
    print("formal_eng_coverage_run_v3 is a gate only; batch E executes only through a4_remote_stage_v20 run-one",
          file=sys.stderr)''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
