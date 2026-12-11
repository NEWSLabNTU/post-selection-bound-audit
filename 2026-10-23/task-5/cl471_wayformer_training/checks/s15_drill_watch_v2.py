"""CL528 package: drill of watcher v5.1 and alarm v2.1 on this PC (where they will run), on synthetic rounds and with a replaced ssh.
Nothing is sent to 142.  Expectations are fixed here before the first run.
 A  replay: every event the alarm can raise has a positive case; negative cases for the traps of the four R3 gaps and of CL508 3.3.
 B  the process: exit 10 and re-arm with --after, 0 when idle, 11 when stale, 12 on a bad line, an incomplete last line, a pid file in use.
 C  watcher v5.1's loop: a good reading, a failing command, two probe lines, bad JSON, a timeout, a missing program; seq goes on.
Not covered: the real ssh to 142 (the probe is a package script and is not sent before approval); the probe itself runs on real processes in
the chain and count rehearsals."""
import copy
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import time

H = pathlib.Path(__file__).resolve().parent.parent
OUT = H / 'records' / sys.argv[1]
OUT.mkdir()


def module(name, rel):
    spec = importlib.util.spec_from_file_location(name, H / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A = module('alarm', 'checks/s13_watch_alarm_v2_1.py')
V = module('watcher', 'remote/watch_v5_2.py')
LINE = 82000000000
P = ['train-s02-batch-%04d-wayformer-full' % i for i in range(1, 21)]
R1, R2, R3 = 'formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261008-v1'
BASE = dict(daemon=[10], other_daemons=[], repack=1, repack_processes=1, trainers=0, trainer_processes=0, log_present=True, loop_errors=0,
            loop_error_last=None, last='', exit_line=False, alert_lines=0, state_readable=True, prepared=False, blocked=None, runs={},
            interrupted=[], alerts=[], first1000=[], status_lines=0, nonfinite=0, ok=P[:15], failed=[], running=[], hold=True, verified=P[:15],
            sums=False, home_avail=100000000000, tmp3_avail=3900000000000, root_avail=55000000000,
            identity={'task_dir': '2080:1:0:40755', 'new_root': '2080:2:0:40700'})
ERR = 'error'


def d(**kw):
    x = copy.deepcopy(BASE)
    x.update(kw)
    return x


def rows(seq):
    now = time.time()
    return [dict(seq=i + 1, epoch=now, **({'error': 'x'} if x == ERR else {'data': x})) for i, x in enumerate(seq)]


bad, done, shown = [], [0], set()


def case(name, seq, *expect):
    done[0] += 1
    got = [set(e) for _, e in A.replay(rows(seq))]
    want = [set(e.split(',')) if e else set() for e in expect]
    shown.update(*got)
    ok = got == want
    print('%s %-48s | observed %s' % ('OK  ' if ok else 'DIFF', name, [sorted(x) for x in got]))
    if not ok:
        bad.append(name)


low = dict(home_avail=LINE - 1)
finished = dict(daemon=[], exit_line=True, runs={R1: 'finished', R2: 'finished', R3: 'finished'})
started = dict(prepared=True, sums=True, hold=False, repack=0, runs={R1: 'running', R2: 'running'})

case('nothing', [d(), d()], '', '')
case('daemon gone', [d(), d(daemon=[]), d(daemon=[])], '', 'daemon_gone', '')
case('daemon gone twice', [d(), d(daemon=[]), d(), d(daemon=[])], '', 'daemon_gone', '', 'daemon_gone')
case('three finished is not daemon gone', [d(**dict(started, runs=finished['runs'])), d(**dict(started, **finished))],
     'sums_written,frozen,run_started', 'all_three_finished')
case('exit line with two seeds is daemon gone', [d(), d(daemon=[], exit_line=True, runs={R1: 'finished', R2: 'finished'})], '', 'daemon_gone,run_started')
case('three finished after a second version', [d(daemon=[], exit_line=True, runs={R1: 'interrupted_unused', 'formal-s20261006-v2': 'finished', R2: 'finished', R3: 'finished'})],
     'all_three_finished,run_started,second_run_version')
case('a second daemon', [d(), d(daemon=[10, 11])], '', 'other_or_second_daemon')
case('another daemon', [d(), d(other_daemons=[12])], '', 'other_or_second_daemon')
case('state unreadable', [d(), d(state_readable=False)], '', 'state_unreadable')
case('blocked', [d(), d(blocked='first'), d(blocked='first')], '', 'blocked', '')
case('/home zero', [d(**low), d(home_avail=0), d(home_avail=0)], '', 'home_zero', '')
case('/home zero at arming', [d(home_avail=0)], 'home_zero')
case('/home recovered at the line', [d(**low), d(home_avail=LINE)], '', 'home_recovered')
case('/home high at arming is no recovery', [d(home_avail=LINE)], '')
case('/home recovered twice', [d(**low), d(), d(**low), d()], '', 'home_recovered', '', 'home_recovered')
case('19 while low', [d(**low), d(ok=P[:19], **low)], '', 'ok19_while_home_low')
case('19 while high', [d(), d(ok=P[:19])], '', '')
case('18 while low', [d(**low), d(ok=P[:18], **low)], '', '')
edge = A.TMP3_BASE + 5 * A.TMP3_PER_BATCH
case('/tmp3 one under its line', [d(), d(tmp3_avail=edge - 1)], '', 'tmp3_low')
case('/tmp3 at its line', [d(), d(tmp3_avail=edge)], '', '')
case('repack failed', [d(), d(failed=[P[3] + '.FAILED'])], '', 'repack_failed')
case('repack daemon gone', [d(), d(repack=0)], '', 'repack_daemon_not_one')
case('two repack daemons', [d(), d(repack=2)], '', 'repack_daemon_not_one')
case('repack jobs are not second daemons (CL536 2.4)', [d(), d(repack=1, repack_processes=7, running=[P[15] + '.running'])], '', '')
case('repack daemon ends after the sums', [d(sums=True, hold=False), d(sums=True, hold=False, repack=0)], 'sums_written', '')
case('duplicate batch repacked', [d(), d(ok=P[:15] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('duplicate batch transferred', [d(), d(verified=P[:15] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('twenty repacked', [d(), d(ok=P, verified=P)], '', 'twenty_batches_repacked')
case('twenty with a duplicate are not twenty', [d(), d(ok=P[:19] + ['train-s02-batch-0007-wayformer-full-a2'])], '', 'duplicate_batch')
case('both first seeds 1000 steps', [d(), d(first1000=[R1]), d(first1000=[R1, R2])], '', '', 'both_first_seeds_1000_steps')
case('third seed does not count as first', [d(), d(first1000=[R1, R3])], '', '')
case('alert file', [d(), d(alerts=['ALERT_20261006.txt'])], '', 'alert')
case('alert only in the log', [d(), d(alert_lines=1)], '', 'alert')
case('a second alert wakes again', [d(), d(alerts=['a']), d(alerts=['a', 'b'])], '', 'alert', 'alert')
case('interruption', [d(), d(interrupted=[R1])], '', 'interruption')
case('every interruption', [d(), d(interrupted=[R1]), d(interrupted=[R1, R2])], '', 'interruption', 'interruption')
case('first launch', [d(), d(runs={R1: 'running', R2: 'running'})], '', 'run_started')
case('restart is a second version', [d(runs={R1: 'running'}), d(runs={R1: 'interrupted_unused', 'formal-s20261006-v2': 'running'})], 'run_started', 'run_started,second_run_version')
case('a run seen only in the log', [d(), d(runs={R1: 'in_log_only'})], '', 'run_started')
case('status line', [d(), d(status_lines=1), d(status_lines=1)], '', 'status_line', '')
case('loss not finite', [d(status_lines=1), d(status_lines=2, nonfinite=1)], 'status_line', 'status_line,loss_not_finite')
case('sums written', [d(hold=True), d(hold=False, sums=True)], '', 'sums_written')
case('frozen', [d(), d(prepared=True)], '', 'frozen')
case('hold lost', [d(), d(hold=False), d(hold=False)], '', 'hold_absent', '')
case('hold absent at arming', [d(hold=False)], 'hold_absent')
case('identity changed', [d(), d(identity=dict(BASE['identity'], task_dir='2080:9:0:40755'))], '', 'tmp3_identity_changed')
case('log shrank', [d(loop_errors=2), d(loop_errors=1)], 'loop_error', 'daemon_log_shrank')
case('log vanished', [d(), d(log_present=False)], '', 'daemon_log_shrank')
case('gap 1: an error that is no longer the last line', [d(), d(loop_errors=1, last='x conditions A(lzf sums)=False')], '', 'loop_error')
case('errors going on wake once', [d(), d(loop_errors=1), d(loop_errors=4), d(loop_errors=4), d(loop_errors=5)], '', 'loop_error', '', '', 'loop_error')
case('gap 2: one failed reading', [d(), ERR, d()], '', '', '')
case('gap 2: two failed readings', [d(), ERR, ERR, ERR, d(), ERR, ERR], '', '', 'unreadable_twice', '', '', '', 'unreadable_twice')
case('a change across a failed reading', [d(**low), ERR, d()], '', '', 'home_recovered')
case('gap 4: hold and repack together', [d(), d(hold=False, repack=0)], '', 'hold_absent,repack_daemon_not_one')

src = (H / 'checks/s13_watch_alarm_v2_1.py').read_text(encoding='utf-8')
every = set(re.findall(r"\.add\('([a-z0-9_]+)'\)", src))
done[0] += 1
print('%s every event has a positive case | observed %d events, not shown %s' % ('OK  ' if every <= shown else 'DIFF', len(every), sorted(every - shown)))
if not every <= shown:
    bad.append('coverage')


def check(name, ok, seen):
    done[0] += 1
    print('%s %-48s | observed %r' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


def write_log(name, seq, tail=''):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        for r in rows(seq):
            f.write('ROUND %s\n' % json.dumps(r))
        f.write(tail)
    return p


k = [0]


def alarm(log, *args, pid=None):
    k[0] += 1
    pid = pid or OUT / ('alarm_%d.pid' % k[0])
    p = subprocess.run([sys.executable, '-B', str(H / 'checks/s13_watch_alarm_v2_1.py'), '--log', str(log), '--pid-file', str(pid), '--poll', '0.2'] + list(args),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    m = re.search(r'EVENT seq=(\d+) (\S+)', p.stdout.decode())
    return p.returncode, (int(m.group(1)), m.group(2)) if m else None


log = write_log('rounds.log', [d(), d(hold=False), d(hold=False, interrupted=[R1]), d(hold=False, interrupted=[R1])])
check('B wakes at the first event', alarm(log) == (10, (2, 'hold_absent')), k)
got = alarm(log, '--after', '2')
check('B gap 3: re-arm loses no round', got == (10, (3, 'interruption')), got)
got = alarm(log, '--after', '3', '--until-idle')
check('B idle', got == (0, None), got)
got = alarm(log, '--after', '3', '--stale', '1')
check('B stale', got[0] == 11, got)
got = alarm(write_log('bad.log', [d()], 'ROUND {broken\n'))
check('B bad line', got[0] == 12, got)
got = alarm(write_log('incomplete.log', [d()], 'ROUND {"seq": 2, "da'), '--until-idle')
check('B incomplete last line waits', got == (0, None), got)
got = alarm(OUT / 'none.log', '--until-idle')
check('B no log yet', got == (0, None), got)
used = OUT / 'used.pid'
used.write_text('WINPID 1\n', encoding='utf-8')
got = alarm(log, '--until-idle', pid=used)
check('B pid file in use refuses', got[0] not in (0, 10, 11, 12), got)

py = [sys.executable, '-c']
WATCH = [('good', py + ["import sys; sys.stdin.read(); print('PROBE {\"ok\":[1]}')"], 'data', 0),
         ('failing command', py + ["import sys; sys.stdin.read(); sys.stderr.write('no route'); sys.exit(255)"], 'error', 1),
         ('two probe lines', py + ["import sys; sys.stdin.read(); print('PROBE {}'); print('PROBE {}')"], 'error', 1),
         ('bad json', py + ["import sys; sys.stdin.read(); print('PROBE {')"], 'error', 1),
         ('timeout', py + ['import time; time.sleep(20)'], 'error', 1),
         ('missing program', [str(OUT / 'no_such_program.exe')], 'error', 1)]
wlog = OUT / 'watch.log'
V.TIMEOUT = 2
for i, (name, cmd, key, rc) in enumerate(WATCH, 1):
    V.COMMAND = cmd
    t0 = time.monotonic()
    got = V.main(['--log', str(wlog), '--pid-file', str(OUT / ('watch_%d.pid' % i)), '--once'])
    last = json.loads(wlog.read_text(encoding='utf-8').strip().splitlines()[-1][6:])
    check('C ' + name, got == rc and key in last and last['seq'] == i and 'epoch' in last, (got, last.get('seq'), last.get('error', 'data')))
    if name == 'timeout':
        check('C the timeout is a timeout', last.get('error', '').startswith('timeout after') and time.monotonic() - t0 < 5,
              (last.get('error'), round(time.monotonic() - t0, 2)))
check('C LF line endings', b'\r' not in wlog.read_bytes(), 'bytes')
print('WATCH_DRILL items=%d differences=%d %s' % (done[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
