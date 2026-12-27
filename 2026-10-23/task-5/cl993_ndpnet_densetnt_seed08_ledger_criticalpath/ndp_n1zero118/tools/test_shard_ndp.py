"""Known-answer test on 118 of run_ndp.py, check_ndp.py and total_ndp.py: real NDPNet weight of seed 07 on the processor, two windows, no labels.
Usage: test_shard_ndp.py <code folder> <new work folder on /> <new folder on the lab drive> <checkpoint> <inputs> <two windows file> <lists folder> <formal_s0 npz> <own S0 sqlite>"""
import contextlib, hashlib, io, json, os, sqlite3, subprocess, sys, time
from pathlib import Path
import numpy as np
C, W, D, CK, N, TWO, LISTS, FORMAL, OWN = [Path(a) for a in sys.argv[1:10]]; W.mkdir(); D.mkdir(); (W / 'rec').mkdir(); sys.path.insert(0, str(C)); import check_ndp, nas_store, run_ndp  # noqa: E402
PY, fails, A = sys.executable, [], 'N1_0'; WEIGHT = '6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e'; TABLE = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'


def case(n, ok, seen): print('PASS' if ok else 'FAIL', n, str(seen)[:700], flush=True); ok or fails.append(n)


def spec(tag, **k):
    x = dict(entry_dir=str(C), seed=20261007, checkpoint=str(CK), weight=WEIGHT, inputs=str(N), windows=str(TWO), device='cpu', run=str(W / tag), final=str(D / tag), record=str(W / f'rec/{tag}.json'), entry_limit_s=3600, table=TABLE, formal=str(FORMAL), own=str(OWN)) | k; p = W / f'{tag}.spec.json'; p.write_text(json.dumps(x)); return p


def shard(tag, **k): t = time.time(); p = subprocess.run([PY, '-B', str(C / 'run_ndp.py'), str(spec(tag, **k))], capture_output=True, text=True); (W / f'{tag}.log').write_text(p.stdout + p.stderr); f = W / f'rec/{tag}.json'; return p.returncode, (json.loads(f.read_text()) if f.exists() else {}), sorted(x.name for x in D.glob(f'{tag}_*')), round(time.time() - t), p.stdout


def rows(con): return {(w, k): (t, bytes(x), bytes(s)) for w, k, t, x, s in con.execute('SELECT window_id, key, top_index, xy30, scores FROM rows')}, {(w, k): bytes(x) for w, k, x in con.execute('SELECT window_id, key, xy FROM tail')}


