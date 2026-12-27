"""End of the seed-08 certificate parts if a rate holds: rates of three stretches of PART_PROGRESS. Extrapolation only.
usage: python cert_end_range_r1.py A1 B1 A2 B2 (records read at about 16:27/16:30 and 17:01/16:49, server clocks)"""
import datetime, json, sys
TZ = datetime.timezone(datetime.timedelta(hours=8)); hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
def last(p): return json.loads([l[l.index('{"cum_actions"'):] for l in open(p, encoding="utf-8") if '{"cum_actions"' in l][-1])
a1, b1, a2, b2 = map(last, sys.argv[1:5])
a0, b0 = (67567, 1797062164.8607588), (176306, 1797062435.1)  # ssh139_48, ssh133_48
r = lambda n1, t1, n0, t0: (n1 - n0) / (t1 - t0)
P = lambda x: (x["cum_actions"], x["t_end"])
for name, ra, rb in (("16:00 to 16:30", r(*P(a1), *a0), r(*P(b1), *b0)), ("16:30 to the last read", r(*P(a2), *P(a1)), r(*P(b2), *P(b1))), ("16:00 to the last read", r(*P(a2), *a0), r(*P(b2), *b0))):
    t = a2["t_end"] + 210; left = 3150786 - a2["cum_actions"] - b2["cum_actions"] - rb * (t - b2["t_end"])   # 139's clock is about 3.5 min behind
    s = left / (ra + rb); print("CERT_END rates of %s: A %.1f B %.1f actions/s, %.1f h left, card free about %s, shift against 05:11 %+.1f h" % (name, ra, rb, s / 3600, hm(t + s), (t + s - 1797109860) / 3600))
