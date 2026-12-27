"""Rates of the seed-08 certificate parts between reads, and the end if the last rate holds (extrapolation). usage: TAG A1 B1 A2 B2 [A3 B3 ...] (record files)"""
import datetime, json, sys
TZ = datetime.timezone(datetime.timedelta(hours=8)); hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
def last(p):
    x = [json.loads(l[l.index('{"cum_actions"'):]) for l in open(p, encoding="utf-8") if '{"cum_actions"' in l][-1]; return x["cum_actions"], x["t_end"]
f = sys.argv[2:]; A, B = [last(p) for p in f[0::2]], [last(p) for p in f[1::2]]; TOTAL = 3150786
for i in range(len(A) - 1):
    for j in ([i + 1] if i + 1 == len(A) - 1 else [i + 1, len(A) - 1]):
        ra, rb = ((x[j][0] - x[i][0]) / (x[j][1] - x[i][1]) for x in (A, B)); a, b2 = A[-1], B[-1]
        t = a[1] + 210; left = TOTAL - a[0] - b2[0] - rb * (t - b2[1]); s = left / (ra + rb)   # 139's clock is about 3.5 min behind
        print("%s %s to %s: A(139) %.1f B(133) %.1f actions/s; done %d of %d = %.1f %%; if this rate holds %.1f h left, cards free about %s" % (sys.argv[1], hm(A[i][1] + 210), hm(A[j][1] + 210), ra, rb, a[0] + b2[0], TOTAL, 100 * (a[0] + b2[0]) / TOTAL, s / 3600, hm(t + s)))
