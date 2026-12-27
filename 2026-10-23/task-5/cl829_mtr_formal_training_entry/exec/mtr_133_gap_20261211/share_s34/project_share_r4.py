"""End of the 80 shared rows from the state of the queue on 133 (science coordinator's request of 12-13 18:26). Replaces the time model of project_now_r2.py:
time = rows / measured rows per second + measured gap between two segments; the rows per window range are the same for all seeds.
133: speeds from its own SQ_COMPUTED lines (0.1 m, N2 0.01 m; curves as soon as one is computed). 139: cannot be measured before its certificate part ends,
so three cases: the mean of its four seed-07 0.1 m segments, the fastest and the slowest of them. The read-back of the certificate is assumed done before
139 reaches a curve (its own twenty segments come first). An extrapolation, not a measurement.
usage: project_share_r4.py REC133 "MM-DD HH:MM" "MM-DD HH:MM" OUT      REC133 = output of read_turn_133_r*.sh; the two times = end of certificate part A (early, late)"""
import datetime, json, re, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent; TZ = datetime.timezone(datetime.timedelta(hours=8))
hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M"); ts = lambda s: datetime.datetime.fromisoformat(s).timestamp()
at = lambda s: datetime.datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M").replace(tzinfo=TZ).timestamp()
key = lambda a: "amp" if a.startswith("amp") else a; mean = lambda v: sum(v) / len(v); out = []
def say(s): out.append(s); print(s)
R, base139 = {}, []
for h, p in (("139", "ssh139_21_idle_stdout.txt"), ("133", "ssh133_26_idle_stdout.txt")):
    for l in (G / "records" / p).read_text(encoding="utf-8").splitlines():
        if l.startswith("NOISE_END "):
            j = json.loads(l[10:]); n = j["rows"]; g = "seg_%04d_%04d" % tuple(j["range"])
            R[g] = {"reg_0p1m": sum(n.values()), "reg_n2_0p01m": n["n2"], "amp": n["n1"] + n["n1b"]}
            if h == "139": base139.append((sum(n.values()), j["loop_seconds"]))
assert len(R) == 8 and len(base139) == 4
ev, seen = [], set()
for l in open(sys.argv[1], encoding="utf-8"):
    m = re.search(r"(2026-\S+\+08:00) (SQ_\S+) ?(.*)", l)
    if m and m.group(0).strip() not in seen: seen.add(m.group(0).strip()); ev.append((ts(m.group(1)), m.group(2), m.group(3).split()))
ev.sort(key=lambda e: e[0]); done, claims, starts, gaps, prev = [], [], {}, [], None
for t, k, w in ev:
    if k == "SQ_SEGMENT_START": starts[tuple(w[1:4])] = t
    if k == "SQ_CLAIMED": claims.append((t, int(w[0]), tuple(w[1:4])))
    if k == "SQ_COMPUTED":
        d = dict(zip([x.rstrip(":") for x in w[4::2]], map(float, w[5::2]))); done.append((t, w[0], tuple(w[1:4]), d))
        if prev: gaps.append(t - prev - d["loop_seconds"])
        prev = t
rate = {}
for t, w, (s, a, g), d in done:
    r = R[g][key(a)] / d["loop_seconds"]; rate.setdefault((w, key(a)), []).append((R[g][key(a)], d["loop_seconds"]))
    assert abs(r - d.get("rows_per_s", r)) < 1.0, (g, r, d)
    if w == "shared": say("SHARED_ROW %s %s %s computed %s loop_seconds %.1f rows %d rows_per_s %.1f write_wait %.1f write_drain %.1f" % (s, a, g, hm(t), d["loop_seconds"], R[g][key(a)], r, d.get("write_wait_s", -1), d.get("write_drain_s", -1)))
