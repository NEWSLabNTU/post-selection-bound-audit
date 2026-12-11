"""CL436, CL536 point 4: resident memory at every check point of the frozen arms core. Out of the package; stand-in only.

  python -B m_rss12.py --out FILE [--skip-noise-run] -- <womdr.entry arguments>     started in the package root

cl298_core.rss_check is wrapped in memory: the wrapper writes one line (source line of the caller, label, VmRSS, VmHWM,
time) and then calls the unchanged function, which still compares with 12 GiB and still raises. The record is written
before that call, so a reading that raises is recorded too. No file of the package changes.
--skip-noise-run: the noise hook still prepares (so the memory held when arms starts is the same) but does not run. It
follows arms, so nothing up to the last check point depends on it.
"""
import json
import os
import sys
import time

args = sys.argv[1:sys.argv.index('--')]
rest = sys.argv[sys.argv.index('--') + 1:]
OUT = args[args.index('--out') + 1]
SKIP_NOISE = '--skip-noise-run' in args
sys.path[0] = os.getcwd()                                 # the package root, as `python -m womdr.entry`
if rest[rest.index('--mode') + 1] != 'standin':
    raise SystemExit('stand-in only')
out = open(OUT, 'x', encoding='utf-8', buffering=1)


def record(event, **kw):
    rec = dict(kw, event=event, t=time.time())
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith('VmRSS:'):
                rec['rss_kb'] = int(line.split()[1])
            elif line.startswith('VmHWM:'):
                rec['hwm_kb'] = int(line.split()[1])
    out.write(json.dumps(rec, sort_keys=True) + '\n')


from womdr import arms, noise                             # noqa: E402

plain_run = arms.ArmsHook.run


def arms_run(self, ctx):
    import cl298_core as X
    real = X.rss_check

    def check(where, chk):
        caller = sys._getframe(1)
        record('check', line=caller.f_lineno, file=os.path.basename(caller.f_code.co_filename), where=where,
               limit_kb=int(X.RSS_LIMIT_GB * 1048576))
        del caller
        return real(where, chk)

    X.rss_check = check
    record('arms_begin')
    try:
        return plain_run(self, ctx)
    finally:
        record('arms_end')
        X.rss_check = real


def noise_not_run(self, ctx):
    ctx['aggregates']['noise'] = {'input_status': 'memory probe: not run'}


arms.ArmsHook.run = arms_run
if SKIP_NOISE:
    noise.NoiseHook.run = noise_not_run
from womdr import entry                                   # noqa: E402

rc = entry.main(rest)
record('process_end', rc=rc)
out.close()
sys.exit(rc)
