# CL1008 side B, r2 (W1 three nonzero exits in a row): supersedes rehearse_s08_waiter.py (fd882d05...); A02 and A15
# follow the r2 W1 rule, A16 (requested by the coordinator) and A17 (executor's addition) are new; rest unchanged.
# CL1008 side B: stand-in rehearsal of s08_waiter.py on 142 (acceptance plan rows A01-A15).  Every path is under
# ROOT (a new directory, created exclusively); called scripts are stand-ins that log their call and exit with a set
# code after printing a set line; GPU state is a stand-in file; side A is simulated by a thread that creates the
# launch directory / t_release file and edits the GPU file on a timetable.  Shortened intervals are passed to the
# waiter as parameters and recorded in its start event.  Nothing real is read or written: no GPU, no 06/08/MTR path.
# A waiter still running after CASE_LIMIT s is ended by the driver (its own child only) and the case fails.
# usage: python3 -I -S -B rehearse_s08_waiter.py WAITER ROOT [CASES, comma-separated; default all]
import hashlib, json, os, subprocess, sys, threading, time

WAITER, ROOT = sys.argv[1], sys.argv[2]
ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
os.mkdir(ROOT)
FAST = ['--p1-poll', '0.5', '--gpu-poll', '0.5', '--mtr-window', '4', '--status-delay', '2']
CASE_LIMIT = 40.0
results = []
print('REHEARSAL waiter=%s sha256=%s root=%s fast=%s case_limit=%s only=%s' % (
    WAITER, hashlib.sha256(open(WAITER, 'rb').read()).hexdigest(), ROOT, FAST, CASE_LIMIT, sorted(ONLY) if ONLY else 'all'))


def standin(path, calls, name, body):
    with open(path, 'x') as f:
        f.write('echo "$(date +%%s.%%N) %s" >> %s\n%s\n' % (name, calls, body))
    return {'path': path, 'sha256': hashlib.sha256(open(path, 'rb').read()).hexdigest()}


