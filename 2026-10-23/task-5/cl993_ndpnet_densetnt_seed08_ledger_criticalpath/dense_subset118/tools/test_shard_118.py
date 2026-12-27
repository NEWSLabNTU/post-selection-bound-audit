"""Known-answer test on 118 of run_shard.py, check_pos.py, same_as_trial.py and total_subset.py: real model on the processor, two windows, seed 06, no labels. Usage: test_shard_118.py <code folder> <new work folder on /> <new folder on the lab drive> <checkpoint> <inputs> <two windows file> <acts dir> <lists folder>"""
import contextlib, hashlib, io, json, os, shutil, sqlite3, subprocess, sys, time
from pathlib import Path
C, W, D, CK, N, TWO, ACTS, LISTS = [Path(a) for a in sys.argv[1:9]]; W.mkdir(); D.mkdir(); (W / 'rec').mkdir(); sys.path.insert(0, str(C)); import check_pos, nas_store, run_shard  # noqa: E402
PY, fails = sys.executable, []; WEIGHT = '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'; TABLE = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'; ARMS = 'N1:0.1,N1b:0.1,N2:0.01,N2:0.1'
def case(n, ok, seen): print('PASS' if ok else 'FAIL', n, str(seen)[:700], flush=True); ok or fails.append(n)
def spec(tag, **k):
    x = dict(entry_dir=str(C), acts_dir=str(ACTS), seed=20261006, checkpoint=str(CK), weight=WEIGHT, inputs=str(N), windows=str(TWO), device='cpu', run=str(W / tag), final=str(D / tag), record=str(W / f'rec/{tag}.json'), entry_limit_s=3600, table=TABLE, baseline='') | k; p = W / f'{tag}.spec.json'; p.write_text(json.dumps(x)); return p
def shard(tag, **k): t = time.time(); p = subprocess.run([PY, '-B', str(C / 'run_shard.py'), str(spec(tag, **k))], capture_output=True, text=True); (W / f'{tag}.log').write_text(p.stdout + p.stderr); return p.returncode, (json.loads((W / f'rec/{tag}.json').read_text()) if (W / f'rec/{tag}.json').exists() else {}), sorted(x.name for x in D.glob(f'{tag}_*')), round(time.time() - t)
ref = W / 'ref'; p = subprocess.run([PY, '-B', str(C / 'n0_ledger_r7.py'), '--model', 'densetnt', '--seed', '20261006', '--checkpoint', str(CK), '--inputs', str(N), '--output', str(ref), '--arms', ARMS, '--windows', str(TWO), '--device', 'cpu'], capture_output=True, text=True); case('0_reference_run_on_the_disk', p.returncode == 0, p.stdout[-400:] + p.stderr[-300:]); files = {a: ref / f'{a}.sqlite' for a in check_pos.ARMS}
want = {a: nas_store.digest(sqlite3.connect(f'file:{f}?mode=ro', uri=True)) for a, f in files.items()}
rc, r, names, s = shard('one'); case('1_shard_in_memory_is_the_run_on_the_disk', rc == 0 and {a: (v['rows_sha256'], v['rows']) for a, v in r['stored'].items()} == want, (rc, s, {a: v['rows'] for a, v in r.get('stored', {}).items()})); case('2_files_on_the_drive_are_those', names == sorted(f'one_{a}.sqlite' for a in want) and all(nas_store.digest(sqlite3.connect(f'file:{D}/one_{a}.sqlite?mode=ro&immutable=1', uri=True)) == want[a] for a in want), names); case('3_nothing_but_empty_files_in_the_run_folder', sum(f.stat().st_size for f in (W / 'one').glob('*.sqlite')) == 0, sorted((f.name, f.stat().st_size) for f in (W / 'one').iterdir() if f.is_file()))
case('4_all_controls_of_the_check_failed_as_required', r['exit'] == 0 and set(r['negatives'].values()) == {'fails as required'}, (len(r['negatives']), r['arms'], r['n2_rows_that_differ_between_amplitudes'])); rc, r2, _, s = shard('two'); case('5_the_same_input_twice_is_bitwise_the_same', rc == 0 and {a: v['rows_sha256'] for a, v in r2['stored'].items()} == {a: v['rows_sha256'] for a, v in r['stored'].items()}, (rc, s))
trial = W / 'TRIAL.json'; trial.write_text(json.dumps(dict(rows_sha256={a: v[0] for a, v in want.items()}))); other = W / 'OTHER.json'; other.write_text(json.dumps(dict(rows_sha256={a: v[0] if a != 'N2_0.1' else '0' * 64 for a, v in want.items()}))); same = lambda t: subprocess.run([PY, '-B', str(C / 'same_as_trial.py'), str(W / 'rec/two.json'), str(t)], capture_output=True, text=True).returncode; case('6_same_as_trial', (same(trial), same(other)) == (0, 6), (same(trial), same(other)))
for n in ('n0_landed_check_r4.py',):
    if (C / n).exists(): p = subprocess.run([PY, '-B', str(C / n), '--model', 'densetnt', '--inputs', str(N), '--windows', str(TWO), '--run', str(ref), '--scratch', str(W / 'scratch_d'), '--out', str(W / 'd.json')], capture_output=True, text=True); case('7_the_registered_check_D_on_the_same_rows', p.returncode == 0 and json.loads((W / 'd.json').read_text())['result'] == 'PASS', p.stdout[-300:] + p.stderr[-300:])
