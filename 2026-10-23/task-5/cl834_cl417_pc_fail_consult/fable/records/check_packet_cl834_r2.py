"""CL834 pre-send review r2: compare packet r2 numbers against the listed source files.

New file (r1 script check_packet_cl834.py kept unchanged). Differences from r1: packet path,
outward-rounded bands, H/Hdel table, new section-1 facts, disclosure-text numbers; stdout forced to UTF-8.
Read-only. One line per check: OK/DIFF, label, observed, expected.
Usage: python -I check_packet_cl834_r2.py <T5 root>
"""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
T5 = Path(sys.argv[1])
results = []


def check(label, observed, expected):
    ok = observed == expected
    results.append(ok)
    print(f"{'OK  ' if ok else 'DIFF'} {label} | observed {observed!r} | expected {expected!r}")


def sha(p):
    return hashlib.sha256((T5 / p).read_bytes()).hexdigest()


def text(p):
    return (T5 / p).read_text(encoding="utf-8")


def out(v, nd, side):
    """Round outward: lower end down, upper end up."""
    f = 10 ** nd
    return round((math.floor if side == "lo" else math.ceil)(v * f) / f, nd)


PACKET = "cl834_cl417_pc_fail_consult/PACKET_CL834_CL417_PC_FAIL_r2.md"
DESIGN = "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
RECOMP = "cl826_cl417_pc_train_scoring/gate_recompute/recompute.stdout.txt"
EST = "cl826_cl417_pc_train_scoring/gate_recompute/estimate.stdout.txt"
OMIT = "cl826_cl417_pc_train_scoring/run_02/CL826_OMIT_ONE_POINTS.csv"
CL799 = "cl799_cl417_positive_control/cl799_build_01/resume_supp01/REPORT_CL799_TRAIN_WINDOW_LEDGERS.md"
MEMB = "cl799_cl417_positive_control/cl799_build_01/resume_supp01/check_membership_241.py"

check("packet r2 sha", sha(PACKET), "56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c")
pk = text(PACKET)
body = pk.split("```claims")[0]

rec, raw = {}, {}
for ln in text(RECOMP).splitlines():
    tag, b = ln.split(" ", 1)
    d = json.loads(b)
    if tag == "RECOMPUTE":
        rec[d["metric"]] = d
    elif tag == "RAW_DIRECTION":
        raw[d["block"]] = d

# J table (outward 3 dp) and H/Hdel table
names = {"e_X": "e_X", "e_Y": "e_Y", "e": "e", "delta": "δ"}
for k, label in names.items():
    p, lo, hi = rec["J"][k]
    row = f"| {label} | {p:.3f} | {out(lo, 3, 'lo'):.3f} to {out(hi, 3, 'hi'):.3f} |".replace("-", "−")
    check(f"J row {k} present: {row}", row in body, True)
    cells = []
    for m in ("H", "Hdel"):
        p, lo, hi = rec[m][k]
        cells += [f"{p:.3f}", f"{out(lo, 3, 'lo'):.3f} to {out(hi, 3, 'hi'):.3f}"]
    row = ("| " + label + " | " + " | ".join(cells) + " |").replace("-", "−")
    check(f"H/Hdel row {k} present: {row}", row in body, True)

# disclosure text numbers (2 dp, outward bands)
e, elo, ehi = rec["J"]["e"]
d, dlo, dhi = rec["J"]["delta"]
check("disclosure e(J) band", f"band {out(elo, 2, 'lo'):.2f} to {out(ehi, 2, 'hi'):.2f} mm" in body, True)
check("disclosure delta band", f"δ = {d:.2f} mm, band {out(dlo, 2, 'lo'):.2f} to {out(dhi, 2, 'hi'):.2f} mm" in body, True)
check("disclosure e_X, e_Y", f"e_X(J) = {rec['J']['e_X'][0]:.2f} mm and e_Y(J) = {rec['J']['e_Y'][0]:.2f} mm".replace("-", "−") in body, True)
check("disclosure e point", f"was {e:.2f} mm" in body, True)

