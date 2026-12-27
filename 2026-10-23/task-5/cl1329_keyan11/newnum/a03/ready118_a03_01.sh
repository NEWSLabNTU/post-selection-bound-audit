set -u
# Read-only precheck of 118, the sending end of the K6 number a03. Writes nothing, starts nothing.
/usr/bin/python3 -I -B - <<'PY'
import os, time, stat
from pathlib import Path
bad = []
def row(ok, what, detail=''):
    print(('ok   | ' if ok else 'HOLD | ') + what + ' | ' + str(detail), flush=True)
    if not ok:
        bad.append(what)
print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), os.uname().nodename, 'load', Path('/proc/loadavg').read_text().strip())
w = Path('/mnt/renegade/thsxw')
root, ab = w / 'DenseTNT_CL1329_E9_a03', w / 'DenseTNT_CL1312_AB'
row(w.resolve() == w and w.stat().st_uid == os.getuid(), 'parent folder')
row(not os.path.lexists(root), 'the a03 folder does not exist yet', root)
s = ab.stat()
row(ab.resolve() == ab and s.st_uid == os.getuid() and stat.S_IMODE(s.st_mode) == 0o700
    and not any(n.startswith(('DenseTNT-CL1324-E9', 'DenseTNT-CL1329-E9')) for n in os.listdir(ab)), 'closed AB folder accepts the stage script')
v = os.statvfs(w)
row(v.f_bavail * v.f_frsize >= 2 << 30 and v.f_favail > 10000, 'disk and inodes', '%.0f GiB free' % (v.f_bavail * v.f_frsize / (1 << 30)))
m = {k: int(x.split()[0]) * 1024 for k, x in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
row(m['MemAvailable'] >= 8 << 30, 'memory', '%.1f GiB' % (m['MemAvailable'] / (1 << 30)))
print('RESULT |', 'READY' if not bad else 'HOLD', '|', bad)
PY
