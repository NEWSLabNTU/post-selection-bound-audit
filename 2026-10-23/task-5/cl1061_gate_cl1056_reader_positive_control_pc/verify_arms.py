"""CL1061 reviewer check of the CL1056 return. Reads only saved stdout files of synthetic runs.
usage: python -I -B verify_arms.py CL1056_F_DIR
For each saved case it recomputes, from the printed arm means, W4 = N6 - CE and W2 = S - N6 and compares them
with the printed contrast means; counts abstaining windows; and says whether S equals CE in every group."""
import json, sys
from pathlib import Path

root = Path(sys.argv[1])
CASES = [("round1_diag", "records", "P1a"), ("round1_diag", "records", "P1b"),
         ("orthogonal", "orthogonal/records", "P0"), ("orthogonal", "orthogonal/records", "P1a"),
         ("orthogonal", "orthogonal/records", "P1b"), ("orthogonal", "orthogonal/records", "P2")]
TOL = 1e-6
bad = 0
for label, sub, case in CASES:
    groups, rec, res = [], None, None
    for line in (root / sub / (case + ".stdout.txt")).read_text(encoding="utf-8").splitlines():
        if line.startswith("CL1056_GROUP "):
            groups.append(json.loads(line[len("CL1056_GROUP "):]))
        elif line.startswith("CL1056_RECONCILE "):
            rec = json.loads(line[len("CL1056_RECONCILE "):])
        elif line.startswith("CL1053_CASE "):
            res = json.loads(line[len("CL1053_CASE "):])
    n = sum(g["windows"] for g in groups)
    abstain = sum(g["abstain"] for g in groups)
    # window-weighted arm means from the four groups, independent of the RECONCILE line
    arm = {k: sum(g["means"][k] * g["windows"] for g in groups) / n for k in ("CE", "N6", "S")}
    w4, w2 = arm["N6"] - arm["CE"], arm["S"] - arm["N6"]
    d4, d2 = abs(w4 - res["W4"]["mean"]), abs(w2 - res["W2"]["mean"])
    dr = max(abs(arm[k] - rec[k]) for k in arm)
    s_is_ce = all(g["means"]["S"] == g["means"]["CE"] for g in groups)
    mirror = abs(res["W2"]["mean"] + res["W4"]["mean"])
    ok = len(groups) == 4 and n == res["windows"] and d4 < TOL and d2 < TOL and dr < TOL
    bad += not ok
    print("CASE %s %s groups %d windows %d abstain %d" % (label, case, len(groups), n, abstain))
    print("  ARMS_FROM_GROUPS CE %.6f N6 %.6f S %.6f MAX_DIFF_TO_RECONCILE %.3e" % (arm["CE"], arm["N6"], arm["S"], dr))
    print("  W4 recomputed %.6f printed %.6f diff %.3e" % (w4, res["W4"]["mean"], d4))
    print("  W2 recomputed %.6f printed %.6f diff %.3e" % (w2, res["W2"]["mean"], d2))
    print("  S_EQUALS_CE_IN_EVERY_GROUP %s ALL_ABSTAIN %s ABS_W2_PLUS_W4 %.3e" % (s_is_ce, abstain == n, mirror))
    print("  ROW %s %s %s" % (label, case, "OK" if ok else "FAIL"))
print("RESULT: %s failed_cases %d" % ("PASS" if bad == 0 else "FAIL", bad))
sys.exit(1 if bad else 0)
