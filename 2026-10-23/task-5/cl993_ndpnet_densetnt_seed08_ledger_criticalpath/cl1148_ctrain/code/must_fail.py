"""CL1148: every required failure and the passing case beside it, through the real programs. Runs on 118, CPU, after the trial's arrays exist. Usage: python -B must_fail.py <trial root> <new folder below HOME>
Prints names of cases and codes only."""
import json, os, shutil, subprocess, sys
from pathlib import Path

import numpy as np

import ctrain_lib as L

ROOT, T = sys.argv[1], Path(sys.argv[2]); L.data_path(T); T.mkdir(parents=True); HERE = Path(__file__).resolve().parent; PY = sys.executable; bad = 0
EVAL = '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203'        # its name only: no case opens a file there


def say(name, got, want):
    global bad; ok = got == want; bad += not ok; print('ITEM', name, 'PASS' if ok else 'FAIL', 'observed', str(got).replace(' ', ''), 'expected', str(want).replace(' ', ''), flush=True)


def snippet(name, text):
    """Runs a few lines in a new process with ctrain_lib loaded; returns the exit code."""
    f = T / f'{name}.py'; f.write_text(f'import sys; sys.path.insert(0, {str(HERE)!r})\nimport ctrain_lib as L\nimport numpy as np\nfrom pathlib import Path\n' + text); p = subprocess.run([PY, '-B', str(f)], capture_output=True, text=True); (T / f'{name}.out').write_text(p.stdout + p.stderr); return p.returncode


common, seed = L.OUT / 'common' / f'{ROOT}.npz', L.SEEDS[0]; z = dict(np.load(common))
# G-1
import ego_arrays as E                                                  # noqa: E402
lists, _ = E.member_lists([ROOT]); sdc_of = {s: r['sdc_id'] for s, r in E.scenes(ROOT)}; ego = [(s, sdc_of[s]) for s in sdc_of if sdc_of[s] in lists[ROOT][s]]; centers = [(s, c) for s, cs in lists[ROOT].items() for c in cs]
p0, p1 = E.check_population(ego, sdc_of), E.check_population(centers, sdc_of)
say('G1_ego_list', (p0['not_sdc'], p0['repeated_scenes']), (0, 0)); say('G1a_center_list_has_another_count', (p1['records'] != p0['records'], p1['not_sdc'] > 0), (True, True)); say('G1b_one_scene_twice', E.check_population(ego + ego[:1], sdc_of)['repeated_scenes'], 1)
# G-2
for m in ('densetnt', 'ndpnet'):
    say(f'G2_right_weight_{m}', snippet(f'g2ok_{m}', f"L.weight({m!r}, 20261006)\n"), 0); say(f'G2_weight_of_07_for_06_{m}', snippet(f'g2_{m}', f"L.weight({m!r}, 20261006, L.WEIGHTS[({m!r}, 20261007)][0])\n"), 6)
# G-3, G-4: copies of the trial's tables, in this folder; nothing printed from them
tab = next((L.OUT / 'trial_tables').glob(f'C_TRAIN_densetnt_{seed}.npz')); t = dict(np.load(tab)); d = T / 'tables'; d.mkdir(); np.savez(d / 'C_TRAIN_densetnt_20261006.npz', **t)
import check_format as F, check_silence as S                            # noqa: E402
(T / 'clean.log').write_text('ALREADY training-00008\n'); (T / 'leak.log').write_text(f"ALREADY training-00008\nSTEP value {t['values'][3, 9, 0]:.4f}\n"); (T / 'form.log').write_text('the median is small\n')
say('G3_clean_log', len(S.check(d, [T / 'clean.log'])[0]), 0); say('G3a_table_value_in_a_log', S.check(d, [T / 'leak.log'])[0], ['leak.log:2 value']); say('G3a2_unknown_line', S.check(d, [T / 'form.log'])[0], ['form.log:1 form'])
say('G3b_write_over_a_finished_file', (snippet('g3b', f"L.save_npz({str(common)!r}, a=np.zeros(1))\n"), oct(common.stat().st_mode & 0o777)), (7, '0o400'))
variants = {'G4_good_table': t, 'G4a_one_stratum_missing': dict(t, values=t['values'][:9]), 'G4b_other_key': dict(cuts=t['cuts'], table=t['values']), 'G4c_single_precision': dict(t, values=t['values'].astype(np.float32)), 'G4d_not_finite': dict(t, values=np.where(np.arange(600).reshape(10, 30, 2) == 7, np.nan, t['values']))}
for k, v in variants.items(): np.savez(T / f'{k}.npz', **v); say(k, bool(F.problems(T / f'{k}.npz')), k != 'G4_good_table')
# G-5: the three ways to an evaluation folder; the hook ends the program before anything is opened
link = T / 'link_to_eval'; link.symlink_to(EVAL)
say('G5_training_path', snippet('g5ok', f"L.data_path(L.PACKS / '{ROOT}.sqlite')\n"), 0); say('G5a_evaluation_path', snippet('g5a', f"L.data_path({EVAL!r})\n"), 5); say('G5b_link_to_it', snippet('g5b', f"L.data_path({str(link)!r})\n"), 5)
say('G5c_open_directly', snippet('g5c', f"open({EVAL + '/no_such_file'!r})\n"), 5); say('G5d_open_as_database', snippet('g5d', f"import sqlite3; sqlite3.connect('file:{EVAL}/no_such_file.sqlite?mode=ro', uri=True)\n"), 5)
# G-6
say('G6_free_at_the_line', snippet('g6ok', 'L.free_gate(L.START_FREE, L.START_FREE)\n'), 0); say('G6a_one_byte_below', snippet('g6a', 'L.free_gate(L.START_FREE, L.START_FREE - 1)\n'), 4)
f = L.OUT / 'pred/densetnt' / str(seed) / f'{ROOT}.npz'; before = (L.sha(f), f.stat().st_mtime_ns); r = subprocess.run([PY, '-B', str(HERE / 'forward_train.py'), 'densetnt', 'cpu', ROOT], capture_output=True, text=True); (T / 'g6b.out').write_text(r.stdout + r.stderr)
say('G6b_finished_root_again', (r.returncode, r.stdout.count('ALREADY'), r.stdout.count('PRED'), (L.sha(f), f.stat().st_mtime_ns) == before), (0, 3, 0, True))
# X-1: the real program on broken truth, then broken pairing
for k, a in (('X1_unbroken', ''), ('X1a_future_one_frame_late', ', shift=1'), ('X1b_axes_exchanged', ', swap=True')):
    say(k, snippet(k, f"import ego_arrays as E\nE.arrays({ROOT!r}, 5, {str(T / k)!r}{a})\n"), 0 if k == 'X1_unbroken' else 8)
