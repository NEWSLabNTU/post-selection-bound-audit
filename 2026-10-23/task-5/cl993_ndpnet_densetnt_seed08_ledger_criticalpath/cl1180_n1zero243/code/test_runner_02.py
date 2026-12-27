"""CL1180 stand-in tests of runner.py on 243: the real runner with a stand-in forward, check, total, card query and other starter. CPU, seconds, no model, no ledger, no labels. Writes only under the new folder given.
Usage: python -B test_runner.py <folder, new> <runner.py>      exit 0 every case as required"""
import hashlib, json, os, shutil, signal, subprocess, sys, time
from pathlib import Path
T, RUNNER = Path(sys.argv[1]), Path(sys.argv[2]); T.mkdir(parents=True); PY = sys.executable; out = []
FWD = '''import json, sys, time, sqlite3, os
from pathlib import Path
a = sys.argv; g = lambda k: a[a.index(k) + 1]; o = Path(g('--output')); J = o.parent.parent; o.mkdir(); s = json.loads((J / 'standin.json').read_text()); n = Path(g('--windows')).stem; seed = g('--seed'); (J / f'seen_{o.name}').write_text(os.environ['CUDA_VISIBLE_DEVICES'])
k = len(list(J.glob(f'seen_*_{seed}_{n}_*')))
if s.get('oom') == f'{seed}_{n}' and k == 1: print('torch.OutOfMemoryError: CUDA out of memory.'); sys.exit(1)
if s.get('fail') == f'{seed}_{n}' and k <= s['fail_times']: print('Error'); sys.exit(1)
w = Path(g('--windows')).read_text().split(); f = (o / 'timing.jsonl').open('x')
for x in w:
    m = max(1, len([p for p in (J / 'runs').glob('*.log') if not (J / 'runs' / (p.stem + '.FWD_OK')).exists() and (p.parent / p.stem).exists()])); d = s['window_s'] * m / s['speed'][str(min(m, 3))]; time.sleep(d)
    f.write(json.dumps(dict(window_id=x, arm='N1_0', wall=d)) + '\\n' + json.dumps(dict(window_id=x, arm='window_setup', setup=0.0, time=time.time())) + '\\n'); f.flush()
print('N0_RESULT')'''
CHECK = '''import json, sys, time
from pathlib import Path
J = Path(sys.argv[4]).parent.parent; s = json.loads((J / 'standin.json').read_text()); time.sleep(s.get('check_s', 0)); n = Path(sys.argv[3]).stem; hit = s.get('hit') == f'{sys.argv[2]}_{n}'
Path(sys.argv[5]).write_text(json.dumps(dict(gate=dict(over_1e3_rows=int(hit), top_differs_rows=0)))); Path(sys.argv[6]).write_text('x'); print('CHECK_ZERO standin'); sys.exit(2 if s.get('check_bad') == f'{sys.argv[2]}_{n}' else 0)'''
TOTAL = '''import sys
open(sys.argv[4], 'x').write('{}'); print('TOTAL_ZERO standin')'''
SMI = '''#!/bin/sh
case "$*" in *memory.free*) cat "@/free" ;; *) : ;; esac'''
GOOD = dict(exit=0, reading=dict(rows=5858, over_1e3_windows=0, top_differs_windows=0, max_abs_xy_m=2e-5))