sp = {k: sum(x for x, _ in v) / sum(y for _, y in v) for k, v in rate.items()}
for k, v in sorted(sp.items()): say("SPEED 133 %s %s %.1f rows/s from %d segments" % (k[0], k[1], v, len(rate[k])))
over = sorted(gaps)[len(gaps) // 2]; say("GAP 133 between two computed segments beyond the loop: median %.0f s of %d" % (over, len(gaps)))
n2 = sp.get(("shared", "reg_n2_0p01m"), sp.get(("own", "reg_n2_0p01m"))); cur = sp.get(("shared", "amp"))
curves = [("measured", cur)] if cur else [("as N2", n2), ("as the fastest 0.1 m", 624.0)]
TABLE = [tuple(l.split()) for l in (G / "share_s34" / "SHARE_TABLE.txt").read_text(encoding="utf-8").splitlines() if l.strip()]; assert len(TABLE) == 80
mine = [c[2] for c in claims]; assert mine == TABLE[:len(mine)], "claims of 133 are not the head of the table: 139 has claimed too"
comp = {x[2] for x in done if x[1] == "shared"}; left = [c for c in claims if c[2] not in comp]
say("CLAIMED by 133: %d, computed %d, rows not claimed %d" % (len(mine), len(comp), 80 - len(mine)))
LOW = ["seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000"]; OWN139 = ["reg_0p1m"] * 3 + ["reg_n2_0p01m"] * 2
s139 = {"mean": sum(a for a, _ in base139) / sum(b for _, b in base139), "fast": max(a / b for a, b in base139), "slow": min(a / b for a, b in base139)}
now = max(e[0] for e in ev); res = {}
open_own = [(t, k) for k, t in starts.items() if k not in {x[2] for x in done} and k not in mine]; assert len(open_own) <= 1
if open_own: say("OWN_RUNNING on 133: %s %s %s since %s" % (*open_own[0][1], hm(open_own[0][0])))
for cname, c in curves:
    v133 = {"reg_n2_0p01m": n2, "amp": c}
    for sname in ("fast", "mean", "slow"):
        f = s139[sname] / sp[("own", "reg_0p1m")] if ("own", "reg_0p1m") in sp else s139[sname] / 590.0
        v139 = {"reg_0p1m": s139[sname], "reg_n2_0p01m": n2 * f, "amp": c * f}
        for ce in sys.argv[2:4]:
            t = {"139": at(ce), "133": now}; cnt = {"139": 0, "133": len(mine)}
            for a in OWN139:
                for g in LOW: t["139"] += R[g][a] / v139[a] + over
            own139 = t["139"]
            for st, (s, a, g) in open_own: t["133"] = max(now, st + R[g][key(a)] / sp[("own", key(a))] + over)
            for ct, _, (s, a, g) in left: t["133"] = max(now, starts.get((s, a, g), ct) + R[g][key(a)] / v133[key(a)] + over)
            firstcurve = None
            for s, a, g in TABLE[len(mine):]:
                h = min(t, key=t.get); t[h] += R[g][key(a)] / (v133 if h == "133" else v139)[key(a)] + over; cnt[h] += 1
                if a.startswith("amp") and firstcurve is None: firstcurve = (h, t[h])
            e = max(t.values()); res[cname, sname, ce] = e
            say("CASE curve speed %s (%.0f rows/s on 133), 139 %s (%.0f rows/s at 0.1 m), certificate part A ends %s: own work of 139 ends %s; all 80 rows %s; rows 139 %d, 133 %d%s" %
                (cname, c, sname, s139[sname], ce, hm(own139), hm(e), cnt["139"], cnt["133"], "; first curve %s on %s" % (hm(firstcurve[1]), firstcurve[0]) if firstcurve else ""))
for sname in ("fast", "mean", "slow"):
    x = [e for k, e in res.items() if k[1] == sname]; say("RANGE 139 %s: all 80 rows computed %s to %s" % (sname, hm(min(x)), hm(max(x))))
Path(sys.argv[4]).open("x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
