"""CL1191 section 4: what GPU0 as a second lane for the zero rows of seed 08 would save. An estimate from stored readings; the frozen move_count.count() gives N. Starts nothing.
usage: python -I -B estimate_gpu0.py READ_133 READ_139 "2026-12-14 15:34" U1 U0      U1, U0: passes per s of a zero segment on 241 GPU1 and GPU0"""
import re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "lane")); import move_count as M
r3, r9 = (M.parse(Path(p).read_text(encoding="utf-8", errors="replace")) for p in sys.argv[1:3]); T0 = time.mktime(time.strptime(sys.argv[3], "%Y-%m-%d %H:%M")); U1, U0 = map(float, sys.argv[4:6])
sp = lambda r: [float(m.group(1)) for m in (re.search(r" SQ_COMPUTED .*rows_per_s: ([0-9.]+)", x) for x in r["SQ"]) if m][-8:]
v3, v9 = sp(r3), sp(r9); m3, m9 = sum(v3) / len(v3), sum(v9) / len(v9); taken = set(r9["SHARE_CLAIM"]); rows80 = [x.replace(" ", "__") for x in r9["SHARE_ROW"]]; left80 = [x for x in rows80 if x not in taken]
own = [x for x in r9["SQ"] if re.search(r" SQ_COMPUTED own 06 reg_n2_0p01m seg_(0000|0750|1500|2250)", x)]; own_left = list(M.SEG)[len(own):4]     # the last list of 139's own rows: 06, the first four segments
print("EST speeds: 133 mean %.0f, fastest %.0f ; 139 mean %.0f, fastest %.0f passes/s ; 80 rows not claimed: %d ; own 06 n2 rows 139 still has: %d" % (m3, max(v3), m9, max(v9), len(left80), len(own_left)))
hm = lambda t: time.strftime("%m-%d %H:%M", time.localtime(t)); D = 60.0
def run(tmove, mode, gpu0=0):
    """Both hosts take the rows in table order; at tmove N rows of 08 leave the table. mode: none, frozen, two"""
    jobs = [("n", M.noise(x)) for x in left80] + [("order", 5400.0)] * 2 + [("07", M.ZERO[g]) for g in M.SEG] + [("08", M.ZERO[g]) for g in M.SEG]
    at = {"133": T0, "139": T0 + sum(M.SEG[g][0] for g in own_left) / m9}; n = None; end241 = None
    while jobs or n is None:
        h = min(at, key=at.get)
        if n is None and (at[h] >= tmove or not jobs):
            free = [g for g, k in zip([g for g in M.SEG], range(8))][8 - sum(k == "08" for k, _ in jobs):]; w = sum(x for k, x in jobs if k != "order"); k = sum(x[0] == "order" for x in jobs); u = {"none": 1e-9, "frozen": U1, "two": U1 + U0}[mode]
            n = M.count(free, w, k, u, max(v3) + max(v9), 5400)[0]; mine = [M.ZERO[g] for g in free[len(free) - n:]]; jobs = jobs[:len(jobs) - n] if n else jobs
            lanes = [[tmove + M.A, U1]] + ([[max(tmove, gpu0) + M.A, U0]] if gpu0 else [])
            for z in mine:
                q = min(lanes, key=lambda l: l[0] + z / l[1]); q[0] += z / q[1] + D
            end241 = max([l[0] for l in lanes]) if n else None
            continue
        if not jobs: break
        kind, x = jobs.pop(0); at[h] += x if kind == "order" else x / {"133": m3, "139": m9}[h] + D
    e = max(at.values()); return n, e, end241, max(e, end241 or 0)
for hour in ("2026-12-14 22:15", "2026-12-14 23:15", "2026-12-15 00:30"):
    t = time.mktime(time.strptime(hour, "%Y-%m-%d %H:%M"))
    for name, mode, g in (("no move", "none", 0), ("GPU1 alone, formula as it is", "frozen", 0), ("with GPU0, same N", "frozen", t), ("with GPU0, u = sum of both lanes", "two", t)):
        n, e, e241, last = run(t, mode, g); print("EST check of 08 passed %s | %-33s | N %d | 133 and 139 through %s | 241 through %s | all zero rows %s" % (hm(t), name, n, hm(e), hm(e241) if e241 else "-", hm(last)))
