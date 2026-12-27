"""Counterexamples of the Codex review 5a66790b on copies of rehearsal runs.  The reviewed files are imported, never changed.
usage: /usr/bin/python3 -I -S -B try_points.py D OUT SHARED_LOG     D: folder of the third version's round; OUT: new folder; SHARED_LOG: its rehearsal copy
Each line: case | expected if the review is right | observed | SAME or DIFFERENT"""
import glob
import hashlib
import importlib.util
import io
import contextlib
import json
import os
import sys

D, OUT, LOGPY = sys.argv[1:]
os.umask(0o077)
os.mkdir(OUT)


def mod(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


E, S = mod(D + '/wmo_evidence.py', 'ev'), mod(LOGPY, 'sl')
SHA = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


def w(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'wb') as f:
        f.write(b if isinstance(b, bytes) else (json.dumps(b, ensure_ascii=False) + '\n').encode('utf-8'))


def copy(name, src):
    """A copy of one run with its evidence folder, at the place a real one has: T/formal and T/formal_launch/TIME."""
    t, old = OUT + '/' + name, '%s/%s/formal' % (D, src)
    new, ev = t + '/formal', glob.glob(old + '_launch/2*')[0]
    fix = lambda b: b.replace((old + '/').encode(), (new + '/').encode()).replace(('"%s"' % old).encode(), ('"%s"' % new).encode())  # noqa: E731
    e = new + '_launch/' + os.path.basename(ev)
    for x in os.listdir(ev):
        if os.path.isfile(ev + '/' + x) and x not in ('stdout.log', 'stderr.log', 'console.log'):
            w(e + '/' + x, fix(rd(ev + '/' + x)))
    for x in glob.glob(old + '/root/run/*') + glob.glob(old + '/root/RESULTS_*.json') + glob.glob(old + '/' + E.LOG_NAME):
        if os.path.isfile(x):
            w(new + x[len(old):], fix(rd(x)) if x.endswith(E.LOG_NAME) else rd(x))
    return new, e


def quiet(f, *a):
    o = io.StringIO()
    with contextlib.redirect_stdout(o):
        try:
            r = f(*a)
        except SystemExit as x:
            r = x.code
    return (r or 0), o.getvalue()


def book(name, run_dir, e):
    """A made-up log with the open start line of this run, and a release file bound to it: what the closing on the PC sees."""
    r = json.loads(rd(e + '/RUN.json'))
    S.RUN_ROOT, S.CONFIG_SHA256, S.MODE = r['run_root'], r['config_sha256'], r['mode']
    log = '%s/%s/LOG.md' % (OUT, name)
    w(log, b'# made-up log\n')
    rc, _ = quiet(S.start, log, '0' * 64, log + '.start')
    assert rc == 0
    line = json.loads(rd(log + '.start'))['line_sha256']
    rel = '%s/%s/RELEASE.json' % (OUT, name)
    w(rel, {'purpose': S.PURPOSE, 'run_root': r['run_root'], 'config_sha256': r['config_sha256'], 'shared_log_start_line_sha256': line})
    return log, line, rel


def bind(p, line, rel):
    j = json.loads(rd(p))
    j['run'].update(shared_log_start_line_sha256=line, release_sha256=SHA(rd(rel)))
    return j


def close(log, line, rec, *a):
    rc, t = quiet(S.end, log, line, rec, *a)
    got = [json.loads(x[5:]) for x in t.split('\n') if x.startswith('LINE {')]
    return rc, got[0] if got else None, t


n = bad = 0


def show(case, want, got):
    global n, bad
    ok = want == got
    n, bad = n + 1, bad + (not ok)
    print('%s | expected if the review is right %r | observed %r | %s' % (case, want, got, 'SAME' if ok else 'DIFFERENT'))


def ns(run_dir, out):
    r = json.loads(rd(glob.glob(run_dir + '_launch/2*')[0] + '/RUN.json'))
    rc, _ = quiet(E.notstarted, run_dir, r['mode'], r['shared_log_start_line_sha256'], out)
    return rc, json.loads(rd(out))['label_openings']


U = E.UNKNOWN
# 1b: the process left before it made its root; its PID file is lost, PROCESS.txt and EXIT are still there
rdn, e = copy('pid_there', 't_config')
show('1b control: process number there', (5, U), ns(rdn, OUT + '/pid_there/NS.json'))
rdn, e = copy('pid_lost', 't_config')
os.rename(e + '/PID', OUT + '/pid_lost/PID_taken_away')
show('1b process number lost, PROCESS.txt and EXIT there', (0, 0, True, True), ns(rdn, OUT + '/pid_lost/NS.json') + (os.path.exists(e + '/PROCESS.txt'), os.path.exists(e + '/EXIT')))

# 2: a later reading for A (left early) that is given the run folder of B (a complete run)
a, ea = copy('mix_a', 't_config')
b, _ = copy('mix_b', 'reh')
rc, _ = quiet(E.again, ea, b)
g = glob.glob(ea + '/again_*')[0]
log, line, rel = book('mix_a', a, ea)
j = bind(g + '/POST_EXIT.json', line, rel)
show('2 later reading of A in the folder of B', (0, U, True, True, SHA(rd(b + '/root/RESULTS_MAIN.json'))),
     (rc, j['label_openings'], bool(j['disagreements']), os.path.exists(g + '/SUPPLEMENT_COMPLETE'), j['results_main_sha256']))
w(g + '/BOUND.json', j)
rc, d, _ = close(log, line, log + '.end', g + '/BOUND.json', rel)
show('2 end line of A from that report', (0, U, 'complete', SHA(rd(b + '/root/RESULTS_MAIN.json'))), (rc, d and d['label_openings'], d and d['outcome'], d and d['results_main_sha256']))
rc, t = quiet(S.start, log, '0' * 64, log + '.start2')
show('2 a next start line after it', (3, True), (rc, 'used or not known to be unused' in t))

# 3a: the proof of a real stop before the opening, cut down to one item
s, es = copy('one_item', 't_stop2')
log, line, rel = book('one_item', s, es)
j = bind(es + '/POST_EXIT.json', line, rel)
assert j['label_openings'] == 0 and len(j['unused_proof']) == 8
j['unused_proof'] = {'x': True}
w(es + '/CUT.json', j)
rc, d, _ = close(log, line, log + '.end', es + '/CUT.json', rel)
show('3a exit report with one made-up item of proof', (0, 0), (rc, d and d['label_openings']))

# 3b: an impossible order of stages in a whole event log
s, es = copy('order', 't_stop2')
p = s + '/root/run/EVENTS.jsonl'
x = rd(p)
assert x.count(b'"stage": "child"') == 1
w(p, x.replace(b'"stage": "child"', b'"stage": "labels_closed"'))
os.rename(es + '/POST_EXIT.json', es + '/FIRST_POST_EXIT.json')
for f in ('FILES.txt', 'SERVER_LOG_LINES.txt'):
    os.rename(es + '/' + f, es + '/FIRST_' + f)
E.post(es, s, 3)
j = json.loads(rd(es + '/POST_EXIT.json'))
show('3b stage child renamed labels_closed', (0, True, []), (j['label_openings'], j['2_event_log']['scan_finished'], j['disagreements']))

# 4: the copy of the server log cut in its second line after the report was written
s, es = copy('cut_copy', 'reh')
rc0, _ = quiet(E.check, es)
p = es + '/SERVER_LOG_LINES.txt'
x = rd(p).split(b'\n')
w(p, x[0] + b'\n' + x[1][:60])
rc, _ = quiet(E.check, es)
show('4 copy of the server log cut in line 2: check before and after', (0, 0), (rc0, rc))
show('4 the report still holds the digest of the whole original, and the original is there', (True, True),
     (json.loads(rd(es + '/POST_EXIT.json'))['3_server_log']['sha256'] == SHA(rd(glob.glob(D + '/reh/formal/' + E.LOG_NAME)[0])), json.loads(rd(es + '/POST_EXIT.json'))['3_server_log']['sha256'] != SHA(rd(p))))

# 5: within the write window another task adds a line of another purpose whose remark names this purpose
s, es = copy('remark', 't_stop2')
r = json.loads(rd(es + '/RUN.json'))
S.RUN_ROOT, S.CONFIG_SHA256, S.MODE = r['run_root'], r['config_sha256'], r['mode']
log, real = OUT + '/remark/LOG.md', S.put
w(log, b'# made-up log\n')


def put(q, add):
    real(q, add)
    real(q, (json.dumps({'kind': 'start', 'purpose': 'other', 'remark': 'see ' + S.PURPOSE}) + '\n').encode())


S.put = put
rc, _ = quiet(S.start, log, '0' * 64, log + '.start')
S.put = real
rc2, t = quiet(S.readback, log, log + '.start')
show('5 remark naming this purpose: start, then readback', (4, 0, True), (rc, rc2, 'READBACK OK' in t))

# 6: a server log that is there but empty, and a stop before the reservation
s, es = copy('empty_log', 't_stop')
assert not os.path.exists(s + '/' + E.LOG_NAME)
w(s + '/' + E.LOG_NAME, b'')
for f in ('POST_EXIT.json', 'FILES.txt', 'SERVER_LOG_LINES.txt'):
    os.rename(es + '/' + f, es + '/FIRST_' + f)
E.post(es, s, 3)
rc, t = quiet(E.check, es)
show('6 empty server log: openings, check', (0, 5, ['SERVER_LOG_LINES.txt']), (json.loads(rd(es + '/POST_EXIT.json'))['label_openings'], rc, [y.split(None, 1)[1] for y in t.split('\n') if y.startswith('MISSING')]))

print('TRY_POINTS %d cases, %d different from what the review says' % (n, bad))
