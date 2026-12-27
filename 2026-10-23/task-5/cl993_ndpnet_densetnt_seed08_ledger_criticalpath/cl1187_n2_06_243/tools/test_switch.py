"""Stand-in tests of switch_n2_06.sh on 243: the real runner.py (digest checked by the caller) with stand-in forwards, checks, totals and card query; tmux sessions cl1187t_<case>. CPU, no model, no ledger, no labels. Writes only under the new folder given.
Usage: python -B test_switch.py <new folder> <runner.py> <switch_n2_06.sh> <again243_n1_02.sh> <config_N1_02.json> <config_N2_06.json>      exit 0 every case as required"""
import hashlib, json, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
T, RUNNER, SWITCH, AGAIN, C1, C2 = [Path(a) for a in sys.argv[1:7]]; T.mkdir(parents=True); PY, out, shown = sys.executable, [], []; h = lambda b: hashlib.sha256(b).hexdigest(); A, B = 20261006, 20261007
FWD = '''import json, sys, time
from pathlib import Path
a = sys.argv; g = lambda k: a[a.index(k) + 1]; J = Path('@'); o = Path(g('--output')); o.mkdir(); s = json.loads((J / 'standin.json').read_text()); n = Path(g('--windows')).stem; p = g('--arms')[:2]; t0 = time.time()
assert '--keep-tail' in a and g('--checkpoint') == 'w' + g('--seed') and g('--inputs') == 'inp'
with (o / 'timing.jsonl').open('x') as f:
    for x in Path(g('--windows')).read_text().split(): time.sleep(s['window_s']); f.write(json.dumps(dict(window_id=x, arm='N1_0', wall=s['window_s'])) + '\\n' + json.dumps(dict(window_id=x, arm='window_setup', setup=0.0, time=time.time())) + '\\n'); f.flush()
with (J / 'live.txt').open('a') as f: f.write(f"{p} {g('--seed')} {n} {t0} {time.time()}\\n")
bad = s.get('fail') == f"{p}_{g('--seed')}_{n}"; print('Error' if bad else 'N0_RESULT'); sys.exit(bool(bad))'''
CHECK = '''import json, sys
from pathlib import Path
J = Path('@'); s = json.loads((J / 'standin.json').read_text()); p = json.loads(Path(sys.argv[1]).read_text())['product']; hit = int(s.get('hit') == f'{p}_{sys.argv[2]}_{Path(sys.argv[3]).stem}')
Path(sys.argv[5]).write_text(json.dumps(dict(rows=1, gate=dict(over_1e3_rows=hit, over_1e4_rows=hit, over_1e3_rows_first30=hit, top_differs_rows=0, failing_windows=hit, max_m=0.0), exit=0), indent=1)); Path(sys.argv[6]).write_text('x'); print('CHECK_ZERO standin')'''
TOTAL = '''import json, sys
from pathlib import Path
s = json.loads((Path('@') / 'standin.json').read_text()); open(sys.argv[4], 'x').write(json.dumps(dict(seed=sys.argv[3], bad=[], exit=s.get('total_exit', 0)), indent=1)); print('TOTAL_ZERO standin')'''