ro = lambda p: sqlite3.connect(f'file:{p}?mode=ro&immutable=1', uri=True)
ref = W / 'ref'; p = subprocess.run([PY, '-B', str(C / 'n0_ledger_r5.py'), '--model', 'ndpnet', '--seed', '20261007', '--checkpoint', str(CK), '--inputs', str(N), '--output', str(ref), '--arms', 'N1:0', '--keep-tail', '--windows', str(TWO), '--device', 'cpu'], capture_output=True, text=True); case('0_reference_run_on_the_disk', p.returncode == 0, p.stdout[-300:] + p.stderr[-300:]); want = nas_store.digest(ro(ref / f'{A}.sqlite')); Rr, Rt = rows(ro(ref / f'{A}.sqlite'))
rc, r, names, s, _ = shard('one'); st = r.get('stored') or {}; gr = r.get('gate'); case('1_shard_exit_rows_and_file', rc == 0 and names == [f'one_{A}.sqlite'] and r['rows'] == r['expected_rows'] == len(Rr) > 0 and st['rows'] == want[1], (rc, s, names, r.get('rows'), st.get('rows'), want[1]))
Sr, St = rows(ro(D / f'one_{A}.sqlite')); same = sum(Sr[k] == Rr[k] and St[k] == Rt[k] for k in Rr); far = max(float(np.abs(np.frombuffer(Sr[k][1], '<f8') - np.frombuffer(Rr[k][1], '<f8')).max()) for k in Rr); case('2_memory_rows_against_the_run_on_the_disk', set(Sr) == set(Rr) and set(St) == set(Rt) and far <= 1e-3 and all(Sr[k][0] == Rr[k][0] for k in Rr), dict(rows=len(Rr), bitwise_equal=same, max_m=far))
case('3_nothing_but_an_empty_file_in_the_run_folder', [(x.name, x.stat().st_size) for x in (W / 'one').glob('*.sqlite')] == [(f'{A}.sqlite', 0)], sorted((x.name, x.stat().st_size) for x in (W / 'one').iterdir() if x.is_file())); case('4_all_controls_failed_as_required', len(r['negatives']) == 9 and set(r['negatives'].values()) == {'fails as required'}, r['negatives']); case('5_readings', r['gate']['max_m'] >= r['gate']['max_m_first30'] > 0 and r['own']['rows'] == r['rows'], (r['gate'], r['own'], 'gate_hit', r['gate_hit']))
raw = (N / 'windows.jsonl').read_bytes(); table = {x['window_id']: x for x in map(json.loads, raw.decode().splitlines())}; wins = TWO.read_text().split(); entry = hashlib.sha256((C / 'n0_ledger_r5.py').read_bytes()).hexdigest(); F, O = check_ndp.load_formal(FORMAL, 20261007, WEIGHT), check_ndp.load_own(OWN, 20261007, WEIGHT, TABLE); case('6_references_are_of_this_seed', F[1] == O[1] == [] and len(F[0]) == len(O[0]) == 5858, (F[1], O[1]))


def changed(sql=None, args=(), done=wins, seed=20261007, weight=WEIGHT, e=entry, formal=None, own=None):
    con = sqlite3.connect(':memory:'); ro(D / f'one_{A}.sqlite').backup(con)
    if sql: n = con.execute(sql, args).rowcount; assert n >= 1, (sql, n)
    return check_ndp.check(con, seed, wins, done, table, TABLE, weight, e, formal or F, own or O)[0]


w, k0 = next(iter(Rr)); x0 = np.frombuffer(Sr[w, k0][1], '<f8').copy(); t0 = np.frombuffer(St[w, k0], '<f8').copy(); x1 = x0.copy(); x1[0] += 2e-3; t1 = t0.copy(); t1[0] += 2e-3; nan = np.full(360, np.nan).tobytes(); base = changed()
for n, code, q in (('unchanged', 0, {}), ('row_missing', 2, dict(sql='DELETE FROM rows WHERE window_id=? AND key=?', args=(w, k0))), ('tail_missing', 2, dict(sql='DELETE FROM tail WHERE window_id=? AND key=?', args=(w, k0))), ('row_of_another_window', 2, dict(sql='INSERT INTO rows SELECT ?, key, top_index, xy30, scores FROM rows WHERE window_id=? AND key=?', args=('x', w, k0))), ('other_order', 2, dict(done=wins[::-1])), ('other_seed', 2, dict(seed=20261008)), ('other_weight', 2, dict(weight='0' * 64)), ('other_entry', 2, dict(e='0' * 64)), ('stand_in', 2, dict(sql='UPDATE metadata SET value=? WHERE key=?', args=('"marker"', 'predictor'))),
                   ('amplitude', 2, dict(sql='UPDATE metadata SET value=? WHERE key=?', args=('0.1', 'amplitude'))), ('formal_of_another_seed', 2, dict(formal=check_ndp.load_formal(FORMAL, 20261008, WEIGHT))), ('own_of_another_seed', 2, dict(own=check_ndp.load_own(OWN, 20261008, WEIGHT, TABLE))), ('not_finite', 5, dict(sql='UPDATE rows SET xy30=? WHERE window_id=? AND key=?', args=(nan, w, k0))), ('other_first_choice', 5, dict(sql='UPDATE rows SET top_index=(top_index+1)%6 WHERE window_id=? AND key=?', args=(w, k0)))):
    g = changed(**q); case(f'7_{n}', g['exit'] == code, (g['exit'], g['keys_failed'][:1], g['identity_failed'][:2], g['values_failed'][:1]))
