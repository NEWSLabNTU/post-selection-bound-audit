"""CL1002 critical-path arithmetic. All times UTC+08. Every anchor and duration carries its source tag.

Usage: python -I schedule_cl1002.py <out_txt>
Durations are (low, high) hours. Ends are start_low+dur_low .. start_high+dur_high.
Deadlines: ICML 2027 abstract 2027-01-14 AoE, full paper 2027-01-22 AoE (AoE = UTC-12, i.e. 23:59 AoE = next day 19:59 UTC+08).
"""
import sys
from datetime import datetime, timedelta

FMT = "%m-%d %H:%M"


def t(s):
    return datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M") if not s.startswith("2027") else datetime.strptime(s, "%Y-%m-%d %H:%M")


ABSTRACT = datetime(2027, 1, 15, 19, 59)
FULL = datetime(2027, 1, 23, 19, 59)
lines = []


def out(s=""):
    lines.append(s)


def span(name, start, dur, src):
    s0, s1 = start
    d0, d1 = dur
    e0, e1 = s0 + timedelta(hours=d0), s1 + timedelta(hours=d1)
    out(f"{name}: start {s0.strftime(FMT)}..{s1.strftime(FMT)} + {d0:.1f}..{d1:.1f} h -> end {e0.strftime(FMT)}..{e1.strftime(FMT)} | {src}")
    return (e0, e1)


def later(a, b):
    return (max(a[0], b[0]), max(a[1], b[1]))


out("CL1002 schedule arithmetic, UTC+08")
out(f"abstract deadline in UTC+08: {ABSTRACT}; full deadline in UTC+08: {FULL}")
out()

# --- rates
mtr_nuplan_seed = (40 * 2.9, 40 * 2.9)  # 2.9 h/epoch, ledger tail line 5 (审查（6）11:14), 40 epochs; MIG speed unknown
wf_womd_seed = (65.5, 78.7)              # SCHEDULE_WAYFORMER_WOMD line 64 (C56/C57)
cl807_prod_seed = (37.72, 37.72)         # 06 production 37 h 43 min, ledger C06 line 54
mtr_womd_epoch = (0.83, 1.27)            # ledger C06 line 58 (13 epochs 00:09->11:00-11:40) and CL994 4.5 (18 epochs in 22.8 h)
dense_ledger_seed = (46.0, 46.0)         # ledger C06 line 59 (00:17 reading, 19.93 rows/s)
dense_noise_subset_seed = (237.0 * 14.76 / 19.93, 237.0)  # CRITICAL_PATH_NDPNET_DENSETNT line 60 at 14.76/s, rescaled to 19.93/s (assumption: linear in forward rate)

out("[142 MIG] Wayformer nuPlan / CL807 / Wayformer WOMD / MTR nuPlan 08")
s08gpu = span("CL807 08 GPU segment", (t("12-07 10:23"), t("12-07 10:23")), (3.72, 3.72), "start ledger C06 line 125; 07 measured 3 h 43 min, line 112")
rel07 = (t("12-07 16:00"), t("12-07 22:00"))  # assumption: owner decides r1/r2 and signs this afternoon/evening
p07 = span("CL807 07 production", later(s08gpu, rel07), cl807_prod_seed, "06 production 37 h 43 min (ledger C06 line 54); release time assumed")
p08 = span("CL807 08 production", p07, cl807_prod_seed, "same rate; 08 release assumed ready by then")
out("  NOTE: 11:14 gate (ledger tail line 5) says MTR a0002 ends ~12-08 00:00-06:00, inside 07 production; r1 would stop production (r2 or acceptance pending owner).")
wf_mig = span("Wayformer WOMD seed on MIG (S2 plan)", p08, wf_womd_seed, "S2 MIG order (CL994 4.4); training rate SCHEDULE_WAYFORMER_WOMD line 65")
mtr08 = span("MTR nuPlan 08 on MIG (after WOMD + 60-90 min MIG acceptance)", (wf_mig[0] + timedelta(hours=1), wf_mig[1] + timedelta(hours=1.5)), mtr_nuplan_seed, "GPU1 rate applied to MIG: cross-device estimate (CL994 4.5 says MIG speed not measured)")
out()

