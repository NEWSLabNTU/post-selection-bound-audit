# how often does S5 itself wait for the disk, and what does it wait for: 45 s, twice a second, only /proc and /sys are looked at
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uname -r
for d in sda sdb nvme0n1 nvme1n1; do echo "$d $(cat /sys/block/$d/queue/scheduler) rotational $(cat /sys/block/$d/queue/rotational) readahead KB $(cat /sys/block/$d/queue/read_ahead_kb)"; done
/usr/bin/python3 -I -B - <<'END' 2>/dev/null || echo "no sampler"
import time, collections
S = ('2099191', '2099192', '2099193')
def disk():
    r = {}
    for x in open('/proc/diskstats'):
        x = x.split()
        if x[2] in ('sda', 'sdb', 'nvme0n1', 'nvme1n1'):
            r[x[2]] = (int(x[5]) * 512 / 1e6, int(x[9]) * 512 / 1e6)
    return r
def s5():
    r = []
    for p in S:
        t = open('/proc/%s/stat' % p).read().rsplit(')', 1)[1].split()
        ran, ready = map(int, open('/proc/%s/schedstat' % p).read().split()[:2])
        r.append((t[0], (ran + ready) / 1e9, int(t[39]) / 100))       # t[39]: time it stood waiting for block input, in ticks
    return r
a, d, t0 = s5(), disk(), time.time()
first, states, rows = (a, d, t0), collections.Counter(), []
while time.time() - t0 < 45:
    time.sleep(.5); b, e = s5(), disk()
    for x in b: states[x[0]] += 1
    share = [(y[1] - x[1]) / .5 for x, y in zip(a, b)]
    rows.append((min(share), e['sdb'][0] - d['sdb'][0], e['sda'][0] - d['sda'][0]))
    a, d = b, e
dt = time.time() - t0
print('states', dict(states), '| ran or ready %', ['%.0f' % (100 * (y[1] - x[1]) / dt) for x, y in zip(first[0], a)], '| waited for the disk %', ['%.0f' % (100 * (y[2] - x[2]) / dt) for x, y in zip(first[0], a)])
print('read MB/s', {k: round((d[k][0] - first[1][k][0]) / dt, 1) for k in d}, 'written', {k: round((d[k][1] - first[1][k][1]) / dt, 1) for k in d})
low = [r for r in rows if r[0] < .7]
print('half seconds in which one of S5 was below 70 %%: %d of %d; sdb read in them MB/s %.0f, in the others %.0f' % (len(low), len(rows), 2 * sum(r[1] for r in low) / max(1, len(low)), 2 * sum(r[1] for r in rows if r[0] >= .7) / max(1, len(rows) - len(low))))
END
date '+%F %T'
