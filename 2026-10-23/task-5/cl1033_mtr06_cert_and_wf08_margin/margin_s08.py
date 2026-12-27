"""CL1033: card-time margin of Wayformer WOMD seed 08 against 2026-12-20 00:00, on 241 GPU1. Estimates only.

usage: python -B margin_s08.py ETA_0708.txt CHECK_EXAMPLE_RELEASE.txt FIT_IDENTITY_241.txt SCHEDULE_TO_1229_20261211.md OUT.txt
Every input number is read from the named files by pattern; a pattern that does not match exactly once stops the script.
Nothing here is a measurement on 241: the speeds 233 and 1000 rows per second are the two cases of the executor's own table.
"""
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path


def one(pattern, text, what):
    m = re.findall(pattern, text, flags=re.M)
    if len(m) != 1:
        raise SystemExit("STOP: %s matched %d times" % (what, len(m)))
    return m[0]


eta, rows, fit, sched = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:5]]
out = []
say = lambda s: out.append(s)

end07 = datetime.strptime("2026-" + one(r"^seed 07: .* end about (12-\d\d \d\d:\d\d)$", eta, "seed 07 end"), "%Y-%m-%d %H:%M")
end08 = datetime.strptime("2026-" + one(r"^seed 08: .* end about (12-\d\d \d\d:\d\d)$", eta, "seed 08 end"), "%Y-%m-%d %H:%M")
seg2_slow, all_slow = map(float, one(r"^HOURS at 233 per second: segment 2 ([\d.]+), all ([\d.]+)$", rows, "hours at 233"))
seg2_fast, all_fast = map(float, one(r"^HOURS at 1000 per second: segment 2 ([\d.]+), all ([\d.]+)$", rows, "hours at 1000"))
fit_start = datetime.strptime(one(r"^3628168 3628132 \S+ +\w{3} (\w{3} \d+ \d\d:\d\d:\d\d 2026) ", fit, "fit launcher start"), "%b %d %H:%M:%S %Y")
row29 = one(r"^\| Wayformer nuPlan \| 转换、第一轮 .*$", sched, "schedule row Wayformer nuPlan")
r1_lo, r1_hi = map(int, one(r"第一轮 (\d+)–(\d+) 卡时", row29, "round 1"))
bf_lo, bf_hi = map(int, one(r"盲终拟合 (\d+)–(\d+) 小时", row29, "blind final fit"))
b7_lo, b7_hi = map(int, one(r"7b (\d+)–(\d+) 小时", row29, "7b"))
ho_lo, ho_hi = map(int, one(r"留出前向 (\d+)–(\d+) 卡时", row29, "held-out forward"))
node = datetime(2026, 12, 20, 0, 0)
f = lambda d: d.strftime("%m-%d %H:%M")
h = lambda a, b: (b - a).total_seconds() / 3600

say("INPUT seed 07 training end %s, seed 08 training end %s (executor's estimate, pace of the last 12 epochs)" % (f(end07), f(end08)))
say("INPUT hours per seed at 233 rows/s: segment 2 %.1f, all segments %.1f; at 1000 rows/s: segment 2 %.1f, all %.1f" % (seg2_slow, all_slow, seg2_fast, all_fast))
say("INPUT nuPlan fit launcher start %s; schedule ranges: round 1 %d-%d h, blind final fit %d-%d h, 7b %d-%d h, held-out forward %d-%d h" % (
    f(fit_start), r1_lo, r1_hi, bf_lo, bf_hi, b7_lo, b7_hi, ho_lo, ho_hi))
say("NODE %s" % f(node))
say("")
a, b = end08 + timedelta(hours=seg2_fast), end08 + timedelta(hours=seg2_slow)
say("A seed 08 main ledger (segment 2) done, card free at its training end: %s (1000/s) to %s (233/s); P6 and segment 1 are not timed and come on top" % (f(a), f(b)))
say("A margin from there to the node: %.1f h to %.1f h (%.1f to %.1f days)" % (h(b, node), h(a, node), h(b, node) / 24, h(a, node) / 24))
say("")
fit_lo, fit_hi = fit_start + timedelta(hours=r1_lo), fit_start + timedelta(hours=r1_hi)
say("B nuPlan fit round 1 ends %s to %s by the schedule range (not a reading of the run)" % (f(fit_lo), f(fit_hi)))
avail_hi, avail_lo = h(fit_lo, node), h(fit_hi, node)
say("B card hours of 241 GPU1 from the fit's end to the node: %.1f (late end) to %.1f (early end)" % (avail_lo, avail_hi))
other_lo, other_hi = bf_lo + b7_lo + ho_lo, bf_hi + b7_hi + ho_hi
say("B other Wayformer nuPlan work listed for this card: %d to %d h" % (other_lo, other_hi))
for name, seg2, allh in (("233/s", seg2_slow, all_slow), ("1000/s", seg2_fast, all_fast)):
    main3, full3 = 3 * seg2, 3 * allh
    say("B at %s: three main ledgers %.1f h; three seeds with zero gates and all noise sets %.1f h" % (name, main3, full3))
    say("B at %s: main ledgers + nuPlan work = %.1f to %.1f h; slack against the card hours: %.1f (worst) to %.1f (best) h" % (
        name, main3 + other_lo, main3 + other_hi, avail_lo - (main3 + other_hi), avail_hi - (main3 + other_lo)))
    say("B at %s: everything on this one card = %.1f to %.1f h; slack: %.1f (worst) to %.1f (best) h" % (
        name, full3 + other_lo, full3 + other_hi, avail_lo - (full3 + other_hi), avail_hi - (full3 + other_lo)))
say("")
say("C seed 08's noise alone after its main ledger, one card to itself: ends %s (1000/s) to %s (233/s)" % (
    f(end08 + timedelta(hours=all_fast)), f(end08 + timedelta(hours=all_slow))))
say("MARGIN_S08_END")
Path(sys.argv[5]).write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
