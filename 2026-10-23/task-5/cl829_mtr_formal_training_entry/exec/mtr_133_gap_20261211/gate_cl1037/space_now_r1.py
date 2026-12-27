"""Will the space gate of 133 (tools/space_gate_r2.py) let the 16 own segments through that are still to run? The gate asks for the DenseTNT reserve
(29,016,860,839 B) plus the expected bytes of the segment, also after DenseTNT has written its output. Gate needs and segment bytes: the SPACE rows of
records/S35_PROJECTION_01.txt; free bytes: the snapshots in records/ssh133_82_fetch_now.txt. Extrapolation. usage: space_now_r1.py OUT"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "records"; out = []; say = lambda s: (out.append(s), print(s))
rows = re.findall(r"^SPACE 133 (seed 0[678] .*?) (\d{4}-\d{4}) gate needs ([\d.]+) GB pass, free after ([\d.]+) GB$", (R / "S35_PROJECTION_01.txt").read_text(encoding="utf-8"), re.M); assert len(rows) == 20
need = [float(x[2]) for x in rows]; after = [float(x[3]) for x in rows]; use = [a - b for a, b in zip([290.8] + after[:-1], after)]
t = (R / "ssh133_82_fetch_now.txt").read_text(encoding="utf-8"); snap = re.findall(r"^SNAPSHOT (\d+) (\S+)$", t, re.M); free = [int(x) / 1e9 for x in re.findall(r"^(\d{11,13}) /$", t, re.M)]; assert len(snap) == len(free) == 19
from datetime import datetime
T = [datetime.fromisoformat(s[1]) for s in snap]; h = lambda i, j: (T[j] - T[i]).total_seconds() / 3600
for i in (3, 6, 12): say("FREE 133 %s %.1f GB to %s %.1f GB: falls %.2f GB per hour while this line writes nothing" % (T[i].strftime("%H:%M"), free[i], T[18].strftime("%H:%M"), free[18], (free[i] - free[18]) / h(i, 18)))
gone = free[3] - free[18]; say("USED since %s: %.1f GB; the whole seed-07 ledger directory of DenseTNT is 29.0 GB" % (T[3].strftime("%H:%M"), gone))
for name, f in (("nothing more is written by others", free[18]), ("DenseTNT writes 29.0 GB in all since 02:28", free[3] - 29.017), ("others go on at 2.5 GB per hour until 12-14 06:00", free[18] - 2.5 * 20)):
    x = f; stop = None
    for k in range(4, 20):
        if x < need[k]: stop = k; break
        x -= use[k]
    say("GATE %s: start %.1f GB; %s" % (name, f, "all 16 own segments pass, %.1f GB left" % x if stop is None else "%d of 16 pass, stops before %s %s (free %.1f, gate %.1f GB)" % (stop - 4, rows[stop][0], rows[stop][1], x, need[stop])))
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
