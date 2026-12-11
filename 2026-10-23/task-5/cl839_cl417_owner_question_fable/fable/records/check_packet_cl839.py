"""CL839 pre-send review: compare PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md numbers with the files its
claims block lists. Read-only. C12 (a CL834 review file) is NOT opened: the dispatch forbids opening CL834
review/answer files. One line per check: OK/DIFF label | observed | expected.
Usage: python -I check_packet_cl839.py <T5 root>
"""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
T5 = Path(sys.argv[1])
res = []


def check(label, obs, exp):
    ok = obs == exp
    res.append(ok)
    print(f"{'OK  ' if ok else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}")


def sha(p):
    return hashlib.sha256((T5 / p).read_bytes()).hexdigest()


def text(p):
    return (T5 / p).read_text(encoding="utf-8")


def out(v, nd, side):
    f = 10 ** nd
    return round((math.floor if side == "lo" else math.ceil)(v * f) / f, nd)


PACKET = "cl839_cl417_owner_question_fable/PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md"
DESIGN = "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
READOUT = "cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score/READOUT.json"
JDAY = "cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score/J_daily_tables.json"
OMIT = "cl826_cl417_pc_train_scoring/run_02/CL826_OMIT_ONE_POINTS.csv"
TERM = "cl645_cl417_mx_v3_terminal/originals_3030/terminal.json"
CL799 = "cl799_cl417_positive_control/cl799_build_01/resume_supp01/REPORT_CL799_TRAIN_WINDOW_LEDGERS.md"
EST = "cl826_cl417_pc_train_scoring/gate_recompute/estimate.stdout.txt"

check("packet sha", sha(PACKET), "7592a4579e4d9a82d3c3bbaf1252e3c60e597c30a1fce9036d920a4da20633a8")
for cid, p, want in [
    ("C01", DESIGN, "bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e"),
    ("C06", "cl799_cl417_positive_control/DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md",
     "a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7"),
    ("C07", READOUT, "c6de4fbc8c73c6690286fbbc13a36b0b92374ad57399e62cf8c52239b1b3b545"),
    ("C08", JDAY, "36ed15623a97197ddc5667d59d915e9f76b8b452ebc43efe0477f995c6f41f70"),
    ("C09", OMIT, "8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23"),
    ("C10", "cl826_cl417_pc_train_scoring/GATE_CL826_TRAIN_POSITIVE_CONTROL.md",
     "723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27"),
    ("C11", TERM, "93ff114e4ec731db44c1f4c8ae07762eb1945202e931aa1c222d23096f85ffd0"),
    ("C13", CL799, "0e6f6b1f5fb765e1470b4eecdd451b30b4db7c9f9422d9faaabff896458b447f"),
    ("C14", EST, "0ca1008c3316601099383f6c0b6a25af3713453508a963ff9d201c547c49c275"),
]:
    check(f"{cid} sha", sha(p), want)
print("INFO C12 not opened (dispatch: no CL834 review/answer files); packet facts resting on C12 alone are unverified here")

pk = text(PACKET)
body = pk.split("```claims")[0]
dl = text(DESIGN).splitlines()
for n, frag in [(9, "联合删去某组车辆编号"), (22, "14 个 dev 编号全部在训练中出现，13 个共同日期涉及 14 个 dev 车日"),
                (111, "X 的全部 21 个训练车日 | 2021.06.14_veh-35"), (112, "Y 的全部 21 个训练车日 | 2021.06.28_veh-26、2021.06.28_veh-38"),
                (171, "没有暴露效应"), (171, "仅在带严格排除 0 时描述方向"), (173, "3.1852250056378315"),
                (54, "只有 T3 可触发 20261008 一对"), (198, "未达精度目标"), (198, "不再追加"),
                (200, "两对共用 dev 日，不能把日数翻倍"), (200, "带未必收窄")]:
    check(f"design:{n} contains {frag}", frag in dl[n - 1], True)
check("packet mentions band need not narrow (design:200)", "narrow" in body, True)

# section 3 table from READOUT (J)
r = json.loads(text(READOUT))
J = r["metrics"]["J"]["contrasts"]
for k, lab in [("e_X", "e_X"), ("e_Y", "e_Y"), ("e", "e"), ("delta", "δ")]:
    c = J[k]
    row = f"| {lab} | {c['point']:.3f} | {out(c['lower'], 3, 'lo'):.3f} to {out(c['upper'], 3, 'hi'):.3f} |".replace("-", "−")
    check(f"table row {k}: {row}", row in body, True)
check("READOUT checks (e_Y_positive false, others true)", r["checks"],
      {"band_lower_positive": True, "band_usable": True, "e_X_positive": True, "e_Y_positive": False})
