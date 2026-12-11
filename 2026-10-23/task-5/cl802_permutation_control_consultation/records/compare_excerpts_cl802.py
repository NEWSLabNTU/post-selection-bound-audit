#!/usr/bin/env python3
"""CL802 pre-send review: compare the packet's excerpts, tables and counts with the claims-block source files.
Read-only. Prints observed and expected for every item and a final tally. usage: python -I -B compare_excerpts_cl802.py"""
import hashlib, json, re, sys
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(errors="backslashreplace")
T5 = Path("D:/Codex/2026-10-23/task-5")
PACKET = T5 / "cl802_permutation_control_consultation/PACKET_CL802_r4.md"
PACKET_SHA = "de0a21f1a8e62af2e1db9b339b14c0cf83156a81c12da7f100d883053ee4e0ae"
WF = T5 / "cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py"
BD = T5 / "cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py"
SSH = T5 / "cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt"
PLAN = T5 / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
I3 = T5 / "cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt"
MC = T5 / "cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json"
I2 = T5 / "cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.json"
results = []


def check(name, observed, expected):
    ok = observed == expected
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}\n  observed={observed!r}\n  expected={expected!r}")


def lines(path):
    return path.read_text(encoding="utf-8").splitlines()


raw = PACKET.read_bytes()
check("packet sha256", hashlib.sha256(raw).hexdigest(), PACKET_SHA)
P = raw.decode("utf-8").splitlines()  # P[i-1] is packet line i

# 1 F1 code excerpts against the local wayformer.py
W = lines(WF)
check("F1 wayformer.py 64-67", P[20:24], W[63:67])
check("F1 wayformer.py 130-131", P[25:27], W[129:131])
check("F1 excerpt header line 64-67", P[19], "# wayformer.py lines 64-67")
check("F1 excerpt header line 130-131", P[24], "# wayformer.py lines 130-131")

# 2 F1 'equals the bound file after line-ending normalisation; server digest the same'
ssh = lines(SSH)
server = {m.group(1).rsplit("/", 1)[-1]: m.group(2) for m in
          (re.match(r"I1_SHA (\S+) observed=([0-9a-f]{64}) expected=", s) for s in ssh) if m}
wf_raw = WF.read_bytes()
has_cr = b"\r" in wf_raw
print(f"INFO wayformer.py raw bytes contain CR: {has_cr}; raw sha256 {hashlib.sha256(wf_raw).hexdigest()}")
check("F1 local wayformer.py LF-normalised sha256 == server read-back",
      hashlib.sha256(wf_raw.replace(b"\r\n", b"\n")).hexdigest(), server.get("wayformer.py"))

# 3 F2 excerpt against the local upstream base_dataset.py, and the server lines 623-624
B = lines(BD)
check("F2 base_dataset.py 618-622", P[33:38], B[617:622])
check("F2 excerpt header", P[32], "# base_dataset.py lines 618-622")
srv = {int(m.group(1)): m.group(2) for m in
       (re.match(r"I1_SOURCE \S+base_dataset\.py:(\d+) (.*)$", s) for s in ssh) if m}
check("F2 server line 623 == local 621", srv.get(623), B[620])
check("F2 server line 624 == local 622", srv.get(624), B[621])

# 4 F4/F5/F6 quoted plan rows: drop '> ', drop ' [Cnn]' tags, join; compare without whitespace
PL = lines(PLAN)


def quoted(first, last):
    text = "".join(re.sub(r"\s*\[C\d\d\]", "", s.strip()[1:].strip()) for s in P[first - 1:last])
    return re.sub(r"\s+", "", text)


for label, first, last, plan_line in (("F4", 48, 52, 71), ("F5", 57, 63, 72), ("F6", 68, 75, 318)):
    q, o = quoted(first, last), re.sub(r"\s+", "", PL[plan_line - 1])
    check(f"{label} quote == plan line {plan_line} (whitespace removed)", q, o)
    check(f"{label} quote == plan line {plan_line} (whitespace and 。 removed)", q.replace("。", ""), o.replace("。", ""))

# 5 F8 table against I3 raw
i3 = json.loads(I3.read_text(encoding="utf-8").split(" ", 1)[1])
for w, row in enumerate(i3["rows"], 1):
    cells = [c.strip() for c in P[85 + w - 1].strip().strip("|").split("|")]
    viol = sum(row["slot_pair_or_candidate_violations"].values()) + sum(row["violating_actions"].values())
    observed = [int(c) for c in cells]
    expected = [w, row["checked"]["S0"], row["checked"]["candidate"], row["checked"]["D"], row["checked"]["R"], viol]
    check(f"F8 window {w} row", observed, expected)
    check(f"F8 window {w} R == 31*L", row["checked"]["R"], 31 * row["checked"]["candidate"])

# 6 F10a table against model_check.json; orders against PCG64 seed 20261111
mc = json.loads(MC.read_text(encoding="utf-8"))
occ = list(range(1, 32))
rng = np.random.Generator(np.random.PCG64(20261111))
orders = [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]
labels = ["reversal", "drawn #1", "drawn #2", "drawn #3"]
rows = [[c.strip() for c in s.strip().strip("|").split("|")] for s in P[98:118]]
for w, res in enumerate(mc["results"], 1):
    L = i3["rows"][w - 1]["checked"]["candidate"]
    for k, perm in enumerate(res["permutations"]):
        cells = rows[(w - 1) * 5 + k]
        check(f"F10a w{w} {labels[k]} order equals PCG64/reversal", perm["order"], orders[k])
        observed = cells
        expected = [str(w), "31", str(L), str(1 + 31 + 31 * L), labels[k], f"{perm['max_xy_m']:.4f}",
                    str(perm["top1_same"]), str(perm["passed"])]
        check(f"F10a w{w} {labels[k]} row", observed, expected)
    rep = rows[(w - 1) * 5 + 4]
    check(f"F10a w{w} repeat row", [rep[0], rep[4], rep[5], rep[6]],
          [str(w), "same-input repeat", f"{res['repeat']['max_xy_m']:.4f}", str(res["repeat"]["same_top1"])])

# 7 F10b against i2.json
i2 = json.loads(I2.read_text(encoding="utf-8"))
n_pass = sum(r["passed"] for r in i2["rows"])
n_top1 = sum(r["top1_same"] for r in i2["rows"])
mx = max(r["max_xy_m"] for r in i2["rows"])
check("F10b runs passing / total", (n_pass, len(i2["rows"])), (16, 16))
check("F10b Top-1 identical count", n_top1, 16)
check("F10b max coordinate difference (4 s.f.)", f"{mx:.3e}", "3.820e-06")
check("F10b original parameter unchanged / diagnostic only", (i2["original_parameter_equal"], i2["diagnostic_only"]), (True, True))
check("F10b same checkpoint as F10a", i2["model"]["checkpoint_sha256"], mc["model"]["checkpoint_sha256"])
check("F10b orders equal F10a orders", [r["order"] for r in i2["rows"]],
      [p["order"] for res in mc["results"] for p in res["permutations"]])

print(f"TALLY {sum(ok for _, ok in results)} pass / {len(results)} items; failures: {[n for n, ok in results if not ok]}")
