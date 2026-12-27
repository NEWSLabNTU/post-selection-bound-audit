"""End of the 80 shared rows after 139 measured its first own segment (science coordinator's request of 12-13 18:26). Same model as project_share_r4.py: time = rows / rows per second + gap
between two segments. New: 139 starts from its own log (first own segment computed, second running), its speed is the measured one; cases: the other user's programs stay on the card of 139
for all its rows; they leave now and 139 goes back to the speed of its seed-07 segments of 12-12 (the four of ssh139_21_idle_stdout.txt, alone on the card); they leave at 08:00.
Both hosts claim one row at a time from the table. Also the end per seed (own rows of 139 and shared rows). An extrapolation, not a measurement.
usage: project_share_r6.py REC133 REC139 OUT RATE139"""
import datetime, json, re, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
TZ = datetime.timezone(datetime.timedelta(hours=8))
hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
ts = lambda s: datetime.datetime.fromisoformat(s).timestamp()
key = lambda a: "amp" if a.startswith("amp") else a
out = []
def say(*s): out.append(" ".join(map(str, s))); print(out[-1])
R, base139 = {}, []
for h, p in (("139", "ssh139_21_idle_stdout.txt"), ("133", "ssh133_26_idle_stdout.txt")):
    for l in (G / "records" / p).read_text(encoding="utf-8").splitlines():
        if l.startswith("NOISE_END "):
            j = json.loads(l[10:]); n = j["rows"]
            R["seg_%04d_%04d" % tuple(j["range"])] = {"reg_0p1m": sum(n.values()), "reg_n2_0p01m": n["n2"], "amp": n["n1"] + n["n1b"]}
            if h == "139": base139.append((sum(n.values()), j["loop_seconds"]))
assert len(R) == 8 and len(base139) == 4
def events(p):
    done, start, claim = {}, {}, []
    for l in open(p, encoding="utf-8"):
        m = re.match(r"Q (2026-\S+\+08:00) (SQ_\S+) ?(.*)", l)
        if not m: continue
        t, k, w = ts(m.group(1)), m.group(2), m.group(3).split()
        if k == "SQ_SEGMENT_START": start[tuple(w[1:4])] = t
        if k == "SQ_CLAIMED": claim.append(tuple(w[1:4]))
        if k == "SQ_COMPUTED": done[tuple(w[1:4])] = (t, float(w[5]), w[0])
    return done, start, claim
d3, s3, c3 = events(sys.argv[1]); d9, s9, _ = events(sys.argv[2])
TABLE = [tuple(l.split()) for l in (G / "share_s34/SHARE_TABLE.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
LOW = ["seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000"]
OWN = [(s, a, g) for s, a in (("06", "reg_0p1m"), ("08", "reg_0p1m"), ("07", "reg_0p1m"), ("07", "reg_n2_0p01m"), ("06", "reg_n2_0p01m")) for g in LOW]
assert set(d9) <= set(OWN) and set(s9) <= set(OWN)
last = int(re.search(r"CLAIM_TABLE (\d+) of 80, by 139 0,", open(sys.argv[2], encoding="utf-8").read()).group(1)); assert c3[-1] == TABLE[last - 1]
amp = [(R[g]["amp"], v[1]) for (s, a, g), v in d3.items() if a.startswith("amp")]
v133 = sum(a for a, _ in amp) / sum(b for _, b in amp)
say("SPEED 133 curves %.1f rows/s from %d segments" % (v133, len(amp)))
own_done = [(R[g][key(a)], v[1]) for (s, a, g), v in d9.items()]
v139, alone = sum(a for a, _ in own_done) / sum(b for _, b in own_done), sum(a for a, _ in base139) / sum(b for _, b in base139)
say("SPEED 139 0.1 m measured now %.1f rows/s from %d segment(s); alone on 12-12 %.1f rows/s from 4 segments" % (v139, len(own_done), alone))
OVER = 60
rate = {}
for l in open(sys.argv[4], encoding="utf-8"):
    w = l.split()
    if w[:1] == ["SEG"]: seg = w[1]
    if w[:1] == ["RATE"]: rate.setdefault(seg, {})[w[1]] = int(w[3])
per_byte = R["seg_0000_0750"]["reg_0p1m"] / sum(rate["seg_0000_0750"].values())
part = lambda seg, ks: sum(rate[seg][k] for k in ks) * per_byte / (600 * len(ks))
v139 = part("seg_0750_1500", ["02:30", "02:40", "02:50", "03:00"])
say("SPEED 139 from written bytes: 01:30 to 02:00 %.0f rows/s, 02:30 to 03:10 %.0f rows/s (the second is used for the cases with the other programs)" % (part("seg_0000_0750", ["01:30", "01:40", "01:50"]), v139))
t139 = max(v[0] for v in d9.values()); left139 = [x for x in OWN if x not in d9]
say("OWN ROWS OF 139 not computed: %d of 20, %.2f million forward passes" % (len(left139), sum(R[g][key(a)] for s, a, g in left139) / 1e6))
now = max(t139, max(v[0] for v in d3.values()), max(s3.values())); at8 = ts("2026-12-14T08:00:00+08:00")
def run(t, rows, v_now, switch):      # seconds change at the moment the other programs leave
    if t >= switch: return t + rows / alone
    full = t + rows / v_now
    return full if full <= switch else switch + (rows - (switch - t) * v_now) / alone
for name, switch in (("the other programs stay", 9e18), ("they leave at 08:00", at8), ("they leave now", now)):
    end = {"06": 0, "07": 0, "08": 0}; t9 = t139
    for x in left139: t9 = run(t9, R[x[2]][key(x[1])], v139, switch) + OVER; end[x[0]] = max(end[x[0]], t9)
    own_end = t9; run133 = [x for x in c3 if x not in d3]; assert len(run133) <= 1
    t3 = now
    for x in run133: t3 = max(now, s3.get(x, now) + R[x[2]][key(x[1])] / v133 + OVER); end[x[0]] = max(end[x[0]], t3)
    n9 = 0
    for x in TABLE[last:]:
        r = R[x[2]][key(x[1])]
        if t3 <= t9: t3 += r / v133 + OVER; e = t3
        else: t9 = run(t9, r, v139, switch) + OVER; e = t9; n9 += 1
        end[x[0]] = max(end[x[0]], e)
    say("CASE %s: own rows of 139 end %s; shared rows taken by 139 from now on %d of %d; 80 rows end %s; noise complete 06 %s, 07 %s, 08 %s" % (name, hm(own_end), n9, 80 - last, hm(max(t3, t9)), hm(end["06"]), hm(end["07"]), hm(end["08"])))
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
