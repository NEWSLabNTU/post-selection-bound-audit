"""CL536, note 02 B: the stand-in world's self-check v2.  The same 9 items and expectations as s11_world_smoke_v1.py; each prints what it saw.
No package script is run; this judges the harness only.  Reason: checks/s13_world_smoke_v2.reason.txt."""
import os
import subprocess

import s13_world_lib_v2 as w

w.fresh()
v = os.statvfs('/tmp3')
user = subprocess.run(['stat', '-c', '%U', w.T], stdout=subprocess.PIPE).stdout.strip()
count = subprocess.run(['pgrep', '-u', 'thsxw', '-fc', '[f]ormal_daemon[^ ]*[.]py'], stdout=subprocess.PIPE).stdout.strip()
state = w.digest(open(w.W + '/daemon_state.json', 'rb').read())
errors = [x for x in w.read(w.OLDLOG).splitlines() if 'loop error OSError(28' in x]
items = [
    ('one v3.1 stand-in daemon', len(w.daemons(1)) == 1, w.daemons(1)),
    ('one repack stand-in daemon', len(w.repackers()) == 1, w.repackers()),
    ('/home is full', os.statvfs('/home').f_bavail == 0, os.statvfs('/home').f_bavail),
    ('/tmp3 is large', v.f_bavail * v.f_frsize > 3e12, v.f_bavail * v.f_frsize),
    ('v3.1 sees ENOSPC as on 142', "loop error OSError(28" in w.read(w.OLDLOG), errors[-1:]),
    ('state bytes as on 142', state.startswith('d1e5a613'), state),
    ('user name resolves', user == b'thsxw', user),
    ('pgrep sees the daemon', count == b'1', count),
    ('task directory is read-only', bool(os.statvfs('/pkg').f_flag & os.ST_RDONLY), os.statvfs('/pkg').f_flag),
]
for name, ok, seen in items:
    print('%s %s | observed %r' % ('OK  ' if ok else 'DIFF', name, seen), flush=True)
w.end_all()
bad = sum(not ok for _, ok, _ in items)
print('WORLD_SMOKE_V2 items=%d differences=%d' % (len(items), bad))
raise SystemExit(1 if bad else 0)
