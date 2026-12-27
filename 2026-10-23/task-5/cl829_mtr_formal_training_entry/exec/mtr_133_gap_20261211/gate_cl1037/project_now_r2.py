"""Timetable of the shared queue on both hosts after the facts of 12-13 10:12. Model and segment times as share_s34/project_s34_r2.py (seed-07 0.1 m
segments of both hosts). New here: seed 06 0.1 m of 133 is done (taken out); 139 starts when the certificate part A ends; 133 starts when the
DenseTNT ledger ends; two cases for the 80 shared rows: both hosts claim, or 139 alone (133 goes to other work after its own items).
Extrapolation, not a measurement. usage: project_now_r2.py OUT. r2: adds the case that the DenseTNT ledger ends 12-13 12:00."""
import datetime, json, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent; TZ = datetime.timezone(datetime.timedelta(hours=8))
hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
at = lambda s: datetime.datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M").replace(tzinfo=TZ).timestamp()
S = {}
for h, p in (("139", "ssh139_21_idle_stdout.txt"), ("133", "ssh133_26_idle_stdout.txt")):
    for l in (G / "records" / p).read_text(encoding="utf-8").splitlines():
        if l.startswith("NOISE_END "):
            j = json.loads(l[10:]); n = j["rows"]; tot = sum(n.values())
            S["seg_%04d_%04d" % tuple(j["range"])] = dict(h=h, rows=tot, n2=n["n2"], c=(n["n1"] + n["n1b"]) / tot, sec=j["loop_seconds"])
assert len(S) == 8 and sum(v["h"] == "139" for v in S.values()) == 4
rate = {h: sum(v["rows"] for v in S.values() if v["h"] == h) / sum(v["sec"] for v in S.values() if v["h"] == h) for h in ("139", "133")}
part = {"reg_0p1m": lambda v: 1.0, "reg_n2_0p01m": lambda v: v["n2"] / v["rows"], "amp": lambda v: v["c"]}
key = lambda a: "amp" if a.startswith("amp") else a; OVER = 45
sec = lambda host, a, g: S[g]["sec"] * part[key(a)](S[g]) * (1 if S[g]["h"] == host else rate[S[g]["h"]] / rate[host]) + OVER
LOW, HIGH = ["seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000"], ["seg_5250_5858", "seg_4500_5250", "seg_3750_4500", "seg_3000_3750"]
OWN = [("06", "reg_0p1m"), ("08", "reg_0p1m"), ("07", "reg_0p1m"), ("07", "reg_n2_0p01m"), ("06", "reg_n2_0p01m")]
TABLE = [l.split() for l in (G / "share_s34" / "SHARE_TABLE.txt").read_text(encoding="utf-8").splitlines() if l.strip()]; assert len(TABLE) == 80
out = []; say = lambda s: (out.append(s), print(s))
real = {"seg_5250_5858": 1507.8901, "seg_4500_5250": 1833.3505, "seg_3750_4500": 2139.2148, "seg_3000_3750": 2231.2292}  # ssh133_82, seed 06
say("CHECK seed 06 0.1 m on 133: measured loops %.0f s, model %.0f s, ratio %.2f" % (sum(real.values()), sum(S[g]["sec"] for g in HIGH), sum(real.values()) / sum(S[g]["sec"] for g in HIGH)))
own = {"139": [(s, a, g) for s, a in OWN for g in LOW], "133": [(s, a, g) for s, a in OWN[1:] for g in HIGH]}
for h in own: say("OWN_HOURS %s %.2f in %d segments" % (h, sum(sec(h, a, g) for _, a, g in own[h]) / 3600, len(own[h])))
def run(s139, s133, both):
    t = {"139": s139, "133": s133}; o = {}; z = {}; n2 = 0; cnt = {"139": 0, "133": 0}
    for h in own:
        for s, a, g in own[h]: t[h] += sec(h, a, g); o[h, s, a] = t[h]
    o139, o133 = t["139"], t["133"]
    for s, a, g in TABLE:
        h = min(t, key=t.get) if both else "139"; t[h] += sec(h, a, g); cnt[h] += 1
        if a == "reg_n2_0p01m": n2 = max(n2, t[h])
        z[a] = max(z.get(a, 0), t[h])
    used = [t[h] for h in t if cnt[h] or h == "139"]
    return o, o139, o133, max(n2, o139, o133), max(used + [o133]), cnt
EARLY, LATE = [("12-14 02:08", "12-13 12:00"), ("12-14 03:27", "12-13 12:00")], [(c, d) for c in ("12-14 02:08", "12-14 03:27") for d in ("12-13 22:06", "12-14 06:22")]
for both, tag, cs in ((True, "late", LATE), (True, "early", EARLY), (False, "late", LATE), (False, "early", EARLY)):
    lo = []
    for c, d in cs:
        o, o139, o133, noise, end, cnt = run(at(c), at(d), both); lo.append((noise, end))
        say("CASE %s cert_A_end %s dense_end %s: own done 139 %s, 133 %s; noise 0.1 m and 0.01 m of all seeds %s; everything %s; shared rows 139 %d, 133 %d" %
            ("both" if both else "139only", c, d, hm(o139), hm(o133), hm(noise), hm(end), cnt["139"], cnt["133"]))
    say("RANGE %s dense_%s registered noise %s to %s; everything %s to %s" % ("both" if both else "139only", tag, hm(min(x[0] for x in lo)), hm(max(x[0] for x in lo)), hm(min(x[1] for x in lo)), hm(max(x[1] for x in lo))))
o, *_ = run(at("12-14 02:08"), at("12-13 22:06"), True)
for (h, s, a), t in o.items(): say("ITEM earliest %s seed %s %s done %s" % (h, s, a, hm(t)))
say("ASSUMED certificate part A ends 12-14 02:08 to 03:27 (CERT_END_A_02); DenseTNT ledger started on 133 between 12-13 01:42 and 01:58 and takes 20.4 to 28.4 h; speeds as the seed-07 segments; the first curve of 139 does not wait for the certificate read-back")
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
