set -u
# Read-only look at the pace of the K6 number a03 on 241 (research 11). Counts and file times of the group markers only; no file content, no names.
/usr/bin/python3 -I -B - <<'PY'
import os, time
from pathlib import Path
R = Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03')
now = time.time()
c = (R / 'cache-time').stat().st_mtime
t = sorted(e.stat().st_mtime for e in os.scandir(R / 'restricted') if e.name.startswith('group-'))
f = lambda x: time.strftime('%m-%d %H:%M:%S', time.localtime(x))
print('NOW', f(now), 'CACHE', f(c), 'GROUPS', len(t))
for i, x in enumerate(t): print('GROUP', i + 1, f(x), 'seconds %.1f' % (x - (t[i - 1] if i else c)))
print('SINCE_LAST %.0f' % (now - t[-1]))
for n in ('fault', 'leg-fault', 'terminal-fault-a03', 'outer', 'returned'): print('MARK', n, (R / n).exists())
print('LOAD', Path('/proc/loadavg').read_text().split()[:3])
PY