# raw direction
check("X/Y days and MX-worse counts", (raw["X"]["days"], raw["X"]["days_MX_worse"], raw["Y"]["days"], raw["Y"]["days_MX_worse"]), (19, 16, 20, 18))
check("window means text", "X block M_X %.2f vs M_Y %.2f; Y block M_X %.2f vs M_Y %.2f" % (
    raw["X"]["window_mean_J_MX"], raw["X"]["window_mean_J_MY"], raw["Y"]["window_mean_J_MX"], raw["Y"]["window_mean_J_MY"]) in body, True)

# omit-one
rows = [r for r in csv.DictReader(open(T5 / OMIT, encoding="utf-8")) if r["metric"] == "J"]
ev = [float(r["e_mm"]) for r in rows]
eyv = [float(r["e_Y_mm"]) for r in rows]
check("omit-one e(J) range text", f"e(J) stays within {min(ev):.2f} to {max(ev):.2f} mm" in body, True)
check("omit-one e_Y(J) range text", f"e_Y(J) within {min(eyv):.2f} to {max(eyv):.2f} mm".replace("-", "−") in body, True)

# estimate
est, sims = {}, {}
for ln in text(EST).splitlines():
    tag, b = ln.split(" ", 1)
    dd = json.loads(b)
    if tag == "SIM":
        sims[dd["variance_ratio_dev_over_train"]] = dd
    else:
        est[tag] = dd
check("train sd text", "X %.2f mm, Y %.2f mm" % tuple(est["TRAIN"]["sd"]) in body, True)
check("w_train text", f"w_train = {est['TRAIN']['w']:.3f} mm" in body, True)
check("sim shares text", "was %.2f, %.2f, %.2f and %.2f" % tuple(sims[r]["p_w_over_delta"] for r in (0.6, 0.8, 1.0, 1.2)) in body, True)
check("plugin text", f"plug-in half-width at ratio 1 is {est['PLUGIN']['w_dev_at_train_ratio']:.2f} mm" in body, True)

# section 1 deletion facts
dl = text(DESIGN).splitlines()
check("design:17 pool 139 days", "| 训练池 | 139 |" in dl[16], True)
check("design:98 X 21 days", "21／65／912" in dl[97], True)
check("design:99 Y 21 days", "21／73／1,102" in dl[98], True)
check("design:111 M_X extra day + 22 days", ("2021.06.14_veh-35" in dl[110], "22／69" in dl[110]), (True, True))
check("design:112 M_Y extra days + 23 days", ("2021.06.28_veh-26、2021.06.28_veh-38" in dl[111], "23／81" in dl[111]), (True, True))
check("shared days 139 - (21 + 21) = 97 stated", 139 - 42 == 97 and "97 of the 139 days" in body, True)
ml = text(MEMB).splitlines()
check("manifest rows M_X 529498 / M_Y 526206", ("529498)" in ml[13], "526206)" in ml[16]), (True, True))
check("packet sample counts text", "M_X 529,498, M_Y 526,206" in body, True)
check("CL799:23 steps", "M_X 步 413,700，M_Y 步 411,100" in text(CL799).splitlines()[22], True)
check("CL799 per-arm actions", "| 合计 | 39 | 126 | 12,940 | 12,190,177 |" in text(CL799), True)
check("CL799 elapsed = 13 h 48 min", (24 * 3600 - (16 * 3600 + 18 * 60 + 13) + 6 * 3600 + 6 * 60 + 40) // 60, 828)
check("design:188 provisional label", "首对结果标暂定" in dl[187], True)
check("design:159 equal seed weights per day", "逐日两种子等权合并" in dl[158], True)

print(f"SUMMARY checks {len(results)} ok {sum(results)} diff {len(results) - sum(results)}")
