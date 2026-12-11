"""v2 (reason: checks/s20_rehearse_release_r5_v2.reason.txt).  CL580 section 2: the three new rehearsals of release r5, in the isolated world (usage through checks/s14_ns_run_v2.sh), each once.
Expectations fixed here, before the run.  The daemon, the switch scripts and release r5 are real; the stand-ins are named per case.
  1 race demo (as records/s19_release_race_demo_1.txt): hung queries; ~45 s after the daemon's waiting line a waiting line stamped 200 s ago
    is appended and r5 sent once.  Expected: refused (rc 3); the newest line is a loop error afterwards; no rename.
  2 killed nvidia-smi dies 100 s late (review RELEASE_R4-2): a killed nvidia-smi stuck in the driver cannot be made in user space, so a
    stand-in keeps the daemon's real code and command line and adds, through a sitecustomize on PYTHONPATH (inherited from the start), one
    live child (sleep 100) after an nvidia-smi timeout, before the TimeoutExpired is raised: the daemon then has a child from 60 s to about
    160 s after its waiting line and writes the loop error at about 160 s.  r5 is sent every 10 s from 140 s to 300 s after the waiting line.
    Expected: every send refused; at least one send starts while the line is 150 s old or more and the child lives; at least one after the
    loop-error line; no rename.  The delay printed is constructed by the stand-in, not a measurement of 142.
  3 nvidia-smi -L hangs: after a normal start the stub hangs on -L only.  Expected: r5 refused with its -L reason within 30 to 45 s; no rename.
Signals only inside this namespace (w.end_all)."""
import datetime
import os
import time

import s14_world_lib_v3 as w

REL = 'remote/release_hold_r5.sh'
WAIT = ' conditions A(lzf sums)=False B(gate1)=True'
NORMAL = open('/opt/stub/nvidia-smi').read()
HANG_QUERY = '#!/bin/sh\ncase "$*" in\n  *query*) exec sleep 100 ;;\n  *) echo "GPU 0: stand-in"; echo "GPU 1: stand-in" ;;\nesac\nexit 0\n'
HANG_L = '#!/bin/sh\ncase "$*" in\n  *-L*) exec sleep 100 ;;\nesac\n' + NORMAL.split('\n', 1)[1]
SITECUST = ('"""Rehearsal stand-in (CL580 RELEASE_R4-2): after an nvidia-smi timeout the daemon keeps one live child for 100 s, as if the killed\n'
            'nvidia-smi died late; then the TimeoutExpired is raised as before."""\n'
            'import subprocess\n_run = subprocess.run\n\n\n'
            'def run(*a, **k):\n'
            '    try:\n        return _run(*a, **k)\n'
            '    except subprocess.TimeoutExpired:\n'
            '        if a and a[0] and a[0][0] == "nvidia-smi":\n'
            '            subprocess.Popen(["sleep", "100"]).wait()\n'
            '        raise\n\n\nsubprocess.run = run\n')
bad, n = [], [0]
t0 = time.time()


def item(name, ok, seen=''):
    n[0] += 1
    print('%s [%6.1f s] %-74s | observed %s' % ('OK  ' if ok else 'DIFF', time.time() - t0, name, str(seen)[:420]), flush=True)
    if not ok:
        bad.append(name)


def lines():
    return [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]


def stamp(x):
    return datetime.datetime.strptime(x.split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()


def switch(stub):
    w.put('/opt/stub/nvidia-smi', NORMAL, 0o755)  # v2: the previous case's stub must not reach the fresh v3.1 daemon
    w.fresh(prods=w.products(20))
    for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh'):
        rc, out = w.send(rel)
        assert rc == 0, (rel, out[-2:])
    w.put('/opt/stub/nvidia-smi', stub, 0o755)
    rc, out = w.send('remote/start_v3_2_r4.sh')
    assert rc == 0 and out[-1].startswith('STARTED_V32'), out[-2:]
    return stamp([x for x in lines() if x.endswith(WAIT)][-1])


def not_released():
    return os.path.isfile(w.HOLD) and not os.path.lexists(w.MK + '/HOLD_CL522.released')


# ---- 1 race demo
t_line = switch(HANG_QUERY)
while time.time() < t_line + 45:
    time.sleep(0.5)
w.append(w.NEWLOG, '%s%s\n' % (time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(time.time() - 200)), WAIT))
rc, out = w.send(REL)
newest = lines()[-1]
print('CASE1 sent %.1f s after the waiting line; output tail: %r' % (time.time() - t_line, out[-4:]), flush=True)
item('1 race demo: refused (rc 3), the newest line is now a loop error, no rename', rc == 3 and out[-1].startswith('RELEASE_REFUSED')
     and ' loop error ' in newest and not_released(), (rc, out[-1:], newest[:90]))

# ---- 2 killed nvidia-smi dies 100 s late (stand-in)
w.put('/tmp/r5_sitecust/sitecustomize.py', SITECUST)
os.environ['PYTHONPATH'] = '/tmp/r5_sitecust'
t_line = switch(HANG_QUERY)
del os.environ['PYTHONPATH']
sends = []
nxt = t_line + 140
while nxt <= t_line + 300:
    while time.time() < nxt:
        time.sleep(0.2)
    start = time.time() - t_line
    rc, out = w.send(REL)
    sends.append((round(start, 1), rc, out[-1][:110] if out else '', not_released()))
    nxt += 10
lg = lines()
waits = [x for x in lg if x.endswith(WAIT)]
errs = [x for x in lg if ' loop error ' in x]
t_err = stamp(errs[0]) if errs else None
for s in sends:
    print('CASE2 send at %6.1f s after the waiting line: rc=%s last=%r hold_kept=%s' % s, flush=True)
print('CASE2 first loop error %.0f s after the waiting line (constructed by the stand-in, not a measurement of 142)' % ((t_err or 0) - t_line), flush=True)
item('2 dies late: every send refused (rc 3), the hold kept', bool(sends) and all(s[1] == 3 and s[2].startswith('RELEASE_REFUSED') and s[3] for s in sends),
     sorted({s[1] for s in sends}))
item('2 dies late: a send started while the line was >= 150 s old and before the loop error (the child alive)', t_err is not None
     and any(150 <= s[0] and s[0] + t_line < t_err - 1 for s in sends), [s[0] for s in sends])
item('2 dies late: a send started after the loop-error line', t_err is not None and any(s[0] + t_line > t_err for s in sends), t_err and round(t_err - t_line))

# ---- 3 nvidia-smi -L hangs
switch(NORMAL)
w.put('/opt/stub/nvidia-smi', HANG_L, 0o755)
s3 = time.time()
rc, out = w.send(REL)
took = time.time() - s3
item('3 -L hangs: refused with the -L reason within 30-45 s, no rename', rc == 3 and bool(out) and 'nvidia-smi -L failed or did not answer within 30 s' in out[-1]
     and 30 <= took <= 45 and not_released(), (rc, out[-1:], round(took, 1)))
w.put('/opt/stub/nvidia-smi', NORMAL, 0o755)
w.end_all()
print('RELEASE_R5_NEW items=%d differences=%d %s' % (n[0], len(bad), bad), flush=True)
raise SystemExit(1 if bad else 0)
