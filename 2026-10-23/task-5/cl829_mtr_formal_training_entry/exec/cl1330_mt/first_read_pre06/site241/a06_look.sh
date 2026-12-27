nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date "+%F %T"; tail -n 6 /mnt/evo/thsxw/cl1346_pre06_a01/console.txt | cut -c1-240
/usr/bin/python3 - <<'PY'
import os, time
def disk():
    for l in open('/proc/diskstats'):
        x = l.split()
        if x[2] == 'sdb':
            return int(x[5]) * 512, int(x[3]), int(x[12]), int(x[9]) * 512
def procs():
    out = {}
    for p in filter(str.isdigit, os.listdir('/proc')):
        try:
            io = dict(l.split(': ') for l in open('/proc/%s/io' % p))
            out[p] = int(io['read_bytes'])
        except (OSError, ValueError):
            pass
    return out
a, b, t = disk(), procs(), time.time()
time.sleep(15)
c, d, dt = disk(), procs(), time.time() - t
print('sdb read %.0f MB/s, %.0f reads/s, busy %.0f %%, write %.0f MB/s' % ((c[0] - a[0]) / dt / 1e6, (c[1] - a[1]) / dt, (c[2] - a[2]) / dt / 10, (c[3] - a[3]) / dt / 1e6))
for p in sorted(d, key=lambda p: b.get(p, d[p]) - d[p])[:8]:
    v = (d[p] - b.get(p, d[p])) / dt / 1e6
    if v > .5:
        try:
            print(p, '%.0f MB/s, %.1f GB so far' % (v, d[p] / 1e9), open('/proc/%s/cmdline' % p).read().replace('\0', ' ')[:150])
        except OSError:
            pass
PY