a, b = changed('UPDATE rows SET xy30=? WHERE window_id=? AND key=?', (x1.tobytes(), w, k0)), changed('UPDATE tail SET xy=? WHERE window_id=? AND key=?', (t1.tobytes(), w, k0)); f = lambda g: (g['exit'], g['gate']['over_1e3_rows'] - base['gate']['over_1e3_rows'], g['gate']['over_1e3_rows_first30'] - base['gate']['over_1e3_rows_first30'], g['own']['over_1e3_rows'] - base['own']['over_1e3_rows']); case('8_frame_1_moved_2e-3_counts_in_all_three', f(a) == (0, 1, 1, 1), f(a)); case('8b_frame_31_moved_2e-3_counts_over_60_frames_only', f(b) == (0, 1, 0, 0), f(b))
rc, r2, names, s, _ = shard('badweight', weight='x'); case('9_a_check_that_fails_stores_nothing', rc == 2 and names == [] and r2['stored'] is None, (rc, names)); rc, r2, names, s, _ = shard('nockpt', checkpoint=str(W / 'none.pt')); case('10_a_failed_forward_is_100', rc == 100 and names == [] and r2 == {}, (rc, s)); rc, r2, names, s, _ = shard('hang', entry_limit_s=2); case('11_the_alarm_ends_a_hanging_forward', rc == -14 and names == [], (rc, s))
z = np.load(FORMAL); top = z['top'].copy(); q = W / 'moved'; q.mkdir(); X = z['xy'].copy(); X[z['windows'].tolist().index(w), 0, 3, 0] += 5e-3; np.savez(q / 'formal.npz', windows=z['windows'], top=top, xy=X, scores=z['scores']); d = json.loads(FORMAL.with_suffix('.json').read_text()); d['npz_sha256'] = hashlib.sha256((q / 'formal.npz').read_bytes()).hexdigest(); (q / 'formal.json').write_text(json.dumps(d)); rc, r2, names, s, text = shard('hit', formal=str(q / 'formal.npz')); case('12_a_reading_over_the_limit_is_stored_and_said', rc == 0 and len(names) == 1 and r2['gate_hit'] and ' GATE_R_HIT ' in text, (rc, names, r2['gate']))
real = nas_store.store


def stored(tag, exc, at=0, upto=10 ** 9, full=0):  # run_ndp.main in a process of its own; calls at+1 to upto of the store raise exc; full: / has no room until so many pauses are over
    p = os.fork()
    if p == 0:
        n, k, line, rc, b = [0], [0], run_ndp.LINE, 99, io.StringIO(); pause = time.sleep
        def st(con, final, **q):
            n[0] += 1
            if at < n[0] <= upto: raise exc
            return real(con, final, **q)
        def sleep(s):
            k[0] += 1; pause(0.05)
            if k[0] >= full: run_ndp.LINE = line
        nas_store.store = st
        if full: run_ndp.LINE = 10 ** 18; time.sleep = sleep
        try:
            with contextlib.redirect_stdout(b): rc = run_ndp.main(spec(tag))
        except BaseException: import traceback; b.write(traceback.format_exc())
        finally: (W / f'{tag}.log').write_text(b.getvalue()); os._exit(rc)
    rc = os.waitstatus_to_exitcode(os.waitpid(p, 0)[1]); r = json.loads((W / f'rec/{tag}.json').read_text()); return rc, bool(r['stored']), (nas_store.digest(ro(r['rescued']))[1] if r['rescued'] else None), (W / tag / 'HOLDING').exists(), len(list(D.glob(f'{tag}_*.sqlite')))


