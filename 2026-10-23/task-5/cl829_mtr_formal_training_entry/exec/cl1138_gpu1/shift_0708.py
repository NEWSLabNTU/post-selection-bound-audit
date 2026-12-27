"""The four rows of seeds 07 and 08 in QUEUE_TABLE (records/ESTIMATE_01.txt), moved by the new end of the 80 noise rows (records/PROJECTION_SHARE_04.txt). Durations unchanged; without the move to 241.
usage: python -I -B shift_0708.py"""
import re
from datetime import datetime, timedelta
from pathlib import Path
X = Path(__file__).resolve().parent
at = lambda s: datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M")
old = [at("12-14 14:31"), at("12-14 17:36")]
t = (X.parent / "mtr_133_gap_20261211/records/PROJECTION_SHARE_04.txt").read_text(encoding="utf-8")
new = [at(re.search(r"CASE %s: .* 80 rows end (12-1\d \d\d:\d\d)" % n, t).group(1)) for n in ("they leave now", "the other programs stay")]
d = [b - a for a, b in zip(old, new)]
print("END OF THE 80 ROWS %s to %s ; moved by %s and %s" % (*(x.strftime("%m-%d %H:%M") for x in new), *d))
for l in (X / "records/ESTIMATE_01.txt").read_text(encoding="utf-8").splitlines():
    if re.match("QUEUE 0[78] ; (order|zero)", l):
        f = l.split(" ; ")
        e = [at(x) + k for x, k in zip(f[5].split(" - "), d)]
        print("%s ; %s ; ends %s to %s" % (f[0], f[1], *(x.strftime("%m-%d %H:%M") for x in e)))
