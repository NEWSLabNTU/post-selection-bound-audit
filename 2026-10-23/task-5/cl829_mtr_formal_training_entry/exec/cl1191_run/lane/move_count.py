"""CL1154 section 2: how many zero segments of seed 08 go to 241 GPU1. One formula, no judgement; reads three stored readings (read_move_*.sh), computes nothing else.

    N = the largest n in 1..f with   A + Z(n)/u  <=  (W - Z(n))/(v133 + v139) + O*k/2 ,      N = 0 when there is none

  Z(n)  forward passes of the last n free segments of 08 (arm V + arm R; the same windows as in seed 06, so the same numbers)      f  how many of 08's rows are free
  u     the SLOWEST of the eight segments of seed 06 measured on 241: passes / seconds of its computing steps (CL1190: program start to program end;
        a segment computed in several goes: all its goes added, passes and seconds; pauses, checks and the next start are not in it)
  v133, v139   the FASTEST segment of each host among its last eight computed ones (rows_per_s of SQ_COMPUTED, or passes / seconds of a zero segment)
  W     passes of every row of the two tables (80 noise rows, 16 zero rows) that nobody has claimed yet; rows being computed count as nothing
  k     order rows not claimed yet      O  seconds of one order row: the smaller of 5400 s (low end of the delivered table) and what row "order 06" took on 241
  A     900 s for reserving, sending the rows and the first check of the card
Right side: the earliest moment 133 and 139 can be through if all rows but the last n are theirs. So 241 is through no later than they are, and since the removed
rows are the last of the table, the rows before them are not moved: the end with N > 0 is never later than the end with N = 0 at these speeds. A slow 241 gives 0.
Seed 06 runs on 241 in three work folders (CL1166): each has its own log, the steps of a segment are read in the log of the folder that computed it.
A missing number (a host without a computed segment, fewer than eight segments of 06, no end mark "RUN_241_END rc 0", a STOP_ALL) gives 0 too, with the reason.
usage: python -I -B move_count.py READ_241.txt READ_133.txt READ_139.txt      last line: MOVE_COUNT N | reason"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SEG = {"0 750": (447736, 427862), "750 1500": (415047, 395312), "1500 2250": (415963, 396397), "2250 3000": (397338, 377146), "3000 3750": (404388, 384617), "3750 4500": (372582, 352935),
       "4500 5250": (378429, 358763), "5250 5858": (319303, 303428)}     # (N2 arm, N1 arm), from the NOISE_END receipts of the registered 0.1 m arms of seed 07
assert [sum(x[i] for x in SEG.values()) for i in (0, 1)] == [3150786, 2996460]
ZERO = {g: sum(x) for g, x in SEG.items()}
A, O_LOW = 900, 5400
ts = lambda s: datetime.strptime(s.replace("+08:00", "+0800"), "%Y-%m-%dT%H:%M:%S%z").timestamp()


def noise(name):
    """Passes of one of the 80 rows, named as its claim file: 08__reg_n2_0p01m__seg_0000_0750 (one N2 arm) or 07__amp1_0p3m__seg_... (N1 and N1b)."""
    s, kind, g = name.split("__")
    n2, n1 = SEG["%d %d" % tuple(int(x) for x in g[4:].split("_"))]
    return 2 * n1 if kind.startswith("amp") else {"reg_n2_0p01m": n2}[kind]


def spans(lines):
    """row -> seconds from its claim to the next claim (or to the answer that none is left) in a zero queue's log."""
    at = [(ts(w[0]), " ".join(w[3:]) if w[1] == "ZQ_CLAIMED" else None) for w in (x.split(" ") for x in lines) if w[1:2] and w[1] in ("ZQ_CLAIMED", "ZQ_NO_ROW")]
    return {a[1]: b[0] - a[0] for a, b in zip(at, at[1:]) if a[1]}


def computed(read):
    """CL1190: segment of seed 06 -> [passes, seconds] over all its finished computing steps; only segments with the mark ZQ_ROW_DONE. A step without a NOISE_END receipt adds its seconds and no passes."""
    rows, begun, out = {}, {}, {}
    for x in read["NEND06"]:
        folder, log, _, doc = x.split(" ", 3)
        rows[folder, log] = sum(json.loads(doc)["rows"].values())
    for x in read["STEP06"]:
        w = x.split(" ")
        if w[2] == "ZQ_STEP":
            begun[w[0], w[3]] = (ts(w[1]), w[5])
        elif (w[0], w[3]) in begun:
            t, log = begun.pop((w[0], w[3]))
            d = out.setdefault("%d %d" % tuple(int(v) for v in w[3].split("_")[2:]), [0, 0.0])
            d[0] += rows.get((w[0], log), 0)
            d[1] += ts(w[1]) - t
    done = {x.split(" zero 06 ")[1].strip() for x in read["DONE06"]}
    return {g: d for g, d in out.items() if g in done and d[0] and d[1] > 0}


