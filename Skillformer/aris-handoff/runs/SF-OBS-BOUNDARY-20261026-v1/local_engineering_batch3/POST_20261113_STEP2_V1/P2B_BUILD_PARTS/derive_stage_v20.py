"""Derive a4_remote_stage_v20.py from the frozen a4_remote_stage_v19.py (asserted replacements).
PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7 (design PASS CODEX_REVIEW_ATTEMPT20). The closure pins of the five
changed E modules are computed here from the P2B files, so re-run this script after any change to them.
usage: python -I -B derive_stage_v20.py <a4_remote_stage_v19.py> <P2B folder> <out a4_remote_stage_v20.py>
"""
import hashlib
import sys
from pathlib import Path

V19 = "6d04f3449188635969c4da7d96dd1b95267dcfe91376f6f66cbdc3193632edc4"
src, p2b, dst = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V19, "not the frozen stage v19"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


def pin(name):
    return hashlib.sha256((p2b / name).read_bytes()).hexdigest()


swap('# -*- coding: utf-8 -*-\n"""Authenticated entry for step-2 batches (stage v19, stage name `stage2_batch`); derived from stage v18.\n',
     '''# -*- coding: utf-8 -*-
"""Authenticated entry for batch E (stage v20, stage name `stage2_batch`); derived from the frozen stage v19 (6d04f344...)
by P2B_BUILD_PARTS/derive_stage_v20.py (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7, design
PASS CODEX_REVIEW_ATTEMPT20). Stage v19 stays frozen and in use for the pre-U calibration batch.

v20 changes, and nothing else:
- Closure: entry v3, lock_q_grid_v3 and eng_gates_v3 replace entry v2, lock v2 and gates v2; e_roster_v2 and
  e_attempt_schema_v2 join e_roster_v1 and e_attempt_schema_v1, which the unchanged u_approval_check_v2 imports;
  every import of the replaced modules follows.
- Purpose engineering_coverage_E only, plan schema skillformer_e_plan_v3; the calibration purpose stays with v19.
  Schemas skillformer_stage2_batch_v3 / _state_v3 / _result_v3.
- Parallelism (user decision 2026-11-14T10:13:32Z, "只 E-det 并行，其余串行"): the E-det pair at max_parallel 2 with
  edet_pair_parallel_authorized (as v19); any other batch at max_parallel 2 only for segments Q2a/Q2b and only when
  every run's authorization carries the same e_two_lane_triple_state_sha256 (the local COMPLETE_VALID triple state
  with release 2, edet_triple_state_v1; local check authoritative, server checks consistency). Q1 and Q1c run at 1.
The E-nf purpose (C10, enf_readonly_eval) is a later stage version; its counting core is P2B/enf_count_v1.py.

v19 text follows.

Authenticated entry for step-2 batches (stage v19, stage name `stage2_batch`); derived from stage v18.
''')
# replaced: entry v2, lock v2 and gates v2 leave the closure. Kept beside their successors: e_roster_v1 and
# e_attempt_schema_v1, which the unchanged u_approval_check_v2 imports (241 test t241p2b2 found the missing import).
for old, new, keep in (("formal_eng_coverage_run_v2.py", "formal_eng_coverage_run_v3.py", False),
                       ("e_roster_v1.py", "e_roster_v2.py", True),
                       ("e_attempt_schema_v1.py", "e_attempt_schema_v2.py", True),
                       ("lock_q_grid_v2.py", "lock_q_grid_v3.py", False), ("eng_gates_v2.py", "eng_gates_v3.py", False)):
    line_start = '    "%s": "' % old
    i = t.index(line_start)
    j = t.index('",\n', i)
    assert t.count(line_start) == 1
    if keep:
        t = t[:j + 3] + '    "%s": "%s",\n' % (new, pin(new)) + t[j + 3:]
    else:
        t = t[:i] + '    "%s": "%s' % (new, pin(new)) + t[j:]
swap('SPEC_SCHEMA = "skillformer_stage2_batch_v2"', 'SPEC_SCHEMA = "skillformer_stage2_batch_v3"')
swap('STATE_SCHEMA = "skillformer_stage2_batch_state_v2"', 'STATE_SCHEMA = "skillformer_stage2_batch_state_v3"')
swap('RESULT_SCHEMA = "skillformer_stage2_batch_result_v2"', 'RESULT_SCHEMA = "skillformer_stage2_batch_result_v3"')
swap('PURPOSES = (PURPOSE_E, PURPOSE_UCAL)\nPLAN_SCHEMA_OF = {PURPOSE_E: "skillformer_e_plan_v2", PURPOSE_UCAL: "skillformer_ucal_plan_v1"}',
     'PURPOSES = (PURPOSE_E,)  # v20: the calibration purpose stays with stage v19\n'
     'PLAN_SCHEMA_OF = {PURPOSE_E: "skillformer_e_plan_v3"}\nTWO_LANE_SEGMENTS = ("Q2a", "Q2b")')
swap("    from formal_eng_coverage_run_v2 import eng_gate\n", "    from formal_eng_coverage_run_v3 import eng_gate\n")
swap("    import e_roster_v1 as roster\n", "    import e_roster_v2 as roster\n", count=2)
swap("    import e_attempt_schema_v1 as sch\n    import eng_gates_v2 as gates\n",
     "    import e_attempt_schema_v2 as sch\n    import eng_gates_v3 as gates\n")
swap('''        flag = auth.get("edet_pair_parallel_authorized", False)
        require(type(flag) is bool, "edet_pair_parallel_authorized must be a bool")
        pair_flags.append(flag)
''', '''        flag = auth.get("edet_pair_parallel_authorized", False)
        require(type(flag) is bool, "edet_pair_parallel_authorized must be a bool")
        pair_flags.append(flag)
        lane_pins.append(auth.get("e_two_lane_triple_state_sha256"))
''')
swap("    outputs, attempts, roles, pair_flags = set(), set(), [], []\n",
     "    outputs, attempts, roles, pair_flags, lane_pins = set(), set(), [], [], []\n")
swap('''    else:
        require(not any(role in roster.EDET_ROLES for role in roles), "an E-det role outside an E-det segment")
''', '''    else:
        require(not any(role in roster.EDET_ROLES for role in roles), "an E-det role outside an E-det segment")
        require(not any(pair_flags), "edet_pair_parallel_authorized outside the E-det pair batch")
        if spec["max_parallel"] == 2:  # user decision 2026-11-14: two lanes only after an E-det release of 2
            require(info["segment"] in TWO_LANE_SEGMENTS and _is_hex64(lane_pins[0])
                    and all(pin_ == lane_pins[0] for pin_ in lane_pins),
                    "two lanes outside E-det need segment Q2a/Q2b and one pinned COMPLETE_VALID release-2 triple state")
        else:
            require(all(pin_ is None for pin_ in lane_pins), "a two-lane pin on a one-lane batch")
''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
