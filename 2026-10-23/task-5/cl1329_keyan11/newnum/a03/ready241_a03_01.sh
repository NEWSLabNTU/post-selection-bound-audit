set -u
# Read-only precheck of 241 right before the K6 number a03 is issued. Writes nothing, starts nothing.
/usr/bin/python3 -I -B - <<'PY'
import os, time, stat, pwd, subprocess
from pathlib import Path
GB = 1 << 30
bad = []
def row(ok, what, detail=''):
    print(('ok   | ' if ok else 'HOLD | ') + what + ' | ' + str(detail), flush=True)
    if not ok:
        bad.append(what)
print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), os.uname().nodename, 'load', Path('/proc/loadavg').read_text().strip())
h = Path('/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05')
ex = h / 'HP07-a05.exit'
row(ex.exists(), 'HP07-a05 exit record exists', time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(ex.stat().st_mtime)) if ex.exists() else '')
own = []
for p in Path('/proc').iterdir():
    if not p.name.isdigit():
        continue
    try:
        if p.stat().st_uid != os.getuid():
            continue
        cmd = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace').strip()
        exe = os.readlink(p / 'exe')
    except OSError:
        continue
    if 'python' in os.path.basename(exe) or 'bwrap' in exe or 'unshare' in exe:
        own.append((int(p.name), os.path.basename(exe), cmd[:110]))
rest = [x for x in own if x[0] not in (os.getpid(), 503573, 503574)]
for x in rest:
    print('     | own process', x)
row(not [x for x in rest if x[0] in (967979, 967988, 971793, 3107205, 4037104, 60209) or 'HP07' in x[2] or 'bwrap' in x[1] or 'KEYAN11_HP07' in x[2]],
    'no HP07-a05 process is left', '%d other own python processes' % len(rest))
def mem():
    return {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
low = None
for i in range(6):
    m = mem()
    low = m['MemAvailable'] if low is None else min(low, m['MemAvailable'])
    if i < 5:
        time.sleep(4)
row(low >= 96 * GB, 'MemAvailable, lowest of six readings over 20 s (entry needs 94 GiB; I hold below 96)', '%.2f GiB' % (low / GB))
row(m['SwapTotal'] == 0 and Path('/proc/sys/vm/overcommit_memory').read_text().strip() == '0', 'no swap, overcommit 0')
w = Path('/home/thsxw/womd_recv_v1')
root, ab = w / 'DenseTNT_CL1329_E9_a03', w / 'DenseTNT_CL1312_AB'
row(not os.path.lexists(root), 'the a03 folder does not exist yet', root)
s = ab.stat()
row(ab.resolve() == ab and s.st_uid == os.getuid() and stat.S_IMODE(s.st_mode) == 0o700
    and not any(n.startswith(('DenseTNT-CL1324-E9', 'DenseTNT-CL1329-E9')) for n in os.listdir(ab)), 'closed AB folder accepts the stage script')
row(not any(n.startswith('DenseTNT_E9') for n in subprocess.run(['/usr/bin/tmux', 'ls', '-F', '#S'], capture_output=True, text=True).stdout.split()), 'no K6 tmux session on the default socket')
v = os.statvfs(w)
row(v.f_bavail * v.f_frsize >= 20 * GB and v.f_favail > 100000, 'disk and inodes', '%.0f GiB free' % (v.f_bavail * v.f_frsize / GB))
row(len(os.sched_getaffinity(0)) == 24, '24 processors available', len(os.sched_getaffinity(0)))
by = {}
for p in Path('/proc').iterdir():
    if p.name.isdigit():
        try:
            t = (p / 'status').read_text()
            u = int([l for l in t.splitlines() if l.startswith('Uid:')][0].split()[1])
            r = [l for l in t.splitlines() if l.startswith('RssAnon:')]
            by[u] = by.get(u, 0) + (int(r[0].split()[1]) * 1024 if r else 0)
        except (OSError, IndexError):
            pass
def name(u):
    try:
        return pwd.getpwuid(u).pw_name
    except KeyError:
        return str(u)
print('     | anonymous memory by account, GiB:', ', '.join('%s %.1f' % (name(u), b / GB) for u, b in sorted(by.items(), key=lambda x: -x[1])[:5]))
print(subprocess.run(['nvidia-smi', '--query-gpu=index,memory.used,memory.free,utilization.gpu', '--format=csv,noheader'], capture_output=True, text=True).stdout.strip())
print('RESULT |', 'READY' if not bad else 'HOLD', '|', bad)
PY
