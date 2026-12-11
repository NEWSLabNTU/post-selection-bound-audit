"""CL548 section 3: the workflow's conclusions that the stop report uses, re-derived from the package's own bytes.
Local only (WSL, Python 3.10): temporary directories of this script, stubs for the cards, the clock and the disk faults; no server, no signal,
no process named like one of the daemons.  Expected, fixed here for every item: the behaviour named in the item (for a claimed defect: the
defect reproduces; for a control: the normal behaviour).  A DIFF means that the report must not use that claim.
usage: python3 -B checks/s17_rederive_v1.py"""
import builtins
import errno
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time
import types

H = pathlib.Path(__file__).resolve().parent.parent
bad = []
count = [0]


def check(name, ok, seen=''):
    count[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:400]), flush=True)
    if not ok:
        bad.append(name)


def module(rel):
    spec = importlib.util.spec_from_file_location('m%d' % time.monotonic_ns(), str(H / rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Enough(BaseException):
    pass


def full(path='x'):
    return OSError(errno.ENOSPC, 'No space left on device (injected)', str(path))


def daemon(root, loops, prepared=False, runs=None, third=True):
    d = module('remote/formal_daemon_v3_2.py')
    for name, sub in (('W', 'w'), ('OUT', 'out'), ('LOGS', 'logs'), ('LZF', 'lzf')):
        os.makedirs('%s/%s' % (root, sub))
        setattr(d, name, '%s/%s' % (root, sub))
    d.STATE, d.STATUS = d.W + '/daemon_state.json', d.OUT + '/STATUS_CL471.md'
    d.state = {'prepared': prepared, 'runs': runs or {}, 'reported': {}, 'third_started': third, 'peaks': {}}
    d.load_state = lambda: d.state
    d.card_state = lambda: ({'0': 1, '1': 1}, [])
    d.living, d.launched, d.lines, d.after_sleep = set(), [], [], None
    d.alive = lambda rid, info: rid in d.living
    d.launch = lambda s, plan, where: d.launched.append((plan, where)) or True
    d.log = lambda *a: d.lines.append(' '.join(str(x) for x in a))
    n = [0]

    def sleep(seconds):
        n[0] += 1
        if d.after_sleep:
            d.after_sleep(n[0])
        if n[0] >= loops:
            raise Enough

    d.time = types.SimpleNamespace(sleep=sleep, time=time.time, strftime=time.strftime)
    return d


def run(d):
    try:
        d.main()
        return 'returned'
    except Enough:
        return 'loops'
    except OSError as exc:
        return 'died errno=%s' % exc.errno


def info(seed, card, state='running', version=1):
    return {'seed': seed, 'card': card, 'state': state, 'version': version, 'pid': 1, 'started': 'x'}


A, B, C = 'formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261008-v1'

with tempfile.TemporaryDirectory(prefix='cl471-rederive-') as T:
    # D1 the interruption marker
    d = daemon(T + '/d1c', 4, True, {A: info(20261006, 'gpu1')})
    run(d)
    check('D1 control: an interruption is restarted', d.launched and d.launched[0] == ([(20261006, 'gpu1', 2)], 'restart'), d.launched)
    d = daemon(T + '/d1', 4, True, {A: info(20261006, 'gpu1')})
    once = [True]

    def opener(path, *a, **k):
        if once[0] and 'INTERRUPTED_UNUSED' in str(path):
            once[0] = False
            raise full(path)
        return builtins.open(path, *a, **k)

    d.open = opener
    run(d)
    saved = json.load(open(d.STATE))['runs'][A]
    check('D1 one failed marker write: never restarted, no alert',
          not d.launched and saved['state'] == 'interrupted_unused' and not saved.get('restart_pending') and not os.listdir(d.OUT), saved)

    # D2 the error handler
    for tag, broken in (('control: the loop survives a failed save', False), ('a failing log write in the handler ends the daemon', True)):
        d = daemon(T + '/d2%d' % broken, 3)
        calls = [0]

        def log(*a):
            calls[0] += 1
            if broken and calls[0] > 2:
                raise full('log')

        def save(s):
            raise full('state')

        d.log, d.save_state = log, save
        got = run(d)
        check('D2 %s' % tag, got == ('died errno=28' if broken else 'loops'), got)

    # D3 a torn timing line
    for tag, tail in (('control: three finished seeds end the daemon', ''), ('one torn line of a dead run: it never ends', '{"epoch": 1, "bef')):
        dead = 'formal-s20261006-v0'
        runs = {dead: info(20261006, 'gpu1', 'interrupted_unused', 0), A: info(20261006, 'gpu1', 'finished'),
                B: info(20261007, 'mig0', 'finished'), C: info(20261008, 'gpu1', 'finished')}
        d = daemon(T + '/d3%d' % len(tail), 4, True, runs)
        os.makedirs('%s/%s/runs/r' % (d.OUT, dead))
        with open('%s/%s/runs/r/timing_rank0.jsonl' % (d.OUT, dead), 'w') as f:
            f.write(tail)
        got = run(d)
        errors = sum(1 for l in d.lines if l.startswith('loop error'))
        check('D3 %s' % tag, (got, errors) == (('returned', 0) if not tail else ('loops', 4)), (got, errors))

    # D4 idle test
    d = module('remote/formal_daemon_v3_2.py')
    d.subprocess = types.SimpleNamespace(run=lambda args, **k: types.SimpleNamespace(
        returncode=1 if 'compute-apps' in args[1] else 0, stdout='' if 'compute-apps' in args[1] else '0, 1\n1, 1\n', stderr='error'))
    check('D4 a failed compute-apps query reads as idle', d.card_idle('gpu1')[0] is True)

    # D5 the latch
    d = daemon(T + '/d5', 1)

    def nolog(*a):
        raise full('log')

    d.log = nolog
    try:
        d.block(d.state, 'first', 'refused')
        got = 'no error'
    except OSError:
        got = 'raised'
    check('D5 a failing log write leaves the latch unsaved', got == 'raised' and 'blocked' in d.state and not os.path.exists(d.STATE), got)

    # D6 the third seed, which no rehearsal reached: control
    d = daemon(T + '/d6', 8, True, {A: info(20261006, 'gpu1'), B: info(20261007, 'mig0')}, False)
    d.living = {B}
    real = [l for l in open(str(H / 'raw/ddptest/ddpt_single2_s20261006.out'), 'rb').read().decode('utf-8', 'replace').splitlines()
            if l.startswith('{')][-1]

    def finish(rid):
        with open('%s/%s.out' % (d.LOGS, rid), 'w') as f:
            f.write('Epoch 149: 100%|####| 5515/5515\r\n' + real + '\n')

    def launch(s, plan, where):
        d.launched.append((plan, where))
        s['runs'][C] = info(20261008, plan[0][1])
        d.living.add(C)
        finish(C)
        return True

    d.launch = launch
    finish(A)
    finish(B)
    d.after_sleep = lambda n: d.living.discard(B if n == 1 else C)
    got = run(d)
    check('D6 control: a finished seed starts the third on its card; three finished end the daemon',
          got == 'returned' and d.launched == [([(20261008, 'gpu1', 1)], 'third')], (got, d.launched))

    # D7 loss
    check('D7 no loss rows read as finite', module('remote/formal_daemon_v3_2.py').loss_finite([]) is True)

    # D8 a deliberate controlled stop
    d = daemon(T + '/d8', 2, True, {A: info(20261006, 'gpu1')})
    with open('%s/%s.out' % (d.LOGS, A), 'w') as f:
        f.write(json.dumps({'status': 'controlled_stopped', 'exit_code': 12}) + '\n')
    run(d)
    check('D8 a controlled stop is restarted from step 0', [x[1] for x in d.launched] == ['restart'], d.launched)

    # R release
    r = (H / 'remote/release_hold_r2.sh').read_text()
    common = r[:r.index('# ---- end of the common part')]
    for tag, line, want in (('a waiting line three weeks old passes', '2026-11-01T00:00:00+0800 conditions A(lzf sums)=False B(gate1)=True', 0),
                            ('a failed write on /tmp3 passes as waiting', "2026-11-23T02:00:00+0800 loop error OSError(28, 'No space left on device')", 0),
                            ('control: a freeze line does not pass', '2026-11-23T02:00:00+0800 conditions A(lzf sums)=True B(gate1)=True', 1)):
        with open(T + '/daemon.log', 'w') as f:
            f.write(line + '\n')
        p = subprocess.run(['bash', '-c', common + '\nlast_line_waiting "$1"\n', 'x', T + '/daemon.log'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check('R1 release: %s' % tag, p.returncode == want, p.returncode)

    # S the sums
    body = '\n'.join((H / 'remote/repack_daemon.sh').read_text().split('\n')[25:31])
    assert body.lstrip().startswith('n=$(ls') and 'exit 0' in body
    for tag, shim in (('control: sums are written', False), ('a failed hash: "written", exit 0, no sums', True)):
        S = '%s/s%d' % (T, shim)
        os.makedirs(S + '/markers')
        os.makedirs(S + '/bin')
        for i in range(1, 21):
            p = 'train-s02-batch-%04d-wayformer-full' % i
            os.makedirs('%s/lzf/%s' % (S, p))
            for f in ('0.h5', 'file_list.pkl'):
                pathlib.Path('%s/lzf/%s/%s' % (S, p, f)).write_text('x')
            pathlib.Path('%s/markers/%s.ok' % (S, p)).write_text('x')
        if shim:
            f = pathlib.Path(S + '/bin/sha256sum')
            f.write_text('#!/bin/sh\necho "input error (injected)" >&2\nexit 1\n')
            f.chmod(0o755)
        p = subprocess.run(['bash', '-c', 'L="$1/lzf"; RM="$1/markers"\n' + body + '\n', 'x', S],
                           env=dict(os.environ, PATH=S + '/bin:' + os.environ['PATH']), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        has = os.path.exists(S + '/lzf/SHA256SUMS_LZF.txt')
        check('S1 repack daemon, %s' % tag, p.returncode == 0 and b'SHA256SUMS_LZF written' in p.stdout and has != shim, (p.returncode, has))

    # T the temporary directory
    code = r'''import errno, sys, tempfile
OWN = sys.argv[1] + "/"
def hook(event, args):
    if event == "open" and str(args[0]).startswith(("/tmp/", "/var/tmp/", "/usr/tmp/")) and not str(args[0]).startswith(OWN):
        raise OSError(errno.ENOSPC, "injected", str(args[0]))
sys.addaudithook(hook)
print(tempfile.gettempdir())'''
    os.makedirs(T + '/entry')
    os.makedirs(T + '/formal_tmp')
    env = {k: v for k, v in os.environ.items() if k not in ('TMPDIR', 'TEMP', 'TMP')}
    for tag, extra, where in (('root full: the fallback is the working directory', {}, T + '/entry'),
                              ('with TMPDIR: that directory', {'TMPDIR': T + '/formal_tmp'}, T + '/formal_tmp')):
        p = subprocess.run([sys.executable, '-I', '-c', code, T], cwd=T + '/entry', env=dict(env, **extra), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check('T1 %s' % tag, p.stdout.decode().strip() == where, p.stdout.decode().strip())

    # A the local alarm
    a = module('checks/s13_watch_alarm_v2_1.py')
    prods = ['train-s02-batch-%04d-wayformer-full' % i for i in range(1, 21)]

    def row(seq, **over):
        d = dict(daemon=[100], other_daemons=[], state_readable=True, blocked=None, home_avail=10 ** 12, tmp3_avail=4 * 10 ** 12,
                 ok=prods, verified=prods, failed=[], repack=0, sums=True, first1000=[], alerts=[], alert_lines=0, interrupted=[],
                 runs={}, status_lines=0, nonfinite=0, prepared=True, hold=False, identity={'x': '1'}, loop_errors=0, log_present=True,
                 exit_line=False, trainers=0, root_avail=5 * 10 ** 10, last='')
        d.update(over)
        return {'seq': seq, 'epoch': time.time(), 'data': d}

    events = lambda rows: [(s, e) for s, e in a.replay(rows) if e]
    two = {A: 'running', B: 'running'}
    got = events([row(1)] + [row(i) for i in range(2, 145)])
    check('A1 a day of stall after the freeze: no event after the first round', [s for s, _ in got] == [1], got)
    got = events([row(1, runs=two, trainers=2)] + [row(i, runs=two, trainers=2, root_avail=0) for i in range(2, 145)])
    check('A2 hung trainers on a full root disk: no event', [s for s, _ in got] == [1], got)
    got = events([row(1, runs=two, trainers=2), row(2, runs=two, trainers=0), row(3, runs=two, trainers=0)])
    check('A3 trainers gone, daemon hung: no event', [s for s, _ in got] == [1], got)
    got = events([row(1, runs=two), row(2, runs={A: 'finished', B: 'running'})])
    check('A4 a finished seed: no event', [s for s, _ in got] == [1], got)
    got = events([row(1, runs=two), row(2, runs=two, daemon=[200])])
    check('A5 another daemon pid: no event', [s for s, _ in got] == [1], got)
    got = events([row(1)] + [{'seq': i, 'epoch': 1.0, 'error': 'timeout'} for i in range(2, 30)])
    check('A6 an unreadable day wakes once', [s for s, e in got if 'unreadable_twice' in e] == [3], got)
    for tag, rows, after in (('A7 a second instance with the same seq hides a blocked', [row(1), row(2, runs=two), row(2, runs=two, blocked='first')], 2),
                             ('A8 an --after beyond the log hides everything', [row(1), row(2, blocked='first')], 50)):
        with open('%s/a%d.log' % (T, after), 'w') as f:
            f.write(''.join('ROUND %s\n' % json.dumps(r) for r in rows))
        p = subprocess.run([sys.executable, '-B', str(H / 'checks/s13_watch_alarm_v2_1.py'), '--log', '%s/a%d.log' % (T, after),
                            '--pid-file', '%s/a%d.pid' % (T, after), '--after', str(after), '--until-idle'], stdout=subprocess.PIPE)
        check(tag, p.returncode == 0 and b'NO_EVENT' in p.stdout, p.stdout.decode()[-120:])
    text = (H / 'checks/s11_local_processes_v2.py').read_text()
    check('A9 the local check reads no watcher round', 'ROUND' not in text and 'watch_v5' not in text.split('"""', 2)[2], '')

print('REDERIVE items=%d differences=%d %s' % (count[0], len(bad), bad))
sys.exit(1 if bad else 0)
