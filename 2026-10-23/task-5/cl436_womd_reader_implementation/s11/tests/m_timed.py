"""CL436 supplement 11, T2: the production entry with a mark (time, RSS, high-water mark) around each hook call and
around the S1 cross-seed call. It changes no value.

  python -B m_timed.py --marks FILE -- <womdr.entry arguments>     started in the package root
"""
import json
import os
import sys
import time

marks_path = sys.argv[sys.argv.index('--marks') + 1]
rest = sys.argv[sys.argv.index('--') + 1:]
sys.path[0] = os.getcwd()                                 # as `python -m womdr.entry`
out = open(marks_path, 'x', encoding='utf-8', buffering=1)


def mark(event, name):
    rec = {'event': event, 'name': name, 't': time.time()}
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith('VmRSS:'):
                rec['rss'] = int(line.split()[1]) * 1024
            elif line.startswith('VmHWM:'):
                rec['hwm'] = int(line.split()[1]) * 1024
    out.write(json.dumps(rec) + '\n')


def wrap(fn, name):
    def call(*a, **kw):
        mark('begin', name)
        try:
            return fn(*a, **kw)
        finally:
            mark('end', name)
    return call


from womdr import hooks                                   # noqa: E402

plain_hooks = hooks.default_hooks


def marked_hooks(cfg):
    hs = plain_hooks(cfg)
    for h in hs:
        for op in ('prepare', 'run'):
            setattr(h, op, wrap(getattr(h, op), '%s.%s' % (h.name, op)))
    return hs


hooks.default_hooks = marked_hooks
if 'joint' in rest:
    from womdr import projection_sign_joint as PJ

    PJ.run = wrap(PJ.run, 'projection_sign_joint.run')
from womdr import entry                                   # noqa: E402

mark('begin', 'process')
rc = entry.main(rest)
mark('end', 'process')
out.close()
sys.exit(rc)