def case(name, standin=None, free='30000', spoil=False):
    J = T / name; W = J / 'switch_n2_06'; S = f'cl1187t_{name}'; W.mkdir(parents=True); [(J / d).mkdir() for d in ('code', 'shards', 'lists')]; shutil.copy(RUNNER, J / 'code/runner.py'); w = [f'{i:016x}' for i in range(24)]
    for f, t in (('n0_ledger_r5.py', FWD), ('check_zero.py', CHECK), ('total_zero.py', TOTAL)): (J / 'code' / f).write_text(t.replace('@', str(J)))
    for i in range(6): (J / f'shards/s{i:02d}.txt').write_text('\n'.join(w[4 * i:4 * i + 4]) + '\n')
    (J / 'shards/SHARDS.json').write_text(json.dumps(dict(shards=[dict(name=f's{i:02d}') for i in range(6)]))); (J / 'shards/COST.json').write_text(json.dumps({x: [10, 0.1] for x in w})); (J / 'lists/card_two.txt').write_text('\n'.join(w[:2]) + '\n')
    (J / 'smi').write_text(f'#!/bin/sh\ncase "$*" in *memory.free*) cat "{J}/free" ;; *) : ;; esac\n'); (J / 'smi').chmod(0o755); (J / 'free').write_text(free + '\n'); (J / 'repeat.log').write_text('2026 JOB_START pid 1\n2026 JOB_END rc=0 ALL_END\n'); (J / 'r.json').write_text(json.dumps(dict(exit=0, reading=dict(rows=5858, over_1e3_windows=0, top_differs_windows=0, max_abs_xy_m=2e-5)))); (J / 'standin.json').write_text(json.dumps(dict(dict(window_s=0.3), **(standin or {}))))
    for src, dst in ((C1, J / 'code/config_N1_02.json'), (C2, W / 'config_N2_06.json')):  # the real configurations; only places, times and the two stand-in seeds change
        c = json.loads(src.read_text()); c.update(job=str(J), smi=str(J / 'smi'), python=PY, inputs='inp', device='cpu', space=1, space_path=str(T), repeat_log=str(J / 'repeat.log'), repeat_checks=[str(J / 'r.json')], trial_minutes=0.02, poll_s=0.1, limit_s=60, oom_pause_s=0.5, trial=[2], other_starter='none_' + name); c['order'] = [s for s in c['order'] if s != 20261008]; c['seeds'] = {s: dict(c['seeds'][s], weight='w' + s) for s in (str(A), str(B))}; dst.write_text(json.dumps(c, indent=1) + '\n')
    a = b = SWITCH.read_text()
    for rx, v in ((r'^J=.*$', f'J={J}; PY={PY}; SMI={J}/smi'), (r'N1S=\S+;', f'N1S={S};'), (r'PAUSE=60;', 'PAUSE=0.3;'), (r'\bsleep 5;', 'sleep 0.5;')): b, n = re.subn(rx, lambda m: v, b, flags=re.M); assert n == 1, (rx, n)
    if not shown: shown.append(1); [print('  CHANGED_LINE |', y.strip()[:170]) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
    g = AGAIN.read_text(); d1 = h(C1.read_bytes()); assert g.count(d1) == 1 and g.count('J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243;') == 1; g = g.replace('J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243;', f'J={J};').replace(d1, h((J / 'code/config_N1_02.json').read_bytes())).replace('cl1180_n1"', f'{S}"').replace('-s cl1180_n1 ', f'-s {S} ').replace('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python', PY).replace('sleep 15', 'sleep 1')
    (W / 'switch_n2_06.sh').write_text(b); (W / 'again243_n1_02.sh').write_text(g); (W / 'SUMS').write_text(''.join(f'{h((W / f).read_bytes())}  {f}\n' for f in ('switch_n2_06.sh', 'config_N2_06.json', 'again243_n1_02.sh'))); (J / 'SUMS').write_text(''.join(f'{h((J / f).read_bytes())}  {f}\n' for f in ('code/runner.py', 'code/n0_ledger_r5.py', 'shards/SHARDS.json')))
    if spoil: (W / 'config_N2_06.json').open('a').write(' ')
    return J, S


def n1(J, S): subprocess.run(['tmux', 'new-session', '-d', '-s', S, f'{PY} -B {J}/code/runner.py {J}/code/config_N1_02.json >> {J}/job_N1.log 2>&1'], check=True)
def switch(J): f = (J / f'switch_{len(list(J.glob("switch_*.txt")))}.txt').open('w'); return subprocess.Popen(['bash', str(J / 'switch_n2_06/switch_n2_06.sh')], stdout=f, stderr=subprocess.STDOUT)
text = lambda J: ''.join(p.read_text() for p in sorted(J.glob('switch_*.txt'))); read = lambda p: p.read_text() if p.exists() else ''; alive = lambda S: subprocess.run(['tmux', 'has-session', '-t', '=' + S], capture_output=True).returncode == 0


def until(f, t=90):
    e = time.time() + t
    while time.time() < e:
        if f(): return True
        time.sleep(0.05)
    return False


def rest(J, S): until(lambda: not alive(S)); return len(list((J / 'done').glob('N1_*'))), len(list((J / 'done').glob('N2_*')))
def live(J): return [x.split() for x in read(J / 'live.txt').splitlines()]
def apart(J): L = [(x[0], float(x[3]), float(x[4])) for x in live(J)]; return not any(a[0] != b[0] and a[1] < b[2] and b[1] < a[2] for a in L for b in L)
def ok(name, want, got): out.append(want == got); print('PASS' if want == got else 'FAIL', name, '| observed', str(got)[:300], '| expected', str(want)[:300], flush=True)
last = lambda J: (re.findall(r'SWITCH_END rc=(\d+)', text(J)) or ['none'])[-1]


def good():
    J, S = case('good'); n1(J, S); p = switch(J); until(lambda: 'YIELD_WRITTEN' in text(J)); y = read(J / 'YIELD'); part = len(list((J / 'done').glob(f'N1_{B}*'))); rc = p.wait(120); up = alive(S); d = rest(J, S); runs = [tuple(x[:3]) for x in live(J) if x[2] != 'card_two']
    ok('S1 changes over by itself after the whole seed and back again', (0, True, (12, 6), '0'), (rc, up, d, last(J))); ok('S1 asked for the card only after seed 06 was whole', (True, True), (y.startswith('cl1187_switch '), part < 6)); ok('S2 the two jobs never compute at the same time, no shard twice', (True, 18), (apart(J), len(set(runs)) if len(set(runs)) == len(runs) else -1)); ok('S5 two windows come first', 1, sum(x[0] == 'N2' and x[2] == 'card_two' for x in live(J))); ok('S3 the file of the switch is renamed, none is left', (False, 1), ((J / 'YIELD').exists(), len(list(J.glob('YIELD_ended_switch_*')))))
    n = len(live(J)); p = switch(J); rc = p.wait(60); d = rest(J, S); ok('S3 started once more after the end: nothing is computed again', (0, n, (12, 6)), (rc, len(live(J)), d))


def strangers():
    J, S = case('before'); n1(J, S); p = switch(J); until(lambda: len(list((J / 'done').glob('N1_*'))) >= 2); (J / 'YIELD').write_text('somebody\n'); time.sleep(6); a = p.poll() is None and not alive(S); (J / 'YIELD').rename(J / 'YIELD_x'); n1(J, S); rc = p.wait(120); d = rest(J, S); ok('S4 the card is given away during N1: the switch waits, goes on later', (True, 0, (12, 6)), (a, rc, d))
    J, S = case('closing', dict(window_s=0.8)); n1(J, S); p = switch(J); until(lambda: 'YIELD_WRITTEN' in text(J)); (J / 'YIELD').write_text('somebody\n'); rc = p.wait(120); ok('S4 somebody writes YIELD while N1 ends: 91, N2 not started, file left', (91, False, 'somebody\n', 0), (rc, alive(S), read(J / 'YIELD'), sum(x[0] == 'N2' for x in live(J))))
    J, S = case('during'); n1(J, S); p = switch(J); until(lambda: len(list((J / 'done').glob('N2_*'))) >= 2); (J / 'YIELD').write_text('somebody\n'); rc = p.wait(120); k = len(list((J / 'done').glob('N2_*'))); ok('S4 YIELD during N2: 91, N1 not started, file left', (91, False, 'somebody\n', True), (rc, alive(S), read(J / 'YIELD'), 2 <= k < 6)); p = switch(J); rc = p.wait(60); ok('S4 while that file is there a new start does nothing', (91, False), (rc, alive(S))); (J / 'YIELD').rename(J / 'YIELD_x'); p = switch(J); rc = p.wait(120); d = rest(J, S); ok('S4 goes on where it stood', (0, (12, 6), 1), (rc, d, sum(x[0] == 'N2' and x[2] == 'card_two' for x in live(J))))


def wrongs():
    J, S = case('digest', spoil=True); n1(J, S); p = switch(J); rc = p.wait(60); rest(J, S); ok('S6 a configuration with one more space: 25', (25, False), (rc, (J / 'job_N2_06.log').exists()))
    J, S = case('total', dict(total_exit=2)); n1(J, S); p = switch(J); rc = p.wait(120); rest(J, S); ok('S1 the total of N1 does not end 0: 52, N2 not started', (52, False), (rc, (J / 'job_N2_06.log').exists()))
    J, S = case('n1_fails', dict(fail=f'N1_{B}_s00')); n1(J, S); until(lambda: not alive(S)); p = switch(J); rc = p.wait(120); ok('S2 N1 ended with 41: 54, N2 not started', (54, False), (rc, (J / 'job_N2_06.log').exists()))
    J, S = case('over', dict(hit=f'N2_{A}_card_two')); n1(J, S); p = switch(J); rc = p.wait(120); up = alive(S); d = rest(J, S); ok('S5 one row over the limit in the two windows: 60, N1 goes on', (60, True, (12, 0), False), (rc, up, d, (J / 'job_N2_06.log').exists()))
    J, S = case('n2_fails', dict(fail=f'N2_{A}_s02')); n1(J, S); p = switch(J); rc = p.wait(120); up = alive(S); d = rest(J, S); ok('S3 N2 ends with 41: passed on, N1 goes on', (41, True, 12), (rc, up, d[0]))
    J, S = case('hit', dict(hit=f'N2_{A}_s03')); n1(J, S); p = switch(J); rc = p.wait(120); d = rest(J, S); ok('a reading over the limit in a shard: logged, N2 goes on', (0, (12, 6), 1), (rc, d, read(J / 'job_N2_06.log').count(' GATE_R_HIT ')))


def memory():
    J, S = case('memory'); n1(J, S); p = switch(J); until(lambda: 'YIELD_WRITTEN' in text(J)); (J / 'free').write_text('7999\n'); a = until(lambda: ' WAIT_CARD free 7999 ' in text(J)); time.sleep(2); b = sum(x[0] == 'N2' for x in live(J)); (J / 'free').write_text('30000\n'); rc = p.wait(120); d = rest(J, S); ok('S5 7,999 MiB free: waits; then goes on', (True, 0, 0, (12, 6)), (a, b, rc, d))


with ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(t) for t in (good, strangers, wrongs, memory)]]
print('cases', len(out), 'failed', out.count(False), 'RESULT', 'PASS' if all(out) else 'FAIL', 'switch', h(SWITCH.read_bytes()), 'runner', h(RUNNER.read_bytes())[:16]); sys.exit(0 if all(out) else 1)