for n, want_, g in (('13_read_back_unequal_keeps_the_memory_on_the_disk', (6, False, want[1], False, 0), stored('unequal', nas_store.Unequal('x'))), ('14_no_drive_in_time', (8, False, want[1], False, 0), stored('late', TimeoutError('x'))), ('15_no_room_on_the_disk_stays_in_memory_until_there_is', (6, False, want[1], True, 0), stored('full', nas_store.Unequal('x'), full=3)), ('16_no_room_and_the_drive_comes_back', (0, True, None, True, 1), stored('back', TimeoutError('x'), 0, 3, full=10 ** 9))): case(n, g == want_, g)
J = W / 'job'; (J / 'done').mkdir(parents=True); (J / 'r').mkdir(); nl = {x: (len(v['roster']) - 1) * len(v['outside']) for x, v in table.items()}; T = D / 'tiny'; T.mkdir()
for k in range(48):
    raw_ = (LISTS / f's{k:02d}.txt').read_bytes(); ws = raw_.decode().split(); n = sum(nl[x] for x in ws); b = f'{k}'.encode(); g = T / f's{k:02d}.sqlite'; g.write_bytes(b); rec = J / f'r/{k}.json'
    with rec.with_suffix('.npz').open('xb') as o: np.savez_compressed(o, window=np.array([x for x in ws for _ in range(nl[x])]), key=np.array(['k'] * n), max_m=np.full(n, 1e-6), max_m_first30=np.full(n, 5e-7), max_score=np.full(n, 1e-7), same_first_choice=np.ones(n, bool), own_max_m=np.full(n, 2e-6))
    rec.write_text(json.dumps(dict(seed=20261007, windows=len(ws), exit=0, rows=n, bitwise_equal=0, rows_sha256='r', windows_sha256=hashlib.sha256(raw_).hexdigest(), npz_sha256=hashlib.sha256(rec.with_suffix('.npz').read_bytes()).hexdigest(), code=dict(a='1'), own=dict(top_differs_rows=0), spec=dict(weight=WEIGHT, record=str(rec)), stored=dict(path=str(g), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())))); (J / f'done/20261007_s{k:02d}').write_text(f'2026 {rec}\n')


def tot(n): p = subprocess.run([PY, '-B', str(C / 'total_ndp.py'), str(J), str(LISTS), str(N / 'windows.jsonl'), '20261007', str(W / f'{n}.json')], capture_output=True, text=True); f = W / f'{n}.json'; return p.returncode, (json.loads(f.read_text()) if f.exists() else {}), p.stderr[-300:]


rc, t, e = tot('tot_good'); case('17_total', rc == 0 and t['rows'] == 2996460 and t['windows_with_rows'] > 0 and t['one_shard_missing'] == t['other_digest'] == 'fails as required', (rc, t.get('rows'), t.get('bad'), e)); (T / 's07.sqlite').write_bytes(b'y'); rc, t, e = tot('tot_file'); case('18_one_file_differs', rc == 6 and len(t['files_that_differ']) == 1, (rc, t.get('files_that_differ'))); (T / 's07.sqlite').write_bytes(b'7')
one = J / 'r/3.json'; keep = one.read_text()
for n, ch in (('a_row_less', dict(rows=json.loads(keep)['rows'] - 1)), ('a_shard_not_0', dict(exit=5)), ('another_seed', dict(seed=20261006)), ('another_list', dict(windows_sha256='0')), ('not_stored', dict(stored=None))):
    if n == 'not_stored': continue
    one.write_text(json.dumps(json.loads(keep) | ch)); rc, t, e = tot(f'tot_{n}'); case(f'19_total_{n}', rc == 2, (rc, t.get('bad')))
one.write_text(keep); print('TEST_NDP', 'FAIL' if fails else 'PASS', len(fails), *fails); sys.exit(bool(fails))