for m in ("H", "Hdel"):
    e = r["metrics"][m]["contrasts"]["e"]
    check(f"{m} e band includes 0", e["lower"] < 0 < e["upper"], True)

# section 4 arithmetic
sx = J["e_X"]["point"] + J["e_Y"]["point"]
lo_sum = (J["e_X"]["point"] - J["e_X"]["lower"]) + (J["e_Y"]["point"] - J["e_Y"]["lower"])
check("e_X + e_Y (3dp)", round(sx, 3), 6.894)
check("sum of lower-side distances (3dp)", round(lo_sum, 3), 9.279)
check("no m makes both tau lower ends > 0 (sum < distances)", sx < lo_sum, True)

# jackknife over 7 vehicles from J day tables
jt = json.loads(text(JDAY))
X, Y = jt["X"], jt["Y"]
check("day counts X, Y", (len(X), len(Y)), (19, 20))


def e_of(xd, yd):
    return (sum(xd.values()) / len(xd) + sum(yd.values()) / len(yd)) / 2


veh = sorted({k.split("_")[1] for k in list(X) + list(Y)})
check("vehicles", veh, ["veh-12", "veh-16", "veh-17", "veh-26", "veh-35", "veh-38", "veh-47"])
loo = []
for v in veh:
    xd = {k: val for k, val in X.items() if not k.endswith(v)}
    yd = {k: val for k, val in Y.items() if not k.endswith(v)}
    loo.append(e_of(xd, yd))
n = len(loo)
mean = sum(loo) / n
se_jk = math.sqrt((n - 1) / n * sum((v - mean) ** 2 for v in loo))
check("jackknife SE(e) (2dp)", round(se_jk, 2), 2.09)
check("e / SE_jk (2dp)", round(J["e"]["point"] / se_jk, 2), 1.65)
omit = {row["omitted"]: float(row["e_mm"]) for row in csv.DictReader(open(T5 / OMIT, encoding="utf-8"))
        if row["metric"] == "J" and row["omit_kind"] == "vehicle"}
check("LOO e from day tables == omit-one CSV (max abs diff < 1e-9)",
      max(abs(omit[v] - e) for v, e in zip(veh, loo)) < 1e-9, True)
yveh = sorted({k.split("_")[1] for k in Y})
check("Y block vehicles", yveh, ["veh-35", "veh-47"])
rows = [row for row in csv.DictReader(open(T5 / OMIT, encoding="utf-8")) if row["metric"] == "J"]
check("omit-one e range (2dp)", (round(min(float(x["e_mm"]) for x in rows), 2), round(max(float(x["e_mm"]) for x in rows), 2)), (1.56, 4.47))
check("omit-one e_Y range (2dp)", (round(min(float(x["e_Y_mm"]) for x in rows), 2), round(max(float(x["e_Y_mm"]) for x in rows), 2)), (-8.07, -6.69))

# estimate: day-formula SE and sims
est = {}
sims = {}
for ln in text(EST).splitlines():
    tag, b = ln.split(" ", 1)
    d = json.loads(b)
    if tag == "SIM":
        sims[d["variance_ratio_dev_over_train"]] = round(d["p_w_over_delta"], 2)
    else:
        est[tag] = d
check("day-formula SE (2dp)", round(est["TRAIN"]["se"], 2), 1.52)
check("sim shares", [sims[k] for k in (0.6, 0.8, 1.0, 1.2)], [0.32, 0.64, 0.82, 0.93])

# step counts and M_X elapsed
check("steps M_X = 100*ceil(529498/128)", 100 * math.ceil(529498 / 128), 413700)
check("steps M_Y = 100*ceil(526206/128)", 100 * math.ceil(526206 / 128), 411100)
t = json.loads(text(TERM))
check("M_X elapsed s (int) / h (1dp)", (int(t["elapsed_s"]), round(t["elapsed_s"] / 3600, 1)), (187436, 52.1))
check("M_X terminal: finished, 100 epochs, step 413700, disturbed",
      (t["result"]["terminal_state"], t["result"]["completed_epochs"], t["result"]["last_complete_checkpoint"]["global_step"], t["result"]["disturbed"]),
      ("finished", 100, 413700, True))
c799 = text(CL799)
check("CL799 ledger 16:18:13 -> 06:06:40 present", "于台北时间 2026-11-30 16:18:13 启动，于 2026-12-01 06:06:40 退出" in c799, True)
check("CL799 12,940 windows", "12,940" in c799, True)
print(f"SUMMARY checks {len(res)} ok {sum(res)} diff {len(res) - sum(res)}")
