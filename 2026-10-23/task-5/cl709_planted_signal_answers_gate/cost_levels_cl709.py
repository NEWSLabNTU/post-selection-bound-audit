#!/usr/bin/env python3
"""Recompute the level ladder and the run-time estimates used in GATE_CL709.
Reads two stored reports (paths as arguments); writes nothing but stdout."""
import re, sys
r162 = open(sys.argv[1], encoding="utf-8").read().splitlines()
r231 = open(sys.argv[2], encoding="utf-8").read().splitlines()
def secs(line):
    return [int(x.replace(",", "")) for x in re.findall(r"([\d,]+) s", line)]
g = next(l for l in r162 if "G_direct（31 次拟合）" in l)
p = next(l for l in r162 if l.strip().startswith("| P_del | 579"))
tg, tp = sum(secs(g)), sum(secs(p))
syn = next(l for l in r162 if "**耗时**：" in l)
h, m, s = map(int, re.search(r"(\d+):(\d\d):(\d\d)", syn).groups()); t_syn = h*3600+m*60+s
own = next(l for l in r231 if l.startswith("| R-own |"))
h, m, s = map(int, own.split("|")[3].strip().split(":")); t_real = h*3600+m*60+s
dl = next(l for l in r231 if "Δ 3.1852250056378315" in l)
delta = float(re.search(r"Δ (3\.\d+)", dl).group(1))
oracle = next(l for l in r231 if "| 3_oracle_mean | 57.35374316482015" in l)
H = float(oracle.split("|")[5])
print(f"DELTA_MM={delta:.4f} SWAP_HEADROOM_MEAN3_MM={H:.3f}")
for k in (1, 2, 4, 8, 16, 32):
    print(f"LEVEL {k}xDelta={k*delta:.2f}mm below_headroom={k*delta < H}")
print(f"G_DIRECT_SET_SECONDS={tg} P_DEL_SET_SECONDS={tp} SYN_RUN_SECONDS={t_syn} REAL_RUN_SECONDS={t_real} SLOWDOWN={t_real/t_syn:.3f}")
def plan(name, ng, npd):
    base = (ng*tg + npd*tp)/3600
    print(f"PLAN {name} g_direct_sets={ng} p_del_sets={npd} hours_at_synthetic_speed={base:.1f} hours_at_real_run_slowdown={base*t_real/t_syn:.1f}")
plan("fable_answer", 13, 4)
plan("reviewer_cl709", 11, 4)
plan("codex_answer_two_forms_plus_negative", 8, 4)
