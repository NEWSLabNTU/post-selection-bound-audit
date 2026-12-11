"""CL834 pre-send review: compare packet numbers and claims against the listed source files.

Read-only. Prints one line per check: label, observed, expected, OK/DIFF.
Usage: python -I check_packet_cl834.py <T5 root>
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])
results = []


def check(label, observed, expected, ok=None):
    if ok is None:
        ok = observed == expected
    results.append(ok)
    print(f"{'OK  ' if ok else 'DIFF'} {label} | observed {observed!r} | expected {expected!r}")


def sha(p):
    return hashlib.sha256((T5 / p).read_bytes()).hexdigest()


def line(p, n):
    return (T5 / p).read_text(encoding="utf-8").splitlines()[n - 1]


PACKET = "cl834_cl417_pc_fail_consult/PACKET_CL834_CL417_PC_FAIL.md"
DESIGN = "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
R5 = "cl799_cl417_positive_control/DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md"
RECOMP = "cl826_cl417_pc_train_scoring/gate_recompute/recompute.stdout.txt"
EST = "cl826_cl417_pc_train_scoring/gate_recompute/estimate.stdout.txt"
OMIT = "cl826_cl417_pc_train_scoring/run_02/CL826_OMIT_ONE_POINTS.csv"
CL799 = "cl799_cl417_positive_control/cl799_build_01/resume_supp01/REPORT_CL799_TRAIN_WINDOW_LEDGERS.md"

# --- claims block of the packet (independent re-check) ---
check("packet sha", sha(PACKET), "26fac90a75397e7867897b306f4ed20470ce9b55410543d630ef9c9480bae9a3")
for cid, p, want in [
    ("C01", DESIGN, "bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e"),
    ("C06", R5, "a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7"),
    ("C08", "cl826_cl417_pc_train_scoring/GATE_CL826_TRAIN_POSITIVE_CONTROL.md",
     "723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27"),
    ("C09", RECOMP, "d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7"),
    ("C10", OMIT, "8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23"),
    ("C15", "cl826_cl417_pc_train_scoring/gate_recompute/estimate_dev_halfwidth.py",
     "05cabaffc42e87600b908d49d7e46c17c6e1fbb272370ed3fbd81502d64b68a0"),
]:
    check(f"{cid} sha", sha(p), want)
for cid, p, n, frag in [
    ("C02", "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py", 99, "signed[block][day] = float(-mean if block =="),
    ("C03", DESIGN, 135, "δ = m + (τ_X − τ_Y)/2"),
    ("C04", DESIGN, 54, "只有 T3 可触发 20261008 一对"),
    ("C05", DESIGN, 188 - 13, None),  # placeholder replaced below
    ("C07", R5, 47, "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"),
    ("C12", "cl799_cl417_positive_control/cl799_build_01/resume_supp01/check_membership_241.py", 49,
     "expected = {block: False, other: True}"),
    ("C13", CL799, 15, "于台北时间 2026-11-30 16:18:13 启动，于 2026-12-01 06:06:40 退出"),
]:
    if cid == "C05":
        lines = (T5 / DESIGN).read_text(encoding="utf-8").splitlines()
        check("C05 design line count (packet cites line 188)", len(lines) >= 188, True)
        if len(lines) >= 188:
            check("C05 line 188 contains", "追加 20261008 一对" in lines[187], True)
        continue
    check(f"{cid} line {n} contains", frag in line(p, n), True)

# --- section 3 numbers ---
rec = {}
raw = {}
for ln in (T5 / RECOMP).read_text(encoding="utf-8").splitlines():
    tag, body = ln.split(" ", 1)
    d = json.loads(body)
    if tag == "RECOMPUTE":
        rec[d["metric"]] = d
    elif tag == "RAW_DIRECTION":
        raw[d["block"]] = d
J = rec["J"]
packet_table = {"e_X": (14.372, 8.424, 19.596), "e_Y": (-7.478, -10.809, -4.623),
                "e": (3.447, 0.238, 6.451), "delta": (10.925, 7.710, 13.952)}
for k, want in packet_table.items():
    got = tuple(round(v, 3) for v in J[k])
    check(f"J {k} (point, lo, hi) rounded 3dp", got, want)
check("X days / MX worse", (raw["X"]["days"], raw["X"]["days_MX_worse"]), (19, 16))
check("Y days / MX worse", (raw["Y"]["days"], raw["Y"]["days_MX_worse"]), (20, 18))
check("X window means MX, MY (2dp)", (round(raw["X"]["window_mean_J_MX"], 2), round(raw["X"]["window_mean_J_MY"], 2)), (427.26, 412.00))
check("Y window means MX, MY (2dp)", (round(raw["Y"]["window_mean_J_MX"], 2), round(raw["Y"]["window_mean_J_MY"], 2)), (428.17, 420.78))
for m in ("H", "Hdel"):
    print(f"INFO not in packet: {m} e_X {rec[m]['e_X']} e_Y {rec[m]['e_Y']} e {rec[m]['e']} delta {rec[m]['delta']}")

# omit-one ranges (J)
rows = [r for r in csv.DictReader(open(T5 / OMIT, encoding="utf-8")) if r["metric"] == "J"]
e_vals = [float(r["e_mm"]) for r in rows]
ey_vals = [float(r["e_Y_mm"]) for r in rows]
check("omit-one J rows", len(rows), 23)
check("omit-one e(J) min,max (2dp)", (round(min(e_vals), 2), round(max(e_vals), 2)), (1.56, 4.47))
check("omit-one e_Y(J) min,max (2dp)", (round(min(ey_vals), 2), round(max(ey_vals), 2)), (-8.07, -6.69))

# section 3 / 6 estimate lines
est = {}
sims = {}
for ln in (T5 / EST).read_text(encoding="utf-8").splitlines():
    tag, body = ln.split(" ", 1)
    d = json.loads(body)
    if tag == "SIM":
        sims[d["variance_ratio_dev_over_train"]] = d
    else:
        est[tag] = d
check("train sd X,Y (2dp)", tuple(round(v, 2) for v in est["TRAIN"]["sd"]), (11.67, 6.41))
check("w_train (3dp)", round(est["TRAIN"]["w"], 3), 3.106)
check("plugin w at ratio 1 (2dp)", round(est["PLUGIN"]["w_dev_at_train_ratio"], 2), 3.63)
check("sim p by ratio (2dp)", tuple(round(sims[r]["p_w_over_delta"], 2) for r in (0.6, 0.8, 1.0, 1.2)), (0.32, 0.64, 0.82, 0.93))
check("sim draws each", tuple(sims[r]["sims"] for r in (0.6, 0.8, 1.0, 1.2)), (300, 300, 300, 300))

# CL799 counts
rep = (T5 / CL799).read_text(encoding="utf-8")
check("CL799 per-arm actions 12,190,177 present", "| 合计 | 39 | 126 | 12,940 | 12,190,177 |" in rep, True)
check("CL799 elapsed 16:18:13 -> 06:06:40 = 13h48m", (24 * 3600 - (16 * 3600 + 18 * 60 + 13) + 6 * 3600 + 6 * 60 + 40) // 60, 13 * 60 + 48)

# --- section 1 deletion description vs design 5.3 table ---
d111, d112 = line(DESIGN, 111), line(DESIGN, 112)
print("SOURCE design:111", d111)
print("SOURCE design:112", d112)
check("design M_X extra date deletion = 2021.06.14_veh-35", "2021.06.14_veh-35" in d111, True)
check("design M_Y extra date deletions = 06.28_veh-26, 06.28_veh-38", "2021.06.28_veh-26" in d112 and "2021.06.28_veh-38" in d112, True)
pk = (T5 / PACKET).read_text(encoding="utf-8").splitlines()
p9 = pk[8]
print("SOURCE packet:9", p9)
mx_part = p9.split("M_Y has")[0]
check("packet line 9: M_X sentence mentions a date-based extra deletion", bool(re.search(r"by date|06\.14|further day", mx_part)), True)
check("packet mentions H or Hdel results", any(("Hdel" in l or " H " in l or "e(H)" in l) for l in pk[:65]), True)
check("packet gives size of shared (both-arm) training-day pool", any(re.search(r"\b97\b|\b139\b", l) for l in pk[:65]), True)

print(f"SUMMARY checks {len(results)} ok {sum(results)} diff {len(results) - sum(results)}")
