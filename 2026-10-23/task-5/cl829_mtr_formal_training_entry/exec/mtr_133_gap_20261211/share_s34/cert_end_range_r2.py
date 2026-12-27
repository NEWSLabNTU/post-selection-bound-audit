"""End of the seed-08 certificate parts if a rate holds; r2 of cert_end_range_r1.py with the reads of about 18:15. Extrapolation only.
usage: python cert_end_range_r2.py A_EARLIER B_EARLIER A_NOW B_NOW (records of read_jobs_r1.sh at about 17:00 and of read_cert_r1.sh)"""
import datetime, json, sys
TZ = datetime.timezone(datetime.timedelta(hours=8)); hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
def last(p): x = json.loads([l[l.index('{"cum_actions"'):] for l in open(p, encoding="utf-8") if '{"cum_actions"' in l][-1]); return x["cum_actions"], x["t_end"]
a1, b1, a2, b2 = map(last, sys.argv[1:5]); a0, b0 = (67567, 1797062164.8607588), (176306, 1797062435.1)  # ssh139_48, ssh133_48
r = lambda x, y: (x[0] - y[0]) / (x[1] - y[1])
for name, ra, rb in (("16:00 to 18:15", r(a2, a0), r(b2, b0)), ("17:00 to 18:15", r(a2, a1), r(b2, b1))):
    t = a2[1] + 210; left = 3150786 - a2[0] - b2[0] - rb * (t - b2[1]); s = left / (ra + rb)    # 139's clock is about 3.5 min behind
    print("CERT_END rates of %s: A %.1f B %.1f actions/s, done %d of 3150786, %.1f h left, card free about %s" % (name, ra, rb, a2[0] + b2[0], s / 3600, hm(t + s)))