def case(cid, p1='pass3', rc_body='PASS', launch_rc=0, gpu0='', timeline=(), deadline=None, bad_sha=None, run_twice=False):
    d = os.path.join(ROOT, cid); os.mkdir(d)
    calls, gpu = os.path.join(d, 'calls.log'), os.path.join(d, 'gpu1.txt')
    open(gpu, 'x').write(gpu0)
    mtr = os.path.join(d, 'mtr', 'launch_a1'); os.mkdir(os.path.join(d, 'mtr'))
    cnt = os.path.join(d, 'p1count')
    p1body = {
        'pass3': 'n=$(cat %s 2>/dev/null || echo 0); n=$((n+1)); echo $n > %s; '
                 'if [ $n -lt 3 ]; then echo "WAIT_FINAL_RECEIPT 149"; exit 0; fi; echo "P1_TERMINAL_CKPT_VERIFIED {}"; exit 0' % (cnt, cnt),
        'wait': 'echo "WAIT_FINAL_RECEIPT 149"; exit 0',
        'rc1': 'echo "Traceback: AssertionError"; exit 1',
        'nomark': 'echo "something else"; exit 0',
        # A16: exit 1, exit 1, WAIT, then VERIFIED
        'r2w': 'n=$(cat %s 2>/dev/null || echo 0); n=$((n+1)); echo $n > %s; '
               'if [ $n -le 2 ]; then echo "Traceback: JSONDecodeError"; exit 1; fi; '
               'if [ $n -eq 3 ]; then echo "WAIT_FINAL_RECEIPT 149"; exit 0; fi; echo "P1_TERMINAL_CKPT_VERIFIED {}"; exit 0' % (cnt, cnt),
        # A17: exit 1, WAIT, exit 1, WAIT, exit 1, then VERIFIED (never two nonzero exits in a row)
        'alt': 'n=$(cat %s 2>/dev/null || echo 0); n=$((n+1)); echo $n > %s; '
               'if [ $n -ge 6 ]; then echo "P1_TERMINAL_CKPT_VERIFIED {}"; exit 0; fi; '
               'if [ $((n %% 2)) -eq 1 ]; then echo "Traceback: JSONDecodeError"; exit 1; fi; echo "WAIT_FINAL_RECEIPT 149"; exit 0' % (cnt, cnt),
    }[p1]
    rcb = {'PASS': 'echo "READCHECK_ENTRY_EXIT_0"; echo "READCHECK_CONTENT_PASS 486484"; exit 0',
           'nomark': 'echo "READCHECK_ENTRY_EXIT_0"; exit 0',
           'rc3': 'echo "READCHECK_CONTENT_PASS 486484"; echo "READCHECK_ENTRY_EXIT_3"; exit 3'}[rc_body]
    man = {'p1': standin(os.path.join(d, 'p1.sh'), calls, 'p1', p1body),
           'readcheck': standin(os.path.join(d, 'readcheck.sh'), calls, 'readcheck', rcb),
           'launch': standin(os.path.join(d, 'launch.sh'), calls, 'launch', 'echo "WOMD08_FORMAL_SUBMITTED_PID 12345"; exit %d' % launch_rc),
           'status': standin(os.path.join(d, 'status.sh'), calls, 'status', 'echo "WOMD08_SAME_SEED_MANIFEST_PASS r"; exit 0')}
    if bad_sha:
        man[bad_sha]['sha256'] = '0' * 64
    mf = os.path.join(d, 'manifest.json'); json.dump(man, open(mf, 'x'))
    run = os.path.join(d, 'run')
    args = ['/usr/bin/python3', '-I', '-S', '-B', WAITER, '--run-dir', run, '--manifest', mf, '--mtr-launch-dir', mtr,
            '--gpu-file', gpu] + FAST
    if deadline is not None:
        args += ['--deadline-unix', str(time.time() + deadline)]
    marks = {}

    def sim(t_start):
        for at, act, arg in timeline:
            time.sleep(max(0.0, t_start + at - time.time()))
            if act == 'mkdir':
                os.mkdir(mtr)
            elif act == 'release':
                open(os.path.join(mtr, 't_release_unix'), 'x').write('%.3f\n' % time.time())
            elif act == 'gpu':
                tmp = gpu + '.tmp'; open(tmp, 'w').write(arg); os.replace(tmp, gpu)
            marks[act + ':' + arg.strip() if act == 'gpu' else act] = time.time()

    t_start = time.time()
    th = threading.Thread(target=sim, args=(t_start,)); th.start()
    out = open(os.path.join(d, 'waiter.out'), 'x')
    p = subprocess.Popen(args, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    second = None
    if run_twice:
        time.sleep(1.0)
        out2 = open(os.path.join(d, 'waiter2.out'), 'x')
        second = subprocess.call(args, stdout=out2, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    try:
        rc = p.wait(timeout=CASE_LIMIT)
        overrun = False
    except subprocess.TimeoutExpired:
        p.terminate(); rc = p.wait(); overrun = True
    th.join()
    evf = os.path.join(run, 'events.jsonl')
    ev = [json.loads(l) for l in open(evf)] if os.path.exists(evf) else []
    cl = [l.split() for l in open(calls)] if os.path.exists(calls) else []
    names = [c[1] for c in cl]
    stopf = os.path.join(run, 'STOP.json')
    info = {'case': cid, 'waiter_rc': rc, 'overrun': overrun, 'calls': names, 'kinds': [e['kind'] for e in ev],
            'stop': json.load(open(stopf)) if os.path.exists(stopf) else None,
            'abandon': os.path.exists(os.path.join(run, 'ABANDONED.json')),
            'marks_s': {k: round(v - t_start, 2) for k, v in marks.items()},
            'calls_s': [[c[1], round(float(c[0]) - t_start, 2)] for c in cl],
            'params': next((e['params'] for e in ev if e['kind'] == 'start'), None), 'second_rc': second}
    first = lambda nm: next((float(c[0]) for c in cl if c[1] == nm), None)
    return info, ev, first, marks, names


def A01():
    i, ev, first, m, n = case('A01')
    ok = n == ['p1', 'p1', 'p1', 'readcheck', 'launch', 'status'] and i['kinds'][-1] == 'done' and i['stop'] is None \
        and first('status') - first('launch') >= 2.0
    return i, ok, 'W1 W3 W4 W6 conforming: p1 x3, read check, launch, status >= status-delay after launch, done'


def gaps(i, name):
    t = [s for nm, s in i['calls_s'] if nm == name]
    return [round(b - a, 2) for a, b in zip(t, t[1:])]


def A02():
    i, ev, first, m, n = case('A02', p1='rc1')
    ok = n == ['p1', 'p1', 'p1'] and bool(i['stop']) and i['stop']['step'] == 'W1' and i['stop']['rc'] == [1, 1, 1] \
        and all(g >= 0.5 for g in gaps(i, 'p1'))
    return i, ok, 'W1: P1 exit 1 three times in a row (>= p1-poll apart) stops at W1 with rc [1,1,1], no later call'


def A16():
    i, ev, first, m, n = case('A16', p1='r2w')
    ok = n == ['p1'] * 4 + ['readcheck', 'launch', 'status'] and i['stop'] is None and i['kinds'][-1] == 'done' \
        and all(g >= 0.5 for g in gaps(i, 'p1'))
    return i, ok, 'W1: exit 1, exit 1, WAIT, VERIFIED -> continues to read check, launch, status, done'


def A17():
    i, ev, first, m, n = case('A17', p1='alt')
    ok = n == ['p1'] * 6 + ['readcheck', 'launch', 'status'] and i['stop'] is None and i['kinds'][-1] == 'done'
    return i, ok, 'W1: three nonzero exits not in a row (WAIT between) -> continues to done'


def A03():
    i, ev, first, m, n = case('A03', p1='nomark')
    return i, n == ['p1'] and bool(i['stop']) and i['stop']['step'] == 'W1', 'W1: P1 exit 0 without a marker stops at W1'


def A04():
    i, ev, first, m, n = case('A04', timeline=((2.5, 'mkdir', ''), (2.6, 'gpu', '777\n'), (6.0, 'gpu', ''), (8.0, 'release', '')))
    ok = first('readcheck') is not None and first('readcheck') >= m['release'] and n[-3:] == ['readcheck', 'launch', 'status']
    return i, ok, 'W2: side A appears after W1; read check only after t_release (GPU1 free earlier)'


def A05():
    i, ev, first, m, n = case('A05', timeline=((2.5, 'mkdir', ''), (2.6, 'gpu', '777\n'), (4.0, 'release', ''), (9.0, 'gpu', '')))
    return i, first('readcheck') is not None and first('readcheck') >= m['gpu:'], 'W2: t_release while GPU1 busy; read check only after GPU1 free'


def A06():
    i, ev, first, m, n = case('A06')
    w1 = next(e['unix'] for e in ev if e['kind'] == 'w1_pass')
    return i, first('readcheck') is not None and first('readcheck') - w1 >= 4.0, 'W2: no side A; read check >= mtr-window after W1 pass'


def A07():
    i, ev, first, m, n = case('A07', gpu0='4242\n', timeline=((5.0, 'gpu', ''),))
    return i, first('readcheck') is not None and first('readcheck') >= m['gpu:'] + 4.0, 'W2: GPU1 busy after W1; read check >= GPU1 free + window'


def A08():
    i, ev, first, m, n = case('A08', rc_body='nomark')
    return i, n.count('readcheck') == 1 and 'launch' not in n and i['stop']['step'] == 'W3', 'W3: exit 0 without READCHECK_CONTENT_PASS stops, no launch'


def A09():
    i, ev, first, m, n = case('A09', rc_body='rc3')
    return i, 'launch' not in n and bool(i['stop']) and i['stop']['step'] == 'W3' and i['stop']['rc'] == 3, 'W3: exit 3 (pass line printed) stops, no launch'


def A10():
    i, ev, first, m, n = case('A10', launch_rc=2)
    return i, n.count('launch') == 1 and 'status' not in n and bool(i['stop']) and i['stop']['step'] == 'W4' and i['stop']['rc'] == 2, 'W4: launch exit 2 stops, no status'


def A11():
    i, ev, first, m, n = case('A11', p1='wait', deadline=3.0)
    return i, i['abandon'] and 'readcheck' not in n and not i['overrun'], 'W7: deadline while in W1 -> abandon record, no read check'


def A12():
    i, ev, first, m, n = case('A12', gpu0='4242\n', deadline=4.0)
    return i, i['abandon'] and 'readcheck' not in n and not i['overrun'], 'W7: deadline while in W2 -> abandon record, no read check'


def A13():
    i, ev, first, m, n = case('A13', run_twice=True)
    ok = i['second_rc'] not in (0, None) and n.count('readcheck') == 1 and sum(1 for e in ev if e['kind'] == 'start') == 1
    return i, ok, 'W7: second waiter on the same run directory refused; one start event, one read check'


def A14():
    i, ev, first, m, n = case('A14', bad_sha='readcheck')
    return i, 'readcheck' not in n and bool(i['stop']) and i['stop']['step'] == 'W3' and 'digest' in i['stop']['why'], 'original bytes: digest mismatch stops before the call'


CASES = [A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14, A16, A17]
for fn in CASES:
    if ONLY and fn.__name__ not in ONLY:
        continue
    i, ok, why = fn()
    i['verdict'] = 'PASS' if ok else 'FAIL'; i['why'] = why
    results.append(i)
    print('CASE %s %s %s' % (i['case'], i['verdict'], why)); print('  ' + json.dumps(i, sort_keys=True)[:1800]); sys.stdout.flush()

if not ONLY or 'A15' in ONLY:
    STEP_SCRIPT = {'W1': 'p1', 'W3': 'readcheck', 'W4': 'launch'}
    # a stopped step is called once, except W1 after nonzero exits: as many calls as exit codes in its stop record
    allowed = lambda s: len(s['rc']) if isinstance(s['rc'], list) else 1
    retry = [r['case'] for r in results if r['stop'] and r['calls'].count(STEP_SCRIPT[r['stop']['step']]) > allowed(r['stop'])]
    left = all(os.path.exists(os.path.join(ROOT, r['case'], f)) for r in results
               for f in ('p1.sh', 'readcheck.sh', 'launch.sh', 'status.sh', 'manifest.json'))
    ok = bool(results) and left and not retry
    results.append({'case': 'A15', 'verdict': 'PASS' if ok else 'FAIL', 'retry_cases': retry, 'files_left': left,
                    'why': 'W5: no stopped step called again (W1: once per recorded exit code); every stand-in and manifest still present'})
    print('CASE A15 %s no retry %r, files left %r' % ('PASS' if ok else 'FAIL', retry, left))
json.dump(results, open(os.path.join(ROOT, 'RESULTS.json'), 'x'), indent=1, sort_keys=True)
print('REHEARSAL %s %d/%d' % ('PASS' if all(r['verdict'] == 'PASS' for r in results) else 'FAIL',
                               sum(r['verdict'] == 'PASS' for r in results), len(results)))
