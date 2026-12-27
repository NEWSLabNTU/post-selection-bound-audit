"""project_share_r6.py from r5: the speed of 139 while the other user's programs are on its card comes from the windows written from 02:30 to 03:10 (ssh139_97_rate.txt), rows by the bytes of the
first segment; r5 took the mean of the first segment, of which the first half was computed before those programs started."""
from pathlib import Path
D = Path(__file__).resolve().parent; t = (D / "project_share_r5.py").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
sub("usage: project_share_r5.py REC133 REC139 OUT", "usage: project_share_r6.py REC133 REC139 OUT RATE139")
sub("OVER = 60\n", '''OVER = 60
rate = {}
for l in open(sys.argv[4], encoding="utf-8"):
    w = l.split()
    if w[:1] == ["SEG"]: seg = w[1]
    if w[:1] == ["RATE"]: rate.setdefault(seg, {})[w[1]] = int(w[3])
per_byte = R["seg_0000_0750"]["reg_0p1m"] / sum(rate["seg_0000_0750"].values())
part = lambda seg, ks: sum(rate[seg][k] for k in ks) * per_byte / (600 * len(ks))
v139 = part("seg_0750_1500", ["02:30", "02:40", "02:50", "03:00"])
say("SPEED 139 from written bytes: 01:30 to 02:00 %.0f rows/s, 02:30 to 03:10 %.0f rows/s (the second is used for the cases with the other programs)" % (part("seg_0000_0750", ["01:30", "01:40", "01:50"]), v139))
''')
(D / "project_share_r6.py").open("x", encoding="utf-8", newline="\n").write(t)
