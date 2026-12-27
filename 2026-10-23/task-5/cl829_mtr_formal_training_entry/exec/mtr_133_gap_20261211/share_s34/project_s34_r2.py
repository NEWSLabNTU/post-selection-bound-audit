"""r2 (r1 gave the forward time per window of the range, not per window with candidates). CL1020-34: timetable with both hosts on the shared table, extrapolated from the seed-07 0.1 m segments (same windows and rows), as
project_s35_r1.py (0cc8b71c) did. Simulation: own items in order, then the 80 shared rows in table order to the host that is free first.
usage: python project_s34_r1.py REC139 REC133 START_139 START_133 [WRITE_S_PER_WINDOW]      START = "MM-DD HH:MM" card free"""
import datetime, json, sys
TZ = datetime.timezone(datetime.timedelta(hours=8)); hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
S = {}
for h, p in (("139", sys.argv[1]), ("133", sys.argv[2])):
    for l in open(p, encoding="utf-8"):
        if l.startswith("NOISE_END "):
            j = json.loads(l[10:]); n = j["rows"]; tot = sum(n.values())
            S["seg_%04d_%04d" % tuple(j["range"])] = dict(h=h, rows=tot, n2=n["n2"], c=(n["n1"] + n["n1b"]) / tot, sec=j["loop_seconds"], by=j["bytes"], w=j["range"][1] - j["range"][0])
assert len(S) == 8
rate = {h: sum(v["rows"] for v in S.values() if v["h"] == h) / sum(v["sec"] for v in S.values() if v["h"] == h) for h in ("139", "133")}
part = {"reg_0p1m": lambda v: 1.0, "reg_n2_0p01m": lambda v: v["n2"] / v["rows"], "amp": lambda v: v["c"]}
key = lambda a: "amp" if a.startswith("amp") else a
OVER = 45                                                                  # model build, gates and receipts per segment
def sec(host, a, g):
    v = S[g]; return v["sec"] * part[key(a)](v) * (1 if v["h"] == host else rate[v["h"]] / rate[host]) + OVER
gb = lambda a, g: S[g]["by"] * part[key(a)](S[g]) / 1e9
LOW, HIGH = ["seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000"], ["seg_5250_5858", "seg_4500_5250", "seg_3750_4500", "seg_3000_3750"]
OWN = [("06", "reg_0p1m"), ("08", "reg_0p1m"), ("07", "reg_0p1m"), ("07", "reg_n2_0p01m"), ("06", "reg_n2_0p01m")]
start = lambda s: datetime.datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M").replace(tzinfo=TZ).timestamp()
t = {"139": start(sys.argv[3]), "133": start(sys.argv[4])}; disk = {"139": 0.0, "133": 0.0}; cnt = {"139": 0, "133": 0}; nas = 0.0
for h, segs in (("139", LOW), ("133", HIGH)):
    for s, a in OWN:
        a0 = t[h]
        for g in segs: t[h] += sec(h, a, g); disk[h] += gb(a, g)
        print("OWN %s seed %s %s: %s to %s" % (h, s, a, hm(a0), hm(t[h])))
alone = t["139"]; last = {}
for l in open("SHARE_TABLE.txt"):
    s, a, g = l.split(); h = min(t, key=t.get); d = sec(h, a, g)
    last.setdefault((s, a), [t[h], 0]); t[h] += d; last[(s, a)][1] = max(last[(s, a)][1], t[h]); cnt[h] += 1
    alone += sec("139", a, g)
    if h == "139": disk[h] += gb(a, g)
    else: nas += gb(a, g)
for (s, a), (x, y) in last.items(): print("SHARED seed %s %s: %s to %s" % (s, a, hm(x), hm(y)))
print("END_OWN_AND_SHARED 139 %s, 133 %s" % (hm(t["139"]), hm(t["133"])))
print("END both %s (139 alone it would be %s); shared segments 139 %d, 133 %d; disk 139 %.0f GB, 133 %.0f GB, straight to the NAS %.0f GB" % (hm(max(t.values())), hm(alone), cnt["139"], cnt["133"], disk["139"], disk["133"], nas))
v = S["seg_3000_3750"]; fw = v["sec"] * v["c"]
print("FORWARD 133 segment 3000-3750, N1 and N1b: %.0f s (its share of the seed-07 0.1 m run); the same segment written to the NAS: serial 703.7 s = %.0f %%, 6 threads 413.5 s = %.0f %%" % (fw, 100 * 703.7 / fw, 100 * 413.5 / fw))
