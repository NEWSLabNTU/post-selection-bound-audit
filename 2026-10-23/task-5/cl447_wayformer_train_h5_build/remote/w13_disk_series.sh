# CL447: who reads 243's HDD while CL471 relays; read-only, 24 samples of 10 s (device totals and our own processes)
nvidia-smi -L
cat > /dev/stdout <<'HDR'
t sda_r/s sda_rMBs util relay_dd cl447_xcheck cl447_expect cl447_verify cl447_write ours_other
HDR
python3 -B - <<'PY'
import glob, os, time
uid = os.getuid()
def snap():
    d = {}
    for p in glob.glob('/proc/[0-9]*'):
        try:
            if os.stat(p).st_uid != uid:
                continue
            c = open(p + '/cmdline', 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace')
            r = [int(l.split()[1]) for l in open(p + '/io') if l.startswith('read_bytes')][0]
            d[p] = (c, r)
        except (OSError, IndexError):
            pass
    s = [l.split() for l in open('/proc/diskstats') if l.split()[2] == 'sda'][0]
    return time.time(), int(s[3]), int(s[5]) * 512, int(s[12]), d
def kind(c):
    for key, name in (('wf_xcheck', 'x'), ('expected_set.py', 'e'), ('verify_full_h5_wf', 'v'), ('run_full_wayformer', 'w')):
        if key in c:
            return name
    return 'dd' if c.startswith('dd ') and 'wayformer' in c else 'o'
a = snap()
for i in range(24):
    time.sleep(10)
    b = snap()
    dt = b[0] - a[0]
    n = dict.fromkeys(('dd', 'x', 'e', 'v', 'w', 'o'), 0)
    for p, (c, r) in b[4].items():
        prev = a[4].get(p)
        if prev and prev[0] == c:
            base = prev[1]
        elif c.startswith('dd '):
            base = 0
        else:
            continue
        n[kind(c)] += max(0, r - base)
    print(time.strftime('%H:%M:%S'), '%.0f %.1f %.0f' % ((b[1] - a[1]) / dt, (b[2] - a[2]) / dt / 1e6, (b[3] - a[3]) / dt / 10),
          ' '.join('%.1f' % (n[k] / dt / 1e6) for k in ('dd', 'x', 'e', 'v', 'w', 'o')), flush=True)
    a = b
PY
