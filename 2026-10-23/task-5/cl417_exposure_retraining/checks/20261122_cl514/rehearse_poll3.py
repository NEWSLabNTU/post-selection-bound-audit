"""Rehearsal of poll3 (second version) on stand-ins.  No ssh, nothing stopped, nothing deleted.  Expected outcomes are written below, before the run.

Replaced: the probe transport (a stand-in, also as a real child process named ssh_log.py), the sleeps, the clocks, the bound paths where named.
Not covered: real ssh, the harness keeping a background task alive, sleep or restart of this PC, a hung df on 241.

usage: python -I -B rehearse_poll3.py POLL3_PY NEW_WORK_DIR"""
import importlib.util, io, os, re, subprocess, sys, time

src, work = sys.argv[1:]
spec = importlib.util.spec_from_file_location('poll3', src)
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
os.makedirs(work)
total = failed = 0


def verdict(name, ok, detail=''):
    global total, failed
    total += 1
    failed += not ok
    print('%s %02d %s%s' % ('PASS' if ok else 'FAIL', total, name, (' | ' + str(detail)) if detail else ''))


def probe(gpu=True, end=True, **kw):
    f = dict(time='2026-11-22T22:00:00+08:00', job='alive', entry='alive', terminal='absent', steps='140000', steps_stale='no',
             step_log_age_s='-2', watchers='0', my_deployed='no', evo_low='no', evo_free='143700000000')
    f.update(kw)
    s = ('0, 13714 MiB, 53 %\n' if gpu else '') + ''.join('%s=%s\n' % (k, v) for k, v in f.items() if v is not None)
    return s + ('probe_end\n\n[ssh_log] #1 host=10.4.42.241 rc=0\n' if end else '\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n')


OK = (probe(), 0)
LOW = (probe(evo_low='yes', evo_free='49999999999'), 0)
LOWER = (probe(evo_low='yes', evo_free='12000000000'), 0)
DEAD = (probe(job='gone', entry='gone', terminal='present'), 0)
PART = ('0, 13714 MiB\n\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n', 0)
PART_GONE = ('job=gone\n\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n', 0)
CUT = (probe(end=False, evo_free='49'), 0)
TRACE = ('Traceback\nFileExistsError: [WinError 183]\n', 1)
OUTER = ('', 'outer_timeout')
R13, R5 = ('raise', 13), ('raise', 5)
END = 'ALERT poll_end'
F, RF, E, RE_ = 'ALERT probe_failing', 'RECOVERED probe_failing', 'ALERT probe_error', 'RECOVERED probe_error'
A_LOW, R_LOW = 'ALERT evo_low=yes', 'RECOVERED evo_low=no'


def one(k, abnormal, normal):
    return [OK, (probe(**{k: abnormal}), 0), (probe(**{k: abnormal}), 0), OK], ['STARTED', 'ALERT %s=%s' % (k, abnormal), 'RECOVERED %s=%s' % (k, normal), END]


# name, probe answers in order, expected rc, expected events, expected probes sent
CASES = [
    ('ruled case: below 50 GB, then back', [OK, LOW, LOWER, LOW, OK, OK], 0, ['STARTED', A_LOW, R_LOW, END], 6),
    ('all normal', [OK] * 4, 0, ['STARTED', END], 4),
    ('low twice', [OK, LOW, OK, LOW, OK], 0, ['STARTED', A_LOW, R_LOW, A_LOW, R_LOW, END], 5),
    ('already low at the first probe', [LOW, LOW], 0, ['STARTED+' + A_LOW, END], 2),
    ('job ends', [OK, DEAD, DEAD, DEAD], 0, ['STARTED', 'ALERT job=gone+ALERT entry=gone+ALERT terminal=present', END], 4),
    ('job gone first, record later', [OK, (probe(job='gone'), 0), (probe(job='gone', terminal='present'), 0)], 0, ['STARTED', 'ALERT job=gone', 'ALERT terminal=present', END], 3),
    ('watcher count changes', [OK, (probe(watchers='1'), 0), (probe(watchers='1'), 0), (probe(watchers='2'), 0)], 0, ['STARTED', 'ALERT watchers=1', 'ALERT watchers=2', END], 4),
    ('low while stale', [OK, LOW, (probe(evo_low='yes', evo_free='1', steps_stale='yes'), 0)], 0, ['STARTED', A_LOW, 'ALERT steps_stale=yes', END], 3),
]
for key, bad, good in (('job', 'gone', 'alive'), ('entry', 'gone', 'alive'), ('terminal', 'present', 'absent'), ('steps_stale', 'yes', 'no'),
                       ('watchers', '1', '0'), ('my_deployed', 'yes', 'no'), ('evo_low', 'yes', 'no')):
    seq, want = one(key, bad, good)
    CASES.append(('alert once and recovery: ' + key, seq, 0, want, 4))