def speed(read):
    """The fastest of the last eight computed segments of a host."""
    v = [float(m.group(1)) for m in (re.search(r" SQ_COMPUTED .*rows_per_s: ([0-9.]+)", x) for x in read["SQ"]) if m]
    v += [ZERO[r[8:]] / s for r, s in spans(read["ZQ"]).items() if r.startswith("zero ")]
    return max(v[-8:]) if v else None


def parse(text):
    d = {k: [] for k in ("SQ", "ZQ", "ZQ_gpu0", "ZQ_gpu1b", "STEP06", "NEND06", "DONE06", "SHARE_ROW", "SHARE_CLAIM", "ZERO_ROW", "ZERO_CLAIM", "STOP_ALL", "READ_END")}
    for x in text.replace("\r", "").splitlines():
        k, _, v = x.partition(" ")
        if k in d:
            d[k].append(v)
    if not d["READ_END"]:
        raise SystemExit("MOVE_COUNT 0 | a reading is not complete")
    return d


def count(free, w, k, u, v, o):
    """The formula itself. free: segments of 08 not claimed, in table order."""
    z, best, shown = 0, 0, []
    for n in range(1, len(free) + 1):
        z += ZERO[free[-n]]
        left, right = A + z / u, (w - z) / v + o * k / 2
        shown.append("n %d: 241 %.0f s, 133 and 139 %.0f s" % (n, left, right))
        if left <= right:
            best = n
    return best, shown


def main(r241, r133, r139):
    if not any(re.search(r"RUN_241_END rc 0\b", x) for x in r241["ZQ"]):
        return 0, "seed 06 on 241 has no end mark with rc 0"
    if r139["STOP_ALL"] != ["none"]:
        return 0, "STOP_ALL is written on 139: %s" % r139["STOP_ALL"]
    s = {k: v for x in ("ZQ_gpu0", "ZQ_gpu1b", "ZQ") for k, v in spans(r241[x]).items()}
    here = {g: p / x for g, (p, x) in computed(r241).items()}
    if set(here) != set(ZERO):
        return 0, "only %d of 8 segments of seed 06 are measured on 241" % len(here)
    v = [speed(r133), speed(r139)]
    if None in v:
        return 0, "no computed segment of %s" % ("133" if v[0] is None else "139")
    taken = {x.split(" ")[0] for x in r139["ZERO_CLAIM"]}
    left = [x for x in r139["ZERO_ROW"] if x.replace(" ", "__") not in taken]
    share = set(r139["SHARE_CLAIM"])
    rows80 = [x.replace(" ", "__") for x in r139["SHARE_ROW"]]
    if len(rows80) != 80 or len(r139["ZERO_ROW"]) != 18 or not share <= set(rows80):
        return 0, "the tables were not read whole"
    free = [x[8:] for x in left if x.startswith("zero 08 ")]
    w = sum(noise(x) for x in rows80 if x not in share) + sum(ZERO[x[8:]] for x in left if x.startswith("zero "))
    k, o, u = sum(x.startswith("order ") for x in left), min(O_LOW, s["order 06"]), min(here.values())
    n, shown = count(free, w, k, u, sum(v), o)
    print("INPUT u %.1f passes/s (slowest of 06 on 241, the eight: %s)" % (u, ", ".join("%.0f" % here[g] for g in SEG)))
    print("INPUT v133 %.1f v139 %.1f passes/s ; W %d passes in %d rows nobody claimed ; k %d ; O %.0f s ; A %d s ; f %d free rows of 08" % (v[0], v[1], w, len(rows80) - len(share) + sum(x.startswith("zero ") for x in left), k, o, A, len(free)))
    print("\n".join("FORMULA " + x for x in shown))
    return n, "the formula" if shown else "no row of 08 is free"


if __name__ == "__main__":
    n, why = main(*(parse(Path(p).read_text(encoding="utf-8", errors="replace")) for p in sys.argv[1:4]))
    print("MOVE_COUNT %d | %s" % (n, why))
