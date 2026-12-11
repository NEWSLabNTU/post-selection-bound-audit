"""Reviewer's independent recomputation of the CL826 training positive-control readout.

Own day-table code (recording-equal, day-equal, Y negated) from the delivered per-window
values and the CL799 window roster; intervals from the bound d5.band. Read-only.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

T5 = Path(sys.argv[1])
sys.path.insert(0, str(T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"))
import d5  # noqa: E402

S = T5 / "cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score"
ROSTER = T5 / "cl799_cl417_positive_control/cl799_build_01/resume_supp01/selection_exports/windows.csv"


def out(tag, **kw):
    print(tag, json.dumps(kw, sort_keys=True), flush=True)


arms = {a: json.load(open(S / f"{a}_per_window.json", encoding="utf-8")) for a in ("M_X", "M_Y")}
rows = list(csv.DictReader(open(ROSTER, encoding="utf-8")))
blocks = defaultdict(set)
for r in rows:
    blocks[r["vehicle_day"]].add(r["block"])
roster = {d: next(iter(b)) for d, b in blocks.items() if len(b) == 1}
vehicles = defaultdict(set)
for d, b in roster.items():
    vehicles[b].add(d.split("_")[1])
out("ROSTER", days=len(blocks), single_block_days=len(roster), windows=len(rows),
    vehicles={b: sorted(v) for b, v in vehicles.items()},
    ids_equal=set(arms["M_X"]) == set(arms["M_Y"]) == {r["window_id"] for r in rows})

for arm, per in arms.items():
    worst = 0.0
    n = 0
    for r in csv.DictReader(open(S / arm / "windows.csv", encoding="utf-8")):
        p = per[r["window_id"]]
        assert r["vehicle_day"] == p["vehicle_day"] and r["recording_id"] == p["recording"]
        worst = max(worst, abs(float(r["J_S0_mm"]) - p["J"]), abs(float(r["H_w_mm"]) - p["H"]))
        n += 1
    out("SCORE_CSV_VS_PER_WINDOW", arm=arm, rows=n, max_abs_diff=worst)


def tables(metric):
    rec = defaultdict(list)
    for w, a in arms["M_X"].items():
        b = arms["M_Y"][w]
        assert (a["recording"], a["vehicle_day"]) == (b["recording"], b["vehicle_day"])
        rec[(a["recording"], a["vehicle_day"])].append(np.float64(a[metric]) - np.float64(b[metric]))
    day = defaultdict(list)
    for (_, d), v in sorted(rec.items()):
        day[d].append(np.mean(v, dtype=np.float64))
    t = {"X": {}, "Y": {}, "other": {}}
    for d, v in day.items():
        m = float(np.mean(v, dtype=np.float64))
        t[roster[d]][d] = -m if roster[d] == "Y" else m
    return t


for metric in ("J", "H", "Hdel"):
    mine = tables(metric)
    theirs = json.load(open(S / f"{metric}_daily_tables.json", encoding="utf-8"))
    diff = max(abs(mine[b][d] - theirs[b][d]) for b in ("X", "Y") for d in mine[b])
    res = {c: d5.band((mine["X"], mine["Y"], {}), d5.CONTRASTS[c]) for c in ("e_X", "e_Y", "e", "delta")}
    out("RECOMPUTE", metric=metric, same_days=all(set(mine[b]) == set(theirs[b]) for b in mine),
        max_table_diff=diff, **{c: [v["point"], v["lower"], v["upper"]] for c, v in res.items()})

j = tables("J")
for b in ("X", "Y"):
    raw = [v if b == "X" else -v for v in j[b].values()]
    ws = [w for w, a in arms["M_X"].items() if roster[a["vehicle_day"]] == b]
    out("RAW_DIRECTION", block=b, days=len(raw), days_MX_worse=sum(v > 0 for v in raw),
        window_mean_J_MX=float(np.mean([arms["M_X"][w]["J"] for w in ws])),
        window_mean_J_MY=float(np.mean([arms["M_Y"][w]["J"] for w in ws])))
