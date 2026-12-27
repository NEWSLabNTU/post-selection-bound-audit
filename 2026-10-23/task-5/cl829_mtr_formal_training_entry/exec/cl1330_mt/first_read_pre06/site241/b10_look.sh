nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01; cat follow.txt | tail -n 4 | cut -c1-420; cat pace; ls run/*/root/admin/ | grep 'HOLD\|PRELABEL\|EXIT\|HANDED'; for p in 601878 601887 601890; do ls -l /proc/$p/fd 2>/dev/null | grep -o '/home/.*' | cut -c1-160; done
date "+%F %T"; cat /mnt/evo/thsxw/cl1346_pre06_b01/warm.txt; cat /sys/block/sdb/queue/{scheduler,read_ahead_kb,nr_requests} | paste -s
/usr/bin/python3 - <<'PY'
import os, time, collections
def procs():
    out = {}
    for p in filter(str.isdigit, os.listdir('/proc')):
        try:
            io = dict(l.split(': ') for l in open('/proc/%s/io' % p))
            out[p] = int(io['read_bytes']), int(io['rchar'])
        except (OSError, ValueError):
            pass
    return out
def disk():
    for l in open('/proc/diskstats'):
        x = l.split()
        if x[2] == 'sdb':
            return [int(v) for v in x[3:14]]
a, b, t = disk(), procs(), time.time()
time.sleep(25)
c, d, dt = disk(), procs(), time.time() - t
n = c[0] - a[0]
print('sdb %.0f MB/s, %.0f reads/s of %.0f KB, wait %.0f ms each, in queue %.1f, busy %.0f %%' % ((c[2] - a[2]) * 512 / dt / 1e6, n / dt, (c[2] - a[2]) / 2 / max(n, 1), (c[3] - a[3]) / max(n, 1), (c[10] - a[10]) / dt / 1000, (c[9] - a[9]) / dt / 10))
g = collections.defaultdict(lambda: [0, 0., 0.])
for p in d:
    v, w = ((d[p][k] - b.get(p, d[p])[k]) / dt / 1e6 for k in (0, 1))
    try:
        cmd = open('/proc/%s/cmdline' % p).read().replace('\0', ' ')
        cwd = os.readlink('/proc/%s/cwd' % p)
    except OSError:
        continue
    if v > .05:
        key = 'MINE' if 'cl1346_pre06' in cmd + cwd else ' '.join(x for x in cmd.split() if '/' in x or x.endswith('.py'))[-150:]
        g[key][0] += 1; g[key][1] += v; g[key][2] += w
for k, v in sorted(g.items(), key=lambda x: -x[1][1])[:8]:
    print('%d processes, %.1f MB/s from disk, %.1f read' % tuple(v), '|', k)
PY
for p in 601878 601880 601887 601888 601890 601891; do awk -v p=$p '/^rchar/{printf "%s %.2f GB\n",p,$2/1e9}' /proc/$p/io; done
