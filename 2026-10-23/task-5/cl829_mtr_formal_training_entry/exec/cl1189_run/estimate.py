"""CL1186 section 2 with CL1189 section 2 item 4: when seed 06 is done on 241 (twin and zero rows), and the start time of the waiter of seed 08. usage: python -I -B estimate.py LOOK_TWIN"""
import re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cl1138_gpu1/s08_move_r2"))
import move_count as M
t = Path(sys.argv[1]).read_text(encoding="utf-8"); at = lambda s: time.mktime(time.strptime("2026-12-" + s, "%Y-%m-%d %H:%M")); hm = lambda x: time.strftime("%m-%d %H:%M", time.localtime(x))
now = at("14 " + re.search(r"READ 2026-12-14T(\d\d:\d\d)", t).group(1)); left = int(re.search(r"left (\d+)", t).group(1)); slow = float(re.search(r"SINCE_1420 minutes \S+ rate (\S+)", t).group(1))
b = {m[0]: int(m[1]) for m in re.findall(r"BLOCK (\d\d:\d\d) windows \d+ actions (\d+)", t)}
alone = sum(b[k] for k in ("14:00", "14:05", "14:10")) / 900
done = int(re.search(r"^(\d+) \S+CHECK.jsonl", t, re.M).group(1)); row_end = now + (750 - done) / ((done - 385) / 10.78) * 60
twin = row_end + (left - slow * (row_end - now)) / alone
rest = sum(v for g, v in M.ZERO.items()) - M.ZERO[next(g for g in M.ZERO if "750" in g and "1500" in g and not g.strip("_").startswith("1500"))]
print("SEGMENTS", list(M.ZERO)[:3], "total", sum(M.ZERO.values()))
print("EST zero row 750-1500 ends %s ; twin: %.2f per s with the zero row, %.2f without it (14:00 to 14:15), end %s" % (hm(row_end), slow, alone, hm(twin)))
for r in (211, 420):
    e = twin + rest / r; s = e + 5400 - 28800
    print("EST the other zero rows %d forwards after the twin at %d per s: seed 06 done %s, waiter of 08 not before %s" % (rest, r, hm(e), hm(s)))