for label, answer, tag, back in (
        ('free number empty', probe(evo_free=''), 'evo_low', 'no'),
        ('step count empty', probe(steps=''), 'steps_stale', 'no'),
        ('age empty', probe(step_log_age_s=''), 'steps_stale', 'no'),
        ('age hugely negative', probe(step_log_age_s='-1764000000'), 'steps_stale', 'no'),
        ('field missing', probe(job=None), 'job', 'alive'),
        ('nvidia-smi line missing', probe(gpu=False), 'gpu_query', 'ok')):
    CASES.append(('unreadable once, then back: ' + label, [OK, (answer, 0), (answer, 0), OK], 0,
                  ['STARTED', 'ALERT %s=unreadable' % tag, 'RECOVERED %s=%s' % (tag, back), END], 4))
CASES += [
    ('age -10 is normal', [OK, (probe(step_log_age_s='-10'), 0)], 0, ['STARTED', END], 2),
    ('three failures only', [OK, PART, PART, PART, OK], 0, ['STARTED', END], 5),
    ('counter resets', [OK, PART, PART, PART, OK, PART, PART, PART, OK], 0, ['STARTED', END], 9),
    ('failing exactly at the fourth', [OK, PART, PART, PART, PART], 0, ['STARTED', F, END], 5),
    ('outer timeouts', [OK, OUTER, OUTER, OUTER, OUTER, OK], 0, ['STARTED', F, RF, END], 6),
    ('long failure twice', [OK] + [PART] * 6 + [OK] + [PART] * 4 + [OK, OK], 0, ['STARTED', F, RF, F, RF, END], 14),
    ('change at the end of an outage', [OK] + [PART] * 4 + [LOW], 0, ['STARTED', F, RF + '+' + A_LOW, END], 6),
    ('low, cut answer, still low', [OK, LOW, CUT, LOW], 0, ['STARTED', A_LOW, END], 4),
    ('partial answer with job gone', [OK, PART_GONE, PART_GONE, OK], 0, ['STARTED', 'ALERT job=gone', 'RECOVERED job=alive', END], 4),
    ('wrapper error once, then back', [OK, TRACE, TRACE, OK, TRACE, OK], 0, ['STARTED', E, RE_, E, RE_, END], 6),
    ('a different error is reported', [OK, R13, R13, R5, OK], 0, ['STARTED', E, E, RE_, END], 5),
    ('errors also count as failures', [OK, R13, R13, R13, R13, OK], 0, ['STARTED', E, F, RF + '+' + RE_, END], 6),
    ('unrelated permission text is no refusal', [OK, (probe() + 'grep: /proc/1: Permission denied\n', 0)], 0, ['STARTED', END], 2),
    ('refused word, first probe', [('REFUSED: denied word\n', 2), OK], 4, ['ALERT probe_refused'], 1),
    ('refused host', [OK, ('REFUSED host\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('refused rm', [OK, ('REFUSED: rm outside CL131 dirs: rm x\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('wrapper usage error', [OK, ('usage: ssh_log.py\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('host key failure', [('Host key verification failed.\n\n[ssh_log] #1 host=10.4.42.241 rc=255\n', 0), OK], 4, ['ALERT probe_refused'], 1),
    ('key refused', [('x@y: Permission denied (publickey).\n\n[ssh_log] #1 host=10.4.42.241 rc=255\n', 0), OK], 4, ['ALERT probe_refused'], 1),
]


def bodies(d):
    return [open(os.path.join(d, n), encoding='ascii').read() for n in sorted(os.listdir(d)) if n.startswith('event_')]


def tags(body):
    return '+'.join(re.findall(r'STARTED|(?:ALERT|RECOVERED) [a-z_]+(?:=[a-z0-9]+)?', body))


def play(d, seq, interval=7, out=None, check=lambda: True):
    it, sent, pauses = iter(seq), [], []

    def fake(path):
        sent.append(1)
        a, b = next(it)
        with open(path, 'xb') as f:
            f.write(b'' if a == 'raise' else a.encode('utf-8'))
        if a == 'raise':
            raise OSError(b, 'stand-in')
        return b

    rc = P.run(d, len(seq), interval, fetch_one=fake, pause=pauses.append, check=check, out=io.StringIO() if out is None else out)
    return rc, len(sent), pauses


for k, (name, seq, want_rc, want, want_sent) in enumerate(CASES, 1):
    d = os.path.join(work, 'case_%02d' % k)
    rc, sent, pauses = play(d, seq)
    got = [tags(b) for b in bodies(d)]
    done = len([x for x in os.listdir(d) if x.startswith('done_')])
    want_done = want_sent - (1 if want_rc == 4 else 0)
    ok = rc == want_rc and got == want and sent == want_sent and pauses == [7] * (sent - 1) and done == want_done
    if name == 'failing exactly at the fourth':
        ok = ok and 'failed=4' in bodies(d)[1] and 'file=tick_00005.txt' in bodies(d)[1]
    if name == CASES[0][0]:
        ok = ok and 'evo_free=49999999999' in bodies(d)[1] and 'evo_free=143700000000' in bodies(d)[2]
    verdict(name, ok, 'rc=%s sent=%d done=%d events=%s%s' % (rc, sent, done, got, '' if ok else ' expected=%s' % want))

# event writes fail for a while: the alert and the recovery are both kept, in order, and no done mark is written meanwhile
real_publish = P.publish
count = [0]


def flaky(path, data, attempt):
    count[0] += 1
    if 2 <= count[0] <= 3:
        raise PermissionError(13, 'stand-in')
    real_publish(path, data, attempt)


P.publish = flaky
d = os.path.join(work, 'write_fails')
rc, sent, _ = play(d, [OK, LOW, OK, OK])
P.publish = real_publish
got = [tags(b) for b in bodies(d)]
done = sorted(x for x in os.listdir(d) if x.startswith('done_'))
verdict('failed event write keeps alert and recovery', rc == 0 and got == ['STARTED', A_LOW, R_LOW, END] and done == ['done_00001.txt', 'done_00004.txt'], '%s %s' % (got, done))


def never(path, data, attempt):
    raise PermissionError(13, 'stand-in')


P.publish = never
rc, sent, _ = play(os.path.join(work, 'refused_unwritable'), [('REFUSED: denied word\n', 2), OK])
verdict('a refusal stops even if its event cannot be written', rc == 4 and sent == 1)
rc, sent, _ = play(os.path.join(work, 'end_unwritable'), [OK])
verdict('events left unwritten at the end: rc 6', rc == 6 and sent == 1)
P.publish = real_publish


class Closed:
    def write(self, s):
        raise OSError(22, 'closed')

    def flush(self):
        raise OSError(22, 'closed')


d = os.path.join(work, 'stdout_closed')
rc, sent, _ = play(d, [OK, LOW, OK], out=Closed())
verdict('closed stdout changes nothing', rc == 0 and [tags(b) for b in bodies(d)] == ['STARTED', A_LOW, R_LOW, END])

calls = []
try:
    P.run(os.path.join(work, 'case_01'), 1, 7, fetch_one=lambda p: calls.append(p), check=lambda: True, out=io.StringIO())
    ok = False
except FileExistsError:
    ok = not calls
verdict('an existing run name fails before any probe', ok)

# the bound-file check that production uses (check=None), on copies
saved = P.PROBE, P.WRAPPER
verdict('the real bound files verify', P.bound_ok())
probe_bytes, wrapper_bytes = open(P.PROBE, 'rb').read(), open(P.WRAPPER, 'rb').read()
for label, change_at, data, want_rc, want_sent in (('unchanged', None, None, 0, 3), ('altered before start', 0, b'x', 3, 0),
                                                   ('altered after tick 1', 1, b'x', 3, 1), ('missing', 0, None, 3, 0)):
    base = os.path.join(work, 'bound_' + label.replace(' ', '_'))
    os.makedirs(base)
    a, b = os.path.join(base, 'probe.sh'), os.path.join(base, 'ssh_log.py')
    with open(a, 'xb') as f:
        f.write(probe_bytes)
    with open(b, 'xb') as f:
        f.write(wrapper_bytes)
    P.PROBE, P.WRAPPER = a, b
    n = []

    def alter():
        if data is None:
            P.PROBE = os.path.join(base, 'no_such_file')
        else:
            other = os.path.join(base, 'altered.sh')
            with open(other, 'xb') as f:
                f.write(probe_bytes + data)
            P.PROBE = other

    if change_at == 0:
        alter()

    def fake_bound(path):
        n.append(1)
        with open(path, 'xb') as f:
            f.write(OK[0].encode())
        if change_at == len(n):
            alter()
        return 0

    rc = P.run(os.path.join(base, 'run'), 3, 7, fetch_one=fake_bound, pause=lambda s: None, out=io.StringIO())
    verdict('production binding check: ' + label, rc == want_rc and len(n) == want_sent, 'rc=%s sent=%d' % (rc, len(n)))
P.PROBE, P.WRAPPER = saved

n = []
answers = iter([True, OSError(13, 'locked'), True])


def check_locked():
    a = next(answers)
    if a is not True:
        raise a
    return True


def fake_locked(path):
    n.append(1)
    with open(path, 'xb') as f:
        f.write(OK[0].encode())
    return 0


d = os.path.join(work, 'binding_read_error')
rc = P.run(d, 3, 7, fetch_one=fake_locked, pause=lambda s: None, check=check_locked, out=io.StringIO())
verdict('binding read error: nothing sent on that tick', rc == 0 and len(n) == 2 and [tags(b) for b in bodies(d)] == ['STARTED', E, RE_, END])

ok = all(P.main(a) == 2 for a in (['run', os.path.join(work, 'x'), '0', '300'], ['run', os.path.join(work, 'x'), '5', '0'], ['run', 'relative', '5', '300']))
verdict('bad arguments are refused', ok and not os.path.exists(os.path.join(work, 'x')))


# waiter
def stepped(values):
    it = iter(values)
    last = [0.0]

    def clock():
        for v in it:
            last[0] = v
            return v
        last[0] += 100.0
        return last[0]
    return clock


def waited(d, cursor, ack=None, clock=None):
    out, pauses = io.StringIO(), []
    rc = P.wait(d, cursor, ack, pause=pauses.append, clock=clock or time.time, out=out)
    return rc, out.getvalue(), len(pauses)


w = os.path.join(work, 'case_01')  # four events
rc, text, _ = waited(w, 'case_01:1')
verdict('waiter returns only events after the cursor', rc == 0 and 'event=1 ' not in text and 'event=2 ' in text and 'next=case_01:4' in text)
marks = max(os.path.getmtime(os.path.join(w, n)) for n in os.listdir(w) if n.startswith('done_'))
limit = 3 * 7 + P.FETCH_TIMEOUT_S
rc, text, pauses = waited(w, 'case_01:4', clock=stepped([marks, marks + 1, marks + limit - 1, marks + limit + 1]))
rc2, text2 = rc, text
verdict('waiter at the last event waits, then reports silence', rc == 5 and pauses >= 2 and 'next=case_01:4' in text and 'event=' not in text, 'rc=%s pauses=%d' % (rc, pauses))
ack = re.search(r'silence_ack=(\S+)', text).group(1)
late = marks + 10000
rc, text, pauses = waited(w, 'case_01:4', ack, clock=stepped([late, late + 50, late + 100]))
verdict('an acknowledged silence does not fire at once, and fires after one more limit', rc == 5 and pauses >= 2, 'pauses=%d' % pauses)
slept = [marks, marks + 1, marks + 1000, marks + 1100, marks + 1150, marks + 1200]
rc, text, pauses = waited(w, 'case_01:4', clock=stepped(slept))
verdict('one bounded grace after this PC sleeps', rc == 5 and pauses >= 3, 'pauses=%d' % pauses)
verdict('cursor of another run refused', waited(w, 'poll_02:1')[0] == 2)
verdict('cursor above the last event refused', waited(w, 'case_01:5')[0] == 2)
rc, text, _ = waited(os.path.join(work, 'absent'), 'absent:0', clock=stepped([0, 100, 10 ** 5]))
verdict('a poll that never started is reported', rc == 5 and 'last=none' in text)
bad = os.path.join(work, 'damaged')
os.makedirs(bad)
open(os.path.join(bad, 'event_00001.txt'), 'xb').close()
rc, text, _ = waited(bad, 'damaged:0')
verdict('a damaged event wakes and is not skipped', rc == 6 and 'next=damaged:0' in text)

# the ruled case in real processes: poll3's main, its real fetch, a stand-in wrapper, a real waiter, the poll alive afterwards
live = os.path.join(work, 'live')
fake_pb = os.path.join(live, 'phase_b')
os.makedirs(os.path.join(fake_pb, 'calls'))
with open(os.path.join(live, 'probe.sh'), 'xb') as f:
    f.write(b'# stand-in probe\n')
wrapper_src = ('import os, sys\n'
               'd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls")\n'
               'n = len(os.listdir(d)) + 1\n'
               'open(os.path.join(d, "%d" % n), "x").close()\n'
               'low = 4 <= n <= 16\n'
               'print("0, 13714 MiB, 53 %")\n'
               'print("time=t%d\\njob=alive\\nentry=alive\\nterminal=absent\\nsteps=1\\nsteps_stale=no\\nstep_log_age_s=-1\\nwatchers=0\\nmy_deployed=no" % n)\n'
               'print("evo_low=yes\\nevo_free=49000000000" if low else "evo_low=no\\nevo_free=143000000000")\n'
               'print("probe_end")\n'
               'print("\\n[ssh_log] #%d host=10.4.42.241 rc=0" % n)\n')
with open(os.path.join(fake_pb, 'ssh_log.py'), 'x', newline='\n') as f:
    f.write(wrapper_src)
child_src = ('import hashlib, importlib.util, sys\n'
             'src, base, rd = sys.argv[1:]\n'
             's = importlib.util.spec_from_file_location("poll3", src); P = importlib.util.module_from_spec(s); s.loader.exec_module(P)\n'
             'P.PHASE_B = base + "/phase_b"; P.WRAPPER = P.PHASE_B + "/ssh_log.py"; P.PROBE = base + "/probe.sh"\n'
             'P.PROBE_SHA, P.WRAPPER_SHA = P.sha(P.PROBE), P.sha(P.WRAPPER); P.MIN_INTERVAL_S = 1\n'
             'sys.exit(P.main(["run", rd, "32", "1"]))\n')
child = os.path.join(live, 'child.py')
with open(child, 'x', newline='\n') as f:
    f.write(child_src)
rd = os.path.join(live, 'poll_live')
proc = subprocess.Popen([sys.executable, '-I', '-B', child, src, live, rd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
t0 = time.time()
while not os.path.exists(os.path.join(rd, 'event_00001.txt')) and time.time() - t0 < 30:
    time.sleep(0.2)
seen = []
alive = False
try:
    for after in (1, 2):
        p = subprocess.run([sys.executable, '-I', '-B', src, 'wait', rd, 'poll_live:%d' % after], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100)
        seen.append((p.returncode, p.stdout.decode('ascii', 'replace')))
    time.sleep(1)
    alive = proc.poll() is None
    rc = proc.wait(timeout=150)
    got = [tags(b) for b in bodies(rd)]
    ok = seen[0][0] == 0 and A_LOW in seen[0][1] and R_LOW not in seen[0][1] and 'next=poll_live:2' in seen[0][1] \
        and seen[1][0] == 0 and R_LOW in seen[1][1] and A_LOW not in seen[1][1] and 'next=poll_live:3' in seen[1][1] \
        and alive and rc == 0 and got == ['STARTED', A_LOW, R_LOW, END] and len(os.listdir(os.path.join(fake_pb, 'calls'))) == 32
    verdict('real processes: one alert, one recovery, poll still running after it', ok, 'alive_after_recovery=%s rc=%s events=%s' % (alive, rc, got))
except subprocess.TimeoutExpired as e:
    verdict('real processes: one alert, one recovery, poll still running after it', False, repr(e))
print('REHEARSAL cases=%d failed=%d' % (total, failed))
sys.exit(1 if failed else 0)