def case(name, standin=None, repeat='2026 JOB_START pid 1\n2026 JOB_END rc=0 ALL_END\n', reading=None, free='30000', **cfg):
    J = T / name; (J / 'code').mkdir(parents=True); (J / 'shards').mkdir(); shutil.copy(RUNNER, J / 'code/runner.py'); W = [f'{i:016x}' for i in range(24)]
    for f, t in (('n0_ledger_r5.py', FWD), ('check_zero.py', CHECK), ('total_zero.py', TOTAL)): (J / 'code' / f).write_text(t)
    for i in range(6): (J / f'shards/s{i:02d}.txt').write_text('\n'.join(W[4 * i:4 * i + 4]) + '\n')
    (J / 'shards/SHARDS.json').write_text(json.dumps(dict(shards=[dict(name=f's{i:02d}') for i in range(6)]))); (J / 'shards/COST.json').write_text(json.dumps({w: [10, 0.1] for w in W}))
    (J / 'smi').write_text(SMI.replace('@', str(J))); (J / 'smi').chmod(0o755); (J / 'free').write_text(free); (J / 'repeat.log').write_text(repeat); (J / 'r.json').write_text(json.dumps(reading or GOOD))
    (J / 'standin.json').write_text(json.dumps(dict(dict(window_s=0.15, speed={'1': 1.0, '2': 1.6, '3': 1.5}), **(standin or {}))))
    c = dict(job=str(J), product='N1', model='ndpnet', gpu='GPU-x', smi=str(J / 'smi'), python=PY, inputs='x', device='cpu', env={}, need_mib=8000, space=1, space_path=str(T), repeat_log=str(J / 'repeat.log'), repeat_checks=[str(J / 'r.json')], other_starter='start60_standin_' + name, trial=[1, 2, 3], trial_minutes=0.03, gain=1.05, poll_s=0.1, limit_s=60, oom_pause_s=0.5, order=[6, 7], seeds={'6': dict(weight='w6'), '7': dict(weight='w7')}); c.update(cfg)
    (J / 'config.json').write_text(json.dumps(c)); (J / 'SUMS').write_text(''.join(f'{hashlib.sha256((J / f).read_bytes()).hexdigest()}  {f}\n' for f in ('code/runner.py', 'code/n0_ledger_r5.py', 'shards/SHARDS.json'))); return J


def start(J): return subprocess.Popen([PY, '-B', str(J / 'code/runner.py'), str(J / 'config.json')], stdout=(J / 'job.log').open('a'), stderr=subprocess.STDOUT)
def text(J): return (J / 'job.log').read_text()
def until(J, word, t=40):
    e = time.time() + t
    while time.time() < e:
        if word in text(J): return True
        time.sleep(0.05)
    return False
def finish(J, p, t=90):
    try: return p.wait(t)
    except subprocess.TimeoutExpired: p.kill(); return 'no end'
def ok(name, good, what=''): out.append(good); print('PASS' if good else 'FAIL', name, what, flush=True)
stamp = lambda line: time.mktime(time.strptime(line[:19], '%Y-%m-%dT%H:%M:%S')); count = lambda J, w: sum(w in x for x in text(J).splitlines())
done = lambda J: len(list((J / 'done').glob('*')))

