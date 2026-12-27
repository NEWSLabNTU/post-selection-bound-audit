"""The PC side on a made-up log (the real shared log is not opened).  usage: test_log_s06.py first | second FETCHED | third FETCHED
first: start line L1.  second: L1 closed with the server's report "not started", then start line L2.  third: L2 closed with the report of the whole run."""
import hashlib
import json
import os
import subprocess
import sys

D = 'records/log_s06'
os.makedirs(D, exist_ok=True)
P = lambda n: os.path.join(D, n)  # noqa: E731
R = hashlib.sha256(open('stage/NOT_A_RULING.txt', 'rb').read()).hexdigest()
LOG, n, bad = P('REH_LOG.md'), 0, 0


def note(name, want, got, more=''):
    global n, bad
    n, bad = n + 1, bad + (want != got)
    print('%s | expected %s | observed %s | %s%s' % (name, want, got, 'OK' if want == got else 'DIFFERENT', more))


def run(name, *a, rc=0, want=''):
    r = subprocess.run([sys.executable, '-B', 'stage/shared_log_rehearsal.py', *a], capture_output=True, encoding='utf-8')
    t = r.stdout + r.stderr
    note(name, 'rc %d, text %r' % (rc, want), 'rc %s, text %r' % (r.returncode, want if want in t else t[-400:]), '\n   ' + t.strip().replace('\n', '\n   '))


def rec(x):
    return json.load(open(P(x), encoding='utf-8'))


def size():
    return os.path.getsize(LOG)


w = sys.argv[1]
G = (lambda x: os.path.join(sys.argv[2], x)) if len(sys.argv) > 2 else None
if w == 'first':
    open(LOG, 'xb').write(b'# made-up access log\n')
    run('start L1', 'start', LOG, R, P('L1.json'), want='\nWRITTEN')
    run('read back L1', 'readback', LOG, P('L1.json'), want='READBACK OK start')
    open(P('L1.txt'), 'x').write(rec('L1.json')['line_sha256'])
elif w == 'second':
    l1, b = rec('L1.json')['line_sha256'], size()
    for x, why in (('NS_race2.json', 'the report is of another run'), ('NS_pid_taken.json', 'the report is of another run')):
        run('refused: ' + x, 'end', LOG, l1, P('x.json'), '--not-started', G(x), 'x', rc=3, want=why)
    j = json.load(open(G('NS_process_and_exit_only.json'), encoding='utf-8'))
    j['run'] = json.load(open(G('NOT_STARTED_L1.json'), encoding='utf-8'))['run']
    json.dump(j, open(P('traces_same_run.json'), 'x', encoding='utf-8'), ensure_ascii=False)
    run('R-2 the report with traces, named as this run: no 0', 'end', LOG, l1, P('x.json'), '--not-started', P('traces_same_run.json'), 'x', rc=3, want='does not show that nothing was started')
    note('log unchanged after the refusals', b, size())
    run('L1 closed: not started, 0 openings', 'end', LOG, l1, P('L1_end.json'), '--not-started', G('NOT_STARTED_L1.json'), '门拒绝', want='"label_openings": 0')
    run('keep 2: a new start line', 'start', LOG, R, P('L2.json'), want='\nWRITTEN')
    run('read back L2', 'readback', LOG, P('L2.json'), want='READBACK OK start')
    open(P('L2.txt'), 'x').write(rec('L2.json')['line_sha256'])
elif w == 'third':
    l2 = rec('L2.json')['line_sha256']
    run('the earlier report of L1 does not close L2', 'end', LOG, l2, P('x.json'), '--not-started', G('NOT_STARTED_L1.json'), 'x', rc=3, want='the report is of another run: shared_log_start_line_sha256')
    run('"not started" asked after the run does not close L2', 'end', LOG, l2, P('x.json'), '--not-started', G('NOT_STARTED_L2_after.json'), 'x', rc=3, want='does not show that nothing was started')
    run('L2 closed from the report of the run', 'end', LOG, l2, P('L2_end.json'), G('ev/POST_EXIT.json'), G('RELEASE_2.json'), want='"label_openings": 1')
    run('read back', 'readback', LOG, P('L2_end.json'), want='READBACK OK end')
    d = json.loads(rec('L2_end.json')['line'])
    note('values of the end line', (0, 'complete', 'finish', False), (d['exit_code'], d['outcome'], d['stage'], 'disagreements' in d))
    run('a start after the opening is used', 'start', LOG, R, P('x.json'), rc=3, want='the one opening of this purpose is used')
print('TEST_LOG %s %d checks %s' % (w, n, 'PASS' if not bad else 'FAIL %d' % bad))
