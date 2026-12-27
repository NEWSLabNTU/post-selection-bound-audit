nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01
date "+%F %T"; tail -n 4 console.txt | cut -c1-200; ls; cat pace
grep -ho '"at":"[^"]*","attempt":1,"pid":[0-9]*\|"step":"[^"]*"' run/*/root/admin/START_*.json 2>/dev/null | paste - - ; ls run/*/root/admin/ | grep 'HOLD\|PRELABEL\|EXIT\|HANDED'
/usr/bin/python3 - <<'PY'
import os, time
ME = 'cl1346_pre06_b01'
def disk():
    for l in open('/proc/diskstats'):
        x = l.split()
        if x[2] == 'sdb':
            return int(x[5]) * 512, int(x[12])
def procs():
    out = {}
    for p in filter(str.isdigit, os.listdir('/proc')):
        try:
            io = dict(l.split(': ') for l in open('/proc/%s/io' % p))
            out[p] = int(io['read_bytes']), int(io['rchar'])
        except (OSError, ValueError):
            pass
    return out
a, b, t = disk(), procs(), time.time()
time.sleep(20)
c, d, dt = disk(), procs(), time.time() - t
print('sdb read %.0f MB/s, busy %.0f %%' % ((c[0] - a[0]) / dt / 1e6, (c[1] - a[1]) / dt / 10))
others = 0.
for p in d:
    v, w = ((d[p][k] - b.get(p, d[p])[k]) / dt / 1e6 for k in (0, 1))
    try:
        cmd = open('/proc/%s/cmdline' % p).read().replace('\0', ' ')
        env_cwd = os.readlink('/proc/%s/cwd' % p)
    except OSError:
        continue
    if ME in cmd or ME in env_cwd:
        if 'python' in cmd and ('41.py' in cmd or '54.py' in cmd):
            seen = [os.readlink('/proc/%s/fd/%s' % (p, f)) for f in os.listdir('/proc/%s/fd' % p) if os.path.lexists('/proc/%s/fd/%s' % (p, f))]
            start = open('/proc/%s/stat' % p).read().rsplit(') ', 1)[1][0] + ' ' + (open('/proc/%s/wchan' % p).read() or '-') + ' ' + ' '.join(x[-60:] for x in seen if x.startswith('/home'))
            print(p, start, 'reads %.1f MB/s (%.1f from disk), %.1f GB so far' % (w, v, d[p][1] / 1e9), cmd[90:].replace('/mnt/evo/thsxw/cl1346_pre06_b01/', '')[:130])
    else:
        others += v
print('others of this account from disk %.0f MB/s' % others)
PY
uptime