sys.path.insert(0, str(ACTS)); from shared_actions import actions  # noqa: E402
table = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]; wins = TWO.read_text().split(); ex = dict(weight=WEIGHT, entry=hashlib.sha256((C / 'n0_ledger_r7.py').read_bytes()).hexdigest(), table=TABLE)
def changed(arm=None, sql=(), args=(), done=wins, drop=None, seed=20261006, **k):
    con = {a: sqlite3.connect(':memory:') for a in files}
    for a, f in files.items(): sqlite3.connect(f'file:{f}?mode=ro', uri=True).backup(con[a])
    if arm: n = con[arm].execute(sql, args).rowcount; assert n >= 1, (sql, n)
    if drop: con.pop(drop)
    return check_pos.check(con, seed, wins, done, table, N, ACTS / 'scenario_descriptor_set.pb', actions, ex | k)
w, k0, o0, d0 = sqlite3.connect(files['N1_0.1']).execute('SELECT window_id, key, objects, dxy FROM landed LIMIT 1').fetchone(); assert w in wins; import numpy as np  # noqa: E402
v = np.frombuffer(d0, '<f8').copy(); i = int(np.flatnonzero(np.isfinite(v))[0]); v[i] = np.nextafter(v[i], 9.); nan = np.full(360, np.nan).tobytes()
T = [('unchanged', 0, dict()), ('one_row_missing', 2, dict(arm='N1b_0.1', sql='DELETE FROM rows WHERE window_id=? AND key=?', args=(w, 'N1b:0'))), ('one_row_too_many', 2, dict(arm='N2_0.1', sql='INSERT INTO rows SELECT window_id, ?, top_index, xy30, scores FROM rows WHERE window_id=? AND key=?', args=('O:1', w, 'S0'))), ('windows_in_another_order', 2, dict(done=wins[::-1])), ('an_arm_missing', 2, dict(drop='N2_0.01')), ('another_seed', 2, dict(seed=20261007)), ('another_weight', 2, dict(weight='x')), ('another_entry', 2, dict(entry='x')),
     ('stand_in_forward', 2, dict(arm='N1_0.1', sql='UPDATE metadata SET value=? WHERE key=?', args=('"marker"', 'predictor'))), ('wrong_amplitude_named', 2, dict(arm='N1_0.1', sql='UPDATE metadata SET value=? WHERE key=?', args=('0.3', 'amplitude'))), ('one_landed_value_one_float64_step', 3, dict(arm='N1_0.1', sql='UPDATE landed SET dxy=? WHERE window_id=? AND key=?', args=(v.tobytes(), w, k0))), ('another_object_named', 3, dict(arm='N1_0.1', sql='UPDATE landed SET objects=? WHERE window_id=? AND key=?', args=((np.frombuffer(o0, '<i8') + 1).tobytes(), w, k0))), ('a_landed_row_missing', 3, dict(arm='N2_0.1', sql='DELETE FROM landed WHERE window_id=?', args=(w,))),
     ('not_finite', 5, dict(arm='N2_0.01', sql='UPDATE rows SET xy30=? WHERE window_id=? AND key=?', args=(nan, w, 'S0'))), ('another_first_choice', 5, dict(arm='N2_0.01', sql='UPDATE rows SET top_index=(top_index+1)%6 WHERE window_id=? AND key=?', args=(w, 'S0'))), ('all_draws_the_same', 5, dict(arm='N1_0.1', sql='UPDATE rows SET (top_index, xy30, scores)=(SELECT top_index, xy30, scores FROM rows LIMIT 1)'))]
for n, c, q in T: r = changed(**q); case(f'8_{n}', r['exit'] == c, (r['exit'], r['keys_failed'][:1], r['identity_failed'][:2], r['landed_failed'][:1], r['values_failed'], r['reached']))
rc, r, names, s = shard('badweight', weight='x'); case('9_a_check_that_fails_stores_nothing', rc == 2 and names == [] and r['stored'] == {}, (rc, names)); rc, r, names, s = shard('nockpt', checkpoint=str(W / 'none.pt')); case('10_a_failed_forward_is_100', rc == 100 and names == [] and r == {}, (rc, s)); rc, r, names, s = shard('hang', entry_limit_s=2); case('11_the_alarm_ends_a_hanging_forward', rc == -14 and names == [], (rc, s))
real = nas_store.store
def stored(tag, exc, at=1, upto=10 ** 9, full=0):
    """run_shard.main in a process of its own, as in the job. Calls at+1 to upto of nas_store.store raise exc; full: / has no room until so many pauses are over. Returns exit code, files stored, {arm: digest of the local copy}, HOLDING seen."""
    p = os.fork()
    if p == 0:
        n, k, line, rc, b = [0], [0], run_shard.LINE, 99, io.StringIO(); pause = time.sleep
        def st(con, final, **q):
            n[0] += 1
            if at < n[0] <= upto: raise exc
            return real(con, final, **q)
        def sleep(s):
            k[0] += 1; pause(0.05)
            if k[0] >= full: run_shard.LINE = line
        nas_store.store = st
        if full: run_shard.LINE = 10 ** 18; time.sleep = sleep
        try:
            with contextlib.redirect_stdout(b): rc = run_shard.main(spec(tag))
        except BaseException: import traceback; b.write(traceback.format_exc())
        finally: (W / f'{tag}.log').write_text(b.getvalue()); os._exit(rc)
    rc = os.waitstatus_to_exitcode(os.waitpid(p, 0)[1]); r = json.loads((W / f'rec/{tag}.json').read_text()); left = {a: nas_store.digest(sqlite3.connect(q))[0] for a, q in r['rescued'].items()}; return rc, len(r['stored']), left, (W / tag / 'HOLDING').exists()
