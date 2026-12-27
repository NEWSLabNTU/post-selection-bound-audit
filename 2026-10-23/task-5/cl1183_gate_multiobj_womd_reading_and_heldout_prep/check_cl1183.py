"""Read-only check of the CL1178 multi-object WOMD results against the design page reading. Prints values; writes one text file given as argv[2]."""
import json, pathlib, sys, hashlib
T5 = pathlib.Path(sys.argv[1]); out = []
def p(*a):
    s = " ".join(str(x) for x in a); out.append(s); print(s)
L = T5 / r"cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch"
m = json.loads((L / r"fetched\root\RESULTS_MAIN.json").read_text("utf-8"))
d = json.loads((L / r"fetched\root\RESULTS_DESCRIPTIVE.json").read_text("utf-8"))
r = json.loads((L / r"fetched\reg\READINGS.json").read_text("utf-8"))
D = m["delta_W_mm"]; seeds = ["20261006", "20261007", "20261008"]
th = json.loads((L / r"fetched\reg\THRESHOLDS.json").read_text("utf-8"))
p("DELTA", D, "registered", th["delta_W_mm"], "equal", D == th["delta_W_mm"], "0.01 x mean", 0.01 * sum(th["E_mean_mm"].values()) / 3)
def state(lo, hi, pt):
    if lo > 0 and pt >= D: return "jia"
    if lo > 0 and pt < D and hi >= D: return "yi"
    return "ding" if hi < D and lo <= 0 else ("bing" if lo > 0 else "wu")
for name in ("S_k_minus_N6", "S_k_minus_S"):
    for k in "235":
        x = m["main"][name][k]; mean = sum(x["per_seed"][s]["point"] for s in seeds) / 3
        for b in ("A95", "AF"):
            lo, hi = x[b]
            p(name, "k", k, b, "point", round(x["point"], 4), "band [%.4f, %.4f]" % (lo, hi), "lower>0", lo > 0, "upper<Delta", hi < D, "program", x["state_" + b], "mean_of_seeds_diff %.1e" % abs(mean - x["point"]))
for b in ("A95", "AF"):
    a = all(m["main"]["S_k_minus_N6"][k][b][1] < D for k in "235"); j = any(m["main"]["S_k_minus_N6"][k]["state_" + b] == "jia" for k in "235")
    p("READING S_k_minus_N6", b, "any k positive", j, "all three upper ends below Delta", a, "->", "positive" if j else ("negative" if a else "undetermined"), "program", m["design_reading"]["S_k_minus_N6"][b])
    p("UPPER ENDS S_k_minus_S", b, [round(m["main"]["S_k_minus_S"][k][b][1], 4) for k in "235"], "program", m["design_reading"]["S_k_minus_S"][b])
for k in "235":
    s = m["main"]["S_k_minus_S"][k]["point"] + m["reproduced"]["S_minus_N6"]["point"] - m["main"]["S_k_minus_N6"][k]["point"]
    p("CLOSURE k", k, "S_k-S plus S-N6 minus S_k-N6 = %.1e" % s)
tab = (L / r"records\TABLE.txt").read_text("utf-8").splitlines()
rec = [(tab[i], tab[i + 1]) for i in range(24, len(tab) - 1, 2)]
p("REGISTERED PAIRS", len(rec), "equal after the word recomputed/registered", sum(a.replace("recomputed", "X") == b.replace("registered", "X") for a, b in rec))
import re
rt = (L / r"fetched\reg\READINGS.json").read_text("utf-8")
for q in ("S_minus_N6", "S_minus_C_eval"):
    v = m["reproduced"][q]; miss = [z for z in [v["point"]] + v["A95"] + v["AF"] if repr(z) not in rt]
    p("IN REGISTERED READINGS.json", q, "three-seed point and both bands found", not miss, miss)
for s in seeds:
    st = (L / r"fetched\reg" / ("SEED_AGGREGATES_" + s + ".json")).read_text("utf-8")
    miss = [z for q in ("S_minus_N6", "S_minus_C_eval") for z in [m["reproduced"][q]["per_seed"][s]["point"]] + m["reproduced"][q]["per_seed"][s]["A95"] if repr(z) not in st]
    p("IN REGISTERED SEED_AGGREGATES", s, "points and A95 found", not miss, miss)
    p("CHECKS", s, "all true", all(m["checks"][s].values()), len(m["checks"][s]))
for s in seeds:
    p("ADDITIVE", s, {k: (round(v["pearson_additive_vs_real_gain"], 3), round(v["spearman_additive_vs_real_gain"], 3), round(v["traj_abs_diff_mm"]["median"], 2)) for k, v in m["additive_approximation"][s].items()})
p("H_k", {k: round(v["point"], 3) for k, v in d["H_k"].items()}); p("Hp_k", {k: round(v["point"], 3) for k, v in d["Hp_k"].items()})
p("H_k_over_H_1", {k: (round(v["point"], 3), [round(z, 3) for z in v["A95"]]) for k, v in d["H_k_over_H_1"].items()})
p("Hp_over_H", {k: (round(v["point"], 3), [round(z, 3) for z in v["A95"]]) for k, v in d["Hp_over_H"].items()})
for fam in d["deletions"]:
    p("DELETION", fam, {k: (round(v["point"], 3), [round(z, 3) for z in v["A95"]], [round(v["per_seed"][s]["point"], 3) for s in seeds]) for k, v in d["deletions"][fam].items()})
p("acted", m["acted"]); p("census", m["census"])
pathlib.Path(sys.argv[2]).write_text("\n".join(out) + "\n", "utf-8")