J = case('full', dict(window_s=0.4)); rc = finish(J, start(J)); r = json.loads((J / 'RATES_N1.json').read_text()); wanted = [x for x in text(J).splitlines() if ' RATE 3 ' in x]
ok('full run: rc 0, 12 shards checked, two seed totals, every forward on the named card', rc == 0 and done(J) == 12 and count(J, ' SEED_DONE ') == 2 and {p.read_text() for p in J.glob('seen_*')} == {'GPU-x'}, f'rc {rc} done {done(J)}')
ok('1, 2 and 3 processes measured, the fastest one kept (two)', set(r) == {'1', '2', '3'} and bool(wanted) and wanted[0].endswith('now wanted 2') and r['2'] > 1.05 * r['1'] and r['3'] < 1.05 * r['2'], str(r))
ok('measured work per second is the true one within 25 %', set(r) == {'1', '2', '3'} and all(abs(r[k] / (v / 0.4) - 1) < 0.25 for k, v in (('1', 1.0), ('2', 1.6), ('3', 1.5))), str(r))
before = text(J); rc = finish(J, start(J)); ok('started again after the end: rc 0, no forward', rc == 0 and 'SHARD_START' not in text(J)[len(before):], f'rc {rc}')
J = case('more_is_not_faster', dict(window_s=0.4, speed={'1': 1.0, '2': 1.0, '3': 1.0})); rc = finish(J, start(J)); w = [x for x in text(J).splitlines() if ' RATE 3 ' in x]; ok('no gain from more processes: one is kept', rc == 0 and w and w[0].endswith('now wanted 1'), w[0][-60:] if w else '')
J = case('repeat_running', repeat='2026 JOB_START pid 1\n2026 RUN_START x\n'); p = start(J); time.sleep(1.5); a = 'SHARD_START' not in text(J) and p.poll() is None; (J / 'repeat.log').open('a').write('2026 JOB_END rc=0 ALL_END\n'); b = until(J, 'SHARD_START'); ok('repeat still running: waits, then starts by itself', a and b and finish(J, p) == 0)
J = case('repeat_93', repeat='2026 JOB_START pid 1\n2026 JOB_END rc=93 card memory short for 120 readings\n'); p = start(J); time.sleep(1.5); a = 'SHARD_START' not in text(J) and p.poll() is None; (J / 'repeat.log').open('a').write('2026 JOB_START pid 2\n'); time.sleep(0.5); a = a and p.poll() is None; (J / 'repeat.log').open('a').write('2026 JOB_END rc=0 ALL_END\n'); ok('repeat stopped with 93: waits for its second start', a and finish(J, p) == 0)
J = case('repeat_bad_end', repeat='2026 JOB_START pid 1\n2026 JOB_END rc=2 source digests\n'); rc = finish(J, start(J)); ok('repeat ended otherwise: 30, nothing started', rc == 30 and 'SHARD_START' not in text(J), f'rc {rc}')
J = case('repeat_later_rc', repeat='2026 JOB_START pid 1\n2026 JOB_END rc=0 ALL_END\n2026 JOB_START pid 2\n'); p = start(J); time.sleep(1); ok('an old end line before a newer start line does not count', p.poll() is None and 'SHARD_START' not in text(J)); (J / 'YIELD').write_text('x'); finish(J, p)
for name, ch in (('moved', dict(over_1e3_windows=1, max_abs_xy_m=2e-3)), ('first_choice', dict(top_differs_windows=1)), ('rows', dict(rows=5857))):
    J = case('reading_' + name, reading=dict(exit=0, reading=dict(GOOD['reading'], **ch))); rc = finish(J, start(J)); ok(f'readings of the repeat, {name}: 31, nothing started', rc == 31 and 'SHARD_START' not in text(J), f'rc {rc}')