import build_table as B                                                 # noqa: E402
p = dict(np.load(f)); top = np.stack([L.to_heading(p['xy60'][i, p['top'][i], :30], z['pose'][i]) for i in range(len(z['sdc']))])
say('X1c_pairing', (B.pairing_ok(top, z['v0']), B.pairing_ok(np.roll(top, 1, 0), z['v0']), B.pairing_ok(top[:, :, ::-1], z['v0'])), (True, False, False))
# X-2
say('X2_label_left_in_the_input', snippet('x2', f"""import dense_input as D, ego_arrays as E, pickle
con = E.db(L.PACKS / '{ROOT}.sqlite'); item = D.read_item(con, {str(z['scene'][0])!r}, {int(z['sdc'][0])}); goals = pickle.loads(con.execute('SELECT goals FROM metadata').fetchone()[0])
good = D.assert_no_future(D.inference_item(item, goals)); good['labels'] = item['labels']; D.assert_no_future(good)
"""), 8)
say('X2b_one_input_bit_changed', snippet('x2b', f"""import dense_input as D, ego_arrays as E
con = E.db(L.PACKS / '{ROOT}.sqlite'); sid = {str(z['scene'][0])!r}; rec = next(r for s, r in E.scenes('{ROOT}') if s == sid); item = D.read_item(con, sid, rec['sdc_id']); a = D.agents_equal(item, rec, rec['sdc_id'])
item['matrix'] = item['matrix'].copy(); item['matrix'][3, 1] = np.nextafter(item['matrix'][3, 1], np.float32(9)); b = D.agents_equal(item, rec, rec['sdc_id']); sys.exit(0 if a and not b else 1)
"""), 0)
# X-3: one error moved by the last bit's neighbourhood, a stratum of four, a non-finite error, a speed on a cut, 0.5 included
shutil.copytree(L.OUT / 'trial_tables', T / 'moved'); q = T / 'moved' / tab.name; os.chmod(q, 0o600); v = t['values'].copy(); v[4, 11, 1] = np.nextafter(v[4, 11, 1], 9); np.savez(q, cuts=t['cuts'], values=v)
run = lambda folder: subprocess.run([PY, '-B', str(HERE / 'recompute_table.py'), 'densetnt', str(seed), str(folder), ROOT], capture_output=True, text=True).returncode
say('X3_second_program_agrees', run(L.OUT / 'trial_tables'), 0); say('X3a_one_table_bit_changed', run(T / 'moved'), 1)
say('X3b_stratum_of_four', snippet('x3b', "import build_table as B\nB.table(np.arange(49.0), np.zeros((49, 30, 2)))\n"), 9); say('X3b2_fifty_records', snippet('x3b2', "import build_table as B\nB.table(np.arange(50.0), np.zeros((50, 30, 2)))\n"), 0)
say('X3c_not_finite', snippet('x3c', "import build_table as B\ne = np.zeros((60, 30, 2)); e[3, 4, 1] = np.nan\nB.table(np.arange(60.0), e)\n"), 9)
say('X3d_speed_equal_to_a_cut_goes_up', snippet('x3d', "import build_table as B\nv = np.arange(101.0); c, _, n = B.table(v, np.repeat(v, 60).reshape(101, 30, 2)); _, m, _ = B.table(v, np.repeat(v, 60).reshape(101, 30, 2)); sys.exit(0 if c[0] == 10 and n.tolist() == [10] * 9 + [11] and m[1, 0, 0] == 14.5 else 1)\n"), 0)
sc = lambda *a: subprocess.run([PY, '-B', str(HERE / 'start_check.py'), 'densetnt', L.SET, *a], capture_output=True, text=True).returncode
say('F1_start_check_same_predictions', sc(), 0); say('F1a_start_check_other_seed', sc('--other-seed'), 1)
say('F2_limited_root_in_a_full_table', snippet('f2', f"import build_table as B\nL.SET = 'full_v1'; B.load('densetnt', {seed}, [{ROOT!r}])\n"), 8); say('F2b_same_root_in_a_trial', snippet('f2b', f"import build_table as B\nB.load('densetnt', {seed}, [{ROOT!r}])\n"), 0)
(T / 'YIELD').write_text('x'); say('F3_yield_file', snippet('f3', f"L.HOME = Path({str(T)!r}); L.yield_point()\n"), 3); say('F3b_no_yield_file', snippet('f3b', f"L.HOME = Path({str(T / 'tables')!r}); L.yield_point()\n"), 0)
print('JOB_END must_fail', 'PASS' if not bad else 'FAIL', 'cases failed', bad); sys.exit(1 if bad else 0)