last3 = {a: want[a][0] for a in list(want)[1:]}; every = {a: v[0] for a, v in want.items()}
g = stored('unequal', nas_store.Unequal('x')); case('12_read_back_unequal_keeps_the_memory_on_the_disk', g == (6, 1, last3, False), (g[0], g[1], sorted(g[2]), g[3])); g = stored('late', TimeoutError('x'), 0); case('13_no_drive_in_time', g == (8, 0, every, False), (g[0], g[1], sorted(g[2]), g[3]))
g = stored('full', nas_store.Unequal('x'), full=3); case('14_no_room_on_the_disk_stays_in_memory_until_there_is', g == (6, 1, last3, True), (g[0], g[1], sorted(g[2]), g[3])); g = stored('back', TimeoutError('x'), 0, 3, full=10 ** 9); case('14b_no_room_and_the_drive_comes_back', g == (0, 4, {}, True) and len(list(D.glob('back_*.sqlite'))) == 4, g)
J = W / 'job'; (J / 'done').mkdir(parents=True); (J / 'r').mkdir(); nl = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in table}; F = D / 'tiny'; F.mkdir()
for k in range(96):
    ws = (LISTS / f't{k:02d}.txt').read_text().split(); d = sum(nl[w][0] * nl[w][1] for w in ws); a = sum(1 + nl[w][0] + nl[w][0] * nl[w][1] for w in ws); st = {}
    for m in check_pos.ARMS: b = f'{k} {m}'.encode(); f = F / f't{k:02d}_{m}.sqlite'; f.write_bytes(b); st[m] = dict(path=str(f), bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), rows_sha256='r')
    rr = dict(seed=20261006, windows=len(ws), exit=0, code=dict(a='1'), spec=dict(weight=WEIGHT, baseline='main118', record=f'r{k}'), stored=st, arms={m: dict(rows=d if m[:3] != 'N2_' else a, landed=d if m[:3] != 'N2_' else len(ws), landed_values=1, distinct_rows=1) for m in check_pos.ARMS}); (J / f'r/{k}.json').write_text(json.dumps(rr)); (J / f'done/20261006_t{k:02d}').write_text(f'2026 {J}/r/{k}.json\n')
tot = lambda n: (lambda p: (p.returncode, json.loads((W / f'{n}.json').read_text()), p.stderr[-200:]))(subprocess.run([PY, '-B', str(C / 'total_subset.py'), str(J), str(LISTS), str(N / 'windows.jsonl'), '20261006', str(W / f'{n}.json')], capture_output=True, text=True))
rc, t, e = tot('tot_good'); case('15_total_of_a_seed', rc == 0 and t['files'] == 384 and t['one_shard_missing'] == t['other_digest'] == 'fails as required', (rc, t['arms'], e)); g = F / 't07_N2_0.1.sqlite'; b = g.read_bytes(); g.write_bytes(b[:-1] + b'x'); rc, t, e = tot('tot_file'); case('16_one_file_differs', rc == 6 and len(t['files_that_differ']) == 1, (rc, t['files_that_differ'])); g.write_bytes(b)
def rec(k, f): p = J / f'r/{k}.json'; old = p.read_text(); x = json.loads(old); f(x); p.write_text(json.dumps(x)); return lambda: p.write_text(old)
for n, f in (('a_row_less', lambda x: x['arms']['N1_0.1'].update(rows=x['arms']['N1_0.1']['rows'] - 1)), ('a_shard_not_0', lambda x: x.update(exit=3)), ('another_baseline', lambda x: x['spec'].update(baseline='reader133')), ('another_seed', lambda x: x.update(seed=20261007)), ('a_window_less', lambda x: x.update(windows=x['windows'] - 1))): undo = rec(9, f); rc, t, e = tot('tot_' + n); undo(); case(f'17_total_{n}', rc == 2, (rc, t['bad']))
print('TEST_SHARD', 'FAIL' if fails else 'PASS', len(fails), *fails); sys.exit(bool(fails))
