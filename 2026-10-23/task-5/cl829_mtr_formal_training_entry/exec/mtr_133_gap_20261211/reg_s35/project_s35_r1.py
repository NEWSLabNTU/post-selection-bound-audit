"""CL1017-35: timetable and space account of the new order, extrapolated from the seed-07 0.1 m segments (same windows, rows and
file sizes; float64 sum and the recheck add CPU time that is not in these rates). Nothing here is measured on the new programs.
usage: python project_s35_r1.py REC139 REC133 PARTS139 PARTS133"""
import datetime, json, re, sys
TZ = datetime.timezone(datetime.timedelta(hours=8))
hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
S = {}
for h, p in (("139", sys.argv[1]), ("133", sys.argv[2])):
    for l in open(p, encoding="utf-8"):
        if l.startswith("NOISE_END "):
            j = json.loads(l[10:]); n = j["rows"]; tot = sum(n.values())
            S[tuple(j["range"])] = dict(h=h, rows=tot, n2=n["n2"], c=(n["n1"] + n["n1b"]) / tot, sec=j["loop_seconds"], by=j["bytes"])
assert len(S) == 8 and sum(v["n2"] for v in S.values()) == 3150786
LOW, HIGH = [(0, 750), (750, 1500), (1500, 2250), (2250, 3000)], [(5250, 5858), (4500, 5250), (3750, 4500), (3000, 3750)]
rate = {h: sum(v["rows"] for v in S.values() if v["h"] == h) / sum(v["sec"] for v in S.values() if v["h"] == h) for h in ("139", "133")}
print("RATE rows/s of the seed-07 0.1 m run: 139 %.1f, 133 %.1f" % (rate["139"], rate["133"]))
part = {"reg": lambda v: 1.0, "n2": lambda v: v["n2"] / v["rows"], "amp": lambda v: v["c"]}
def sec(host, r, k):
    v = S[r]; return v["sec"] * part[k](v) * (1 if v["h"] == host else rate[v["h"]] / rate[host])
def gb(r, k): v = S[r]; return v["by"] * part[k](v) / 1e9
last = {}
for h, p in (("A", sys.argv[3]), ("B", sys.argv[4])):
    last[h] = json.loads([l for l in open(p, encoding="utf-8") if l.startswith('{"cum_actions"')][-1])
first = {"A": (67567, 1797062164.8607588), "B": (176306, 1797062435.1)}   # ssh139_48, ssh133_48 at about 16:00
r = {h: (last[h]["cum_actions"] - first[h][0]) / (last[h]["t_end"] - first[h][1]) for h in last}
left = 3150786 - last["A"]["cum_actions"] - last["B"]["cum_actions"]; now = last["B"]["t_end"]; s = left / (r["A"] + r["B"])
print("CERT rates A %.1f B %.1f actions/s, left %d, %.1f h, card free about %s" % (r["A"], r["B"], left, s / 3600, hm(now + s)))
t0 = now + s + 900                                                         # old queue's own zero check, model builds: 15 min allowed
ITEMS = [("06", "reg"), ("08", "reg"), ("07", "reg"), ("07", "n2"), ("06", "n2"), ("08", "n2")]
NAME = {"reg": "0.1 m (N1, N1b, N2)", "n2": "N2 0.01 m", "amp": "curve"}
for host in ("139", "133"):
    t, tot = t0, 0.0
    for sd, k in ITEMS:
        segs = LOW if host == "139" else HIGH
        if (sd, k) == ("08", "n2"): segs = LOW + HIGH if host == "139" else []
        mins = [sec(host, g, k) / 60 for g in segs]; b = sum(gb(g, k) for g in segs); tot += b
        if not segs: print("PLAN %s seed %s %s: on 139" % (host, sd, NAME[k])); continue
        a = t; t += sum(mins) * 60 + 180
        print("PLAN %s seed %s %s: %s min, %.2f h, %.1f GB, %s to %s" % (host, sd, NAME[k], "/".join("%.1f" % m for m in mins), sum(mins) / 60, b, hm(a), hm(t)))
    print("PLAN %s items 1-4: %.1f h, %.0f GB, end %s" % (host, (t - t0) / 3600, tot, hm(t)))
    if host == "139":
        for sd in ("07", "06", "08"):
            m = [sec(host, g, "amp") / 60 for g in LOW + HIGH]; b = 3 * sum(gb(g, "amp") for g in LOW + HIGH); a = t; t += 3 * sum(m) * 60 + 180; tot += b
            print("PLAN 139 curves seed %s: per amplitude %s min = %.2f h; three amplitudes %.1f h, %.0f GB, %s to %s" % (sd, "/".join("%.1f" % x for x in m), sum(m) / 60, sum(m) / 20, b, hm(a), hm(t)))
        print("PLAN 139 all: %.1f h, %.0f GB, end %s" % ((t - t0) / 3600, tot, hm(t)))
free = int(re.search(r"^(\d{11,}) /$", open(sys.argv[4], encoding="utf-8").read(), re.M).group(1)) / 1e9
cert = r["B"] * s * 3079398963 / 176306 / 1e9; need = 29.016860839
print("SPACE 133 free now %.1f GB, certificate part B still %.1f GB" % (free, cert)); f = free - cert
for sd, k in ITEMS[:5]:
    m = None
    for g in HIGH:
        want = need + (S[g]["n2"] * 47415 / 1e9 if m is None else S[g]["n2"] * m); m = max(m or 0, gb(g, k) / S[g]["n2"])
        ok = f >= want; f -= gb(g, k)
        print("SPACE 133 seed %s %s %d-%d gate needs %.1f GB %s, free after %.1f GB" % (sd, NAME[k], g[0], g[1], want, "pass" if ok else "STOP", f))
print("SPACE 133 at the end %.1f GB, above the DenseTNT reserve by %.1f GB" % (f, f - need))
w = [need + S[g]["n2"] * 47415 / 1e9 for g in HIGH]; print("SPACE 133 a further item's first segment would need %.1f GB" % w[0])
