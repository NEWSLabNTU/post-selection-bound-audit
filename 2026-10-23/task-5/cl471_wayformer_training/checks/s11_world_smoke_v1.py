"""CL528 rehearsals: does the stand-in world come up as intended?  No package script is run; this judges the harness only."""
import os
import subprocess

import s11_world_lib_v1 as w

w.fresh()
v = os.statvfs('/tmp3')
pkg_ro = bool(os.statvfs('/pkg').f_flag & os.ST_RDONLY)
items = [
    ('one v3.1 stand-in daemon', len(w.daemons(1)) == 1),
    ('one repack stand-in daemon', len(w.repackers()) == 1),
    ('/home is full', os.statvfs('/home').f_bavail == 0),
    ('/tmp3 is large', v.f_bavail * v.f_frsize > 3e12),
    ('v3.1 sees ENOSPC as on 142', "loop error OSError(28" in w.read(w.OLDLOG)),
    ('state bytes as on 142', w.digest(open(w.W + '/daemon_state.json', 'rb').read()).startswith('d1e5a613')),
    ('user name resolves', subprocess.run(['stat', '-c', '%U', w.T], stdout=subprocess.PIPE).stdout.strip() == b'thsxw'),
    ('pgrep sees the daemon', subprocess.run(['pgrep', '-u', 'thsxw', '-fc', '[f]ormal_daemon[^ ]*[.]py'], stdout=subprocess.PIPE).stdout.strip() == b'1'),
    ('task directory is read-only', pkg_ro),
]
for name, ok in items:
    print('%s %s' % ('OK  ' if ok else 'DIFF', name), flush=True)
w.end_all()
bad = sum(not ok for _, ok in items)
print('WORLD_SMOKE items=%d differences=%d' % (len(items), bad))
raise SystemExit(1 if bad else 0)
