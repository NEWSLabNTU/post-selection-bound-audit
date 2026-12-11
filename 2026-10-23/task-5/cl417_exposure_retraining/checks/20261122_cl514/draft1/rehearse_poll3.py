"""Rehearsal of poll3 on stand-ins: no ssh, nothing stopped, nothing deleted.  Expected outcomes are in CASES, written before the run.

Replaced: the ssh probe, the sleep, and the bound-file check (exercised once separately).
Not covered: the real ssh transport, the harness keeping a background task alive, sleep or restart of this PC.

usage: python -I -B rehearse_poll3.py POLL3_PY NEW_WORK_DIR"""
import importlib.util, io, os, re, subprocess, sys, time

src, work = sys.argv[1:]
spec = importlib.util.spec_from_file_location('poll3', src)
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
os.makedirs(work)


def probe(**kw):
    f = dict(time='2026-11-22T22:00:00+08:00', job='alive', entry='alive', terminal='absent', steps='140000', steps_stale='no',
             step_log_age_s='-2', watchers='0', my_deployed='no', evo_low='no', evo_free='143700000000')
    f.update(kw)
    return '0, 13714 MiB, 53 %\n' + ''.join('%s=%s\n' % (k, v) for k, v in f.items() if v is not None) + 'probe_end\n\n[ssh_log] #1 host=x rc=0\n'


OK = probe()
LOW = probe(evo_low='yes', evo_free='49999999999')
LOWER = probe(evo_low='yes', evo_free='12000000000')
DEAD = probe(job='gone', entry='gone', terminal='present')
PART = '0, 13714 MiB\njob=alive\n'
RAISE = None

