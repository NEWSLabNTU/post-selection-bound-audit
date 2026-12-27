set -u
# Read-only look at the K6 number a03 on 241 (research 11). Administrative marks and file names only; no result content.
/usr/bin/python3 -I -B - <<'PY'
import json, os, time
from pathlib import Path
R = Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03')
W = Path('/home/thsxw/k11_k6_a03/watch_01')
GB = 1 << 30
print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'load', Path('/proc/loadavg').read_text().split()[:3])
def mark(n):
    p = R / n
    if not (R / (n + '.done')).exists():
        return None
    return json.loads(p.read_bytes())
pid = None
for n in ('spawn', 'issued', 'handoff', 'relay-accepted', 'cpu-independent', 'cache-time', 'decision-time', 'budget-close', 'returned', 'outer', 'fault', 'leg-fault', 'terminal-fault-a03'):
    p = R / n
    if not p.exists():
        print('MARK', n, '-')
        continue
    when = time.strftime('%m-%d %H:%M:%S', time.localtime(p.stat().st_mtime))
    v = mark(n)
    if n == 'spawn' and v:
        pid = v['pid']
    show = v if n in ('cache-time', 'decision-time', 'budget-close', 'outer', 'fault', 'leg-fault', 'terminal-fault-a03') else ''
    print('MARK', n, when, json.dumps(show)[:900] if show else '')
try:
    print('GROUP_MARKERS', sum(1 for f in os.listdir(R / 'restricted') if f.startswith('group-')))
except OSError as e:
    print('GROUP_MARKERS ?', type(e).__name__)
if pid:
    try:
        s = {k: v.strip() for k, v in (l.split(':', 1) for l in Path('/proc/%d/status' % pid).read_text().splitlines()) if k in ('State', 'VmRSS', 'VmHWM', 'Threads')}
        t = Path('/proc/%d/stat' % pid).read_text().rsplit(')', 1)[1].split()
        hz = os.sysconf('SC_CLK_TCK')
        up = float(Path('/proc/uptime').read_text().split()[0])
        print('PROCESS', pid, s, 'elapsed_s %.0f cpu_s %.0f' % (up - int(t[19]) / hz, (int(t[11]) + int(t[12])) / hz))
    except OSError:
        print('PROCESS', pid, 'is gone')
m = {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
print('MEM_AVAILABLE_GIB %.2f' % (m['MemAvailable'] / GB))
p = W / 'peak.json'
if p.exists():
    q = json.loads(p.read_text())
    print('WATCH', {k: (round(v / GB, 2) if isinstance(v, int) and k != 'samples' else v) for k, v in q.items()})
state = ('FAULT' if any((R / n).exists() for n in ('fault', 'leg-fault', 'terminal-fault-a03.done')) else
         'ENDED' if (R / 'outer.done').exists() else 'DECIDED' if (R / 'decision-time.done').exists() else
         'CACHED' if (R / 'cache-time.done').exists() else 'RUNNING')
print('A03_STATE', state)
PY