out("[142 GPU1] MTR nuPlan 06 -> Wayformer WOMD x2 -> MTR nuPlan 07")
mtr06 = (t("12-08 00:00"), t("12-08 06:00"))
out(f"MTR nuPlan 06 end: {mtr06[0].strftime(FMT)}..{mtr06[1].strftime(FMT)} | 审查（6） 11:14 estimate, ledger tail line 5")
cache = (t("12-08 18:00"), t("12-09 12:00"))
out(f"Wayformer WOMD cache accepted + v1.0 freeze + T1 (assumption): {cache[0].strftime(FMT)}..{cache[1].strftime(FMT)} | estimate: SCHEDULE §1 B6 2.01-16.09 h, B8 3.21 h, other steps no timing; 241 down since 04:26 (ledger C06 line 133)")
wf06 = span("Wayformer WOMD seed 06 on GPU1", later(mtr06, cache), wf_womd_seed, "SCHEDULE_WAYFORMER_WOMD line 65")
third_start = (min(wf06[0], wf_mig[0]), min(wf06[1], wf_mig[1]))
wf3 = span("Wayformer WOMD third seed on first free device (GPU1)", third_start, wf_womd_seed, "S2: third seed on the device freed first (CL994 4.4)")
mtr07 = span("MTR nuPlan 07 on GPU1 after last WOMD seed on GPU1", wf3, mtr_nuplan_seed, "S2 rule CL994 4.4; rate ledger tail line 5")
wf_all = later(wf_mig, wf3)
out(f"Wayformer WOMD all three trained: {wf_all[0].strftime(FMT)}..{wf_all[1].strftime(FMT)}")
mtr_all = later(mtr07, mtr08)
out(f"MTR nuPlan all three trained: {mtr_all[0].strftime(FMT)}..{mtr_all[1].strftime(FMT)}")
out()

out("[241 GPU1] MTR WOMD")
back241 = (t("12-07 18:00"), t("12-08 12:00"))
out(f"241 reachable again (assumption): {back241[0].strftime(FMT)}..{back241[1].strftime(FMT)} | 241 down since 04:26, executor reading (ledger C06 line 133)")
m06 = span("MTR WOMD 06 remaining 9 epochs (31->40)", back241, (9 * mtr_womd_epoch[0], 9 * mtr_womd_epoch[1]), "stop at epoch 31 POLL_LOG 03:47; rates ledger C06 line 58 and CL994 4.5")
m0708 = span("MTR WOMD 07+08 serial, 80 epochs, no stalls", m06, (80 * mtr_womd_epoch[0], 80 * mtr_womd_epoch[1]), "no restarts counted; launch timeouts every ~2-3 h observed (ledger C06 line 58)")
out()

out("[118 / 133] NDPNet and DenseTNT WOMD")
out("DenseTNT 07 train end 12-07 19:30-20:23; NDPNet 07 ~12-11 00:06; NDPNet 08 12-11 20:09-21:02; DenseTNT 08 12-13 03:05-17:06 | CRITICAL_PATH_NDPNET_DENSETNT lines 28-36 (推断)")
d06 = span("DenseTNT 06 main ledger (133)", (t("12-06 14:58"), t("12-06 14:58")), (46.0, 46.0), "ledger C06 line 59")
d07 = span("DenseTNT 07 ledger serial after 06", (max(d06[0], t("12-07 20:23")), d06[1]), dense_ledger_seed, "serial case; 133 disk blocks 07 now (ledger C06 line 84)")
d08 = span("DenseTNT 08 ledger", (t("12-13 03:05"), t("12-13 17:06")), dense_ledger_seed, "after DenseTNT 08 training")
out(f"DenseTNT noise reading subset per seed: {dense_noise_subset_seed[0]:.1f}..{dense_noise_subset_seed[1]:.1f} h; 3 seeds on one card {3*dense_noise_subset_seed[0]:.0f}..{3*dense_noise_subset_seed[1]:.0f} h = {3*dense_noise_subset_seed[0]/24:.1f}..{3*dense_noise_subset_seed[1]/24:.1f} days")
out("NDPNet ledger and noise throughput: not measured (CRITICAL_PATH_NDPNET_DENSETNT lines 46, 60)")
out()

out("[Margins] days from an end time to the deadlines, minus an assumed paper-writing allowance W (owner decides)")


def margin(name, end):
    for W in (7, 14):
        a = (ABSTRACT - timedelta(days=W) - end).total_seconds() / 86400
        f = (FULL - timedelta(days=W) - end).total_seconds() / 86400
        out(f"  {name} @ {end.strftime(FMT)}  W={W} d: abstract margin {a:+.1f} d, full margin {f:+.1f} d")


margin("Wayformer WOMD trained (late)", wf_all[1])
margin("MTR nuPlan trained (late)", mtr_all[1])
margin("MTR WOMD trained, no stalls (late)", m0708[1])
margin("DenseTNT 08 trained (late)", t("12-13 17:06"))
margin("CL807 08 production (late)", p08[1])

with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