# name, probe outputs in order, expected return code, expected events (tags, in order, one string per event), ticks that must be written
CASES = [
    ('ruled case: below 50 GB, then back', [OK, LOW, LOWER, LOW, OK, OK], 0, ['STARTED', 'ALERT evo_low=yes', 'RECOVERED evo_low=no', 'ALERT poll_end'], 6),
    ('all normal', [OK] * 4, 0, ['STARTED', 'ALERT poll_end'], 4),
    ('low twice', [OK, LOW, OK, LOW, OK], 0, ['STARTED', 'ALERT evo_low=yes', 'RECOVERED evo_low=no', 'ALERT evo_low=yes', 'RECOVERED evo_low=no', 'ALERT poll_end'], 5),
    ('already low at the first probe', [LOW, LOW], 0, ['STARTED+ALERT evo_low=yes', 'ALERT poll_end'], 2),
    ('job ends', [OK, DEAD, DEAD, DEAD], 0, ['STARTED', 'ALERT job=gone+ALERT entry=gone+ALERT terminal=present', 'ALERT poll_end'], 4),
    ('job gone first, record later', [OK, probe(job='gone'), probe(job='gone', terminal='present')], 0, ['STARTED', 'ALERT job=gone', 'ALERT terminal=present', 'ALERT poll_end'], 3),
    ('entry gone', [OK, probe(entry='gone')], 0, ['STARTED', 'ALERT entry=gone', 'ALERT poll_end'], 2),
    ('step log stale, then moving', [OK, probe(steps_stale='yes'), probe(steps_stale='yes'), OK], 0, ['STARTED', 'ALERT steps_stale=yes', 'RECOVERED steps_stale=no', 'ALERT poll_end'], 4),
    ('watcher appears', [OK, probe(watchers='1'), probe(watchers='1'), probe(watchers='2')], 0, ['STARTED', 'ALERT watchers=1', 'ALERT watchers=2', 'ALERT poll_end'], 4),
    ('M_Y deployed', [OK, probe(my_deployed='yes')], 0, ['STARTED', 'ALERT my_deployed=yes', 'ALERT poll_end'], 2),
    ('low while stale', [OK, LOW, probe(evo_low='yes', evo_free='1', steps_stale='yes')], 0, ['STARTED', 'ALERT evo_low=yes', 'ALERT steps_stale=yes', 'ALERT poll_end'], 3),
    ('free number empty although the probe says no', [OK, probe(evo_free='')], 0, ['STARTED', 'ALERT evo_low=unreadable', 'ALERT poll_end'], 2),
    ('step count empty although the probe says no', [OK, probe(steps='')], 0, ['STARTED', 'ALERT steps_stale=unreadable', 'ALERT poll_end'], 2),
    ('field missing', [OK, probe(job=None)], 0, ['STARTED', 'ALERT job=unreadable', 'ALERT poll_end'], 2),
    ('three failures only', [OK, PART, PART, PART, OK], 0, ['STARTED', 'ALERT poll_end'], 5),
    ('long failure, then back', [OK] + [PART] * 9 + [OK], 0, ['STARTED', 'ALERT probe_failing', 'RECOVERED probe_failing', 'ALERT poll_end'], 11),
    ('low, failure, still low', [OK, LOW, PART, LOW], 0, ['STARTED', 'ALERT evo_low=yes', 'ALERT poll_end'], 4),
    ('fetch raises, then back', [OK, RAISE, RAISE, OK], 0, ['STARTED', 'ALERT poll_error', 'RECOVERED poll_error', 'ALERT poll_end'], 2),
    ('refused: stop, no retry', [OK, 'REFUSED: denied word\n', OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
]

failed = 0
for k, (name, seq, want_rc, want, want_ticks) in enumerate(CASES, 1):
    d = os.path.join(work, 'case_%02d' % k)
    it = iter(seq)

    def fake(path):
        text = next(it)
        if text is None:
            raise OSError('stand-in failure')
        with open(path, 'x', encoding='utf-8') as f:
            f.write(text)

    rc = P.run(d, len(seq), 0, fetch_one=fake, pause=lambda s: None, check=lambda: True, out=io.StringIO())
    got = []
    for n in sorted(x for x in os.listdir(d) if x.startswith('event_')):
        body = open(os.path.join(d, n), encoding='utf-8').read()
        tags = re.findall(r'STARTED|(?:ALERT|RECOVERED) [a-z_]+(?:=[a-z0-9]+)?', body)
        got.append('+'.join(tags))
    ticks = len([x for x in os.listdir(d) if x.startswith('tick_')])
    ok = rc == want_rc and got == want and ticks == want_ticks
    failed += not ok
    print('%s case %02d %s | rc=%s ticks=%d events=%s%s' % ('PASS' if ok else 'FAIL', k, name, rc, ticks, got, '' if ok else ' expected rc=%s ticks=%s %s' % (want_rc, want_ticks, want)))

rc = P.run(os.path.join(work, 'changed'), 2, 0, fetch_one=lambda p: None, pause=lambda s: None, check=lambda: False, out=io.StringIO())
ok = rc == 3 and os.listdir(os.path.join(work, 'changed')) == ['event_00001.txt']
failed += not ok
print('%s case bound file changed: rc 3, no probe' % ('PASS' if ok else 'FAIL'))
ok = P.bound_ok(P.bound_probe_sha())
failed += not ok
print('%s case the real bound files verify (no ssh)' % ('PASS' if ok else 'FAIL'))

# the ruled case in a real process: one alert, one recovery, and the process still running after the recovery
live = os.path.join(work, 'live')
child = r'''
import importlib.util, sys
src, d = sys.argv[1:]
s = importlib.util.spec_from_file_location("poll3", src); P = importlib.util.module_from_spec(s); s.loader.exec_module(P)
base = "time=t\njob=alive\nentry=alive\nterminal=absent\nsteps=1\nsteps_stale=no\nwatchers=0\nmy_deployed=no\n"
n = []
def fake(path):
    n.append(1)
    low = len(n) in (2, 3, 4)
    with open(path, "x") as f:
        f.write(base + ("evo_low=yes\nevo_free=49000000000\n" if low else "evo_low=no\nevo_free=143000000000\n") + "probe_end\n")
sys.exit(P.run(d, 14, 1, fetch_one=fake, check=lambda: True))
'''
child_file = os.path.join(work, 'live_child.py')
with open(child_file, 'x', encoding='utf-8') as f:
    f.write(child)
proc = subprocess.Popen([sys.executable, '-I', '-B', child_file, src, live], stdout=subprocess.DEVNULL)
deadline = time.time() + 20
still = False
while time.time() < deadline:
    if os.path.exists(os.path.join(live, 'event_00003.txt')):
        time.sleep(2)
        still = proc.poll() is None
        break
    time.sleep(0.2)
bodies = [open(os.path.join(live, 'event_%05d.txt' % i), encoding='utf-8').read() for i in (2, 3) if os.path.exists(os.path.join(live, 'event_%05d.txt' % i))]
ok = still and len(bodies) == 2 and 'ALERT evo_low=yes' in bodies[0] and 'RECOVERED evo_low=no' in bodies[1]
rc = proc.wait(timeout=40)
ok = ok and rc == 0 and len([x for x in os.listdir(live) if x.startswith('event_')]) == 4
failed += not ok
print('%s case real process: one alert, one recovery, alive_after_recovery=%s, natural end rc=%s' % ('PASS' if ok else 'FAIL', still, rc))

# waiter
w = os.path.join(work, 'case_01')
out = io.StringIO()
ok = P.wait(w, 1, 1, pause=lambda s: None, out=out) == 0 and 'ALERT evo_low=yes' in out.getvalue() and 'next_after=4' in out.getvalue()
failed += not ok
print('%s case waiter wakes on events after the given number' % ('PASS' if ok else 'FAIL'))
t = iter([time.time(), time.time() + 10 ** 5])
out = io.StringIO()
ok = P.wait(w, 99, 1, pause=lambda s: None, clock=lambda: next(t), out=out) == 5 and 'poll_silent' in out.getvalue()
failed += not ok
print('%s case waiter reports a silent poll' % ('PASS' if ok else 'FAIL'))
t = iter([0.0, 10.0 ** 5])
ok = P.wait(os.path.join(work, 'absent'), 0, 1, pause=lambda s: None, clock=lambda: next(t), out=io.StringIO()) == 5
failed += not ok
print('%s case waiter reports a poll that never started' % ('PASS' if ok else 'FAIL'))
print('REHEARSAL cases=%d failed=%d' % (len(CASES) + 6, failed))
sys.exit(1 if failed else 0)