J = case('no_reading', repeat_checks=['/nonexistent.json']); rc = finish(J, start(J)); ok('a reading file is missing: 31', rc == 31, f'rc {rc}')
J = case('starter'); s = subprocess.Popen([PY, '-c', 'import time; time.sleep(600)', 'start60_standin_starter']); p = start(J); time.sleep(1.5); a = 'SHARD_START' not in text(J) and p.poll() is None; s.terminate(); s.wait(); ok('the other starter is alive: waits, starts after it left', a and finish(J, p) == 0)
J = case('yield_first'); (J / 'YIELD').write_text('x'); rc = finish(J, start(J)); ok('YIELD file before the start: 91, nothing started', rc == 91 and 'SHARD_START' not in text(J), f'rc {rc}')
J = case('yield_later', dict(check_s=0.3)); p = start(J); until(J, ' SHARD_CHECK '); (J / 'YIELD').write_text('x'); rc = finish(J, p); t = text(J); n = count(J, ' SHARD_START '); d = done(J); ok('YIELD during the run: forwards at work are finished and checked, 91', rc == 91 and d == n == count(J, ' rc=0 ') // 2 and d < 12, f'rc {rc} started {n} done {d}')
(J / 'YIELD').rename(J / 'YIELD_ended_1'); rc = finish(J, start(J)); ok('started again after YIELD: the rest, none twice', rc == 0 and done(J) == 12 and count(J, ' SHARD_START ') == 12, f'rc {rc} starts {count(J, " SHARD_START ")}')
J = case('slow_check', dict(check_s=4), trial=[1]); p = start(J); until(J, 'SHARD_START N1_6_s03'); lines = text(J).splitlines(); e = [stamp(x) for x in lines if ' SHARD_RC ' in x][:3]; b = [stamp(x) for x in lines if ' SHARD_START ' in x][1:4]; ok('slow checks (4 s): the next forward starts within 1 s of the end of the last', len(e) == len(b) == 3 and all(0 <= y - x <= 1 for x, y in zip(e, b)) and count(J, ' SHARD_CHECK ') < 2, str([y - x for x, y in zip(e, b)])); ok('slow checks: all done at the end', finish(J, p) == 0 and done(J) == 12)
J = case('memory', free='7999'); p = start(J); time.sleep(1.5); a = 'SHARD_START' not in text(J) and ' WAIT card memory' in text(J) and p.poll() is None; (J / 'free').write_text('8000'); b = until(J, 'SHARD_START'); time.sleep(1.5); c = max(int(x.split(' running ')[1].split()[0]) for x in text(J).splitlines() if ' SHARD_START ' in x); (J / 'free').write_text('30000'); ok('7,999 MiB free: waits; 8,000: one process, not two; more: the rest', a and b and c == 1 and finish(J, p) == 0, f'most running at 8000 MiB {c}')
J = case('space', space=10 ** 18); p = start(J); time.sleep(1.5); ok('free space under the line: waits', 'SHARD_START' not in text(J) and ' WAIT free space' in text(J) and p.poll() is None); (J / 'YIELD').write_text('x'); finish(J, p)
J = case('oom', dict(oom='6_s01')); rc = finish(J, start(J)); ok('card memory ran out once: the shard is run again, rc 0', rc == 0 and done(J) == 12 and count(J, ' CARD_MEMORY_RAN_OUT ') == 1 and count(J, ' SHARD_START N1_6_s01') == 2, f'rc {rc}')
J = case('fail_once', dict(fail='6_s01', fail_times=1)); rc = finish(J, start(J)); ok('a forward fails once: run again, rc 0', rc == 0 and done(J) == 12, f'rc {rc}')
J = case('fail_twice', dict(fail='6_s01', fail_times=9)); rc = finish(J, start(J)); ok('a forward fails twice: 41', rc == 41 and count(J, ' SHARD_START N1_6_s01') == 2, f'rc {rc}')
J = case('bad_check', dict(check_bad='6_s01'), trial=[1]); rc = finish(J, start(J)); ok('a check ends with 2: 40, no done mark for it', rc == 40 and not (J / 'done/N1_6_s01').exists() and done(J) < 12, f'rc {rc} done {done(J)}')
J = case('gate_hit', dict(hit='6_s01')); rc = finish(J, start(J)); ok('a reading over the limit: logged, the job goes on', rc == 0 and done(J) == 12 and count(J, ' GATE_R_HIT ') == 1, f'rc {rc}')
J = case('digest'); (J / 'code/n0_ledger_r5.py').open('a').write('\n'); rc = finish(J, start(J)); ok('a file differs from SUMS: 25', rc == 25 and 'SHARD_START' not in text(J), f'rc {rc}')
J = case('two_runners', repeat='2026 JOB_START pid 1\n'); p = start(J); until(J, 'WAIT'); rc = finish(J, start(J)); ok('a second runner: 26, the first goes on', rc == 26 and p.poll() is None, f'rc {rc}'); (J / 'YIELD').write_text('x'); finish(J, p)
J = case('killed', dict(check_s=1.5), trial=[1]); p = start(J); until(J, 'SHARD_START N1_6_s01'); p.send_signal(signal.SIGKILL); p.wait(); rc = finish(J, start(J)); a = rc == 27; time.sleep(3); rc2 = finish(J, start(J)); ok('runner killed: 27 while its forward is alive; then the finished shard is only checked', a and rc2 == 0 and done(J) == 12 and count(J, ' SHARD_START N1_6_s00') == 1, f'rc {rc} {rc2}')
J = case('check_mode'); r = subprocess.run([PY, '-B', str(J / 'code/runner.py'), str(J / 'config.json'), 'check'], capture_output=True, text=True); ok('mode check: prints, starts nothing, writes nothing', r.returncode == 0 and r.stdout.count('CONDITION') == 8 and not (J / 'runs').exists())
print('cases', len(out), 'failed', out.count(False), 'RESULT', 'PASS' if all(out) else 'FAIL', 'runner', hashlib.sha256(RUNNER.read_bytes()).hexdigest()); sys.exit(0 if all(out) else 1)
