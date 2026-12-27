"""Local test of entry r4 against r3. CPU, stand-in scenes and model; no server, no labels, no real weight.

r02 supersedes test_r4.py (31f66592): the N_DISPLACEMENT mutant turns every displacement by 1e-2 rad instead of
1e-9. At 0.1 m the old one moved a point by 1e-10 m, far under the float32 step of the world coordinates, so it did
not reach the arm N1_0.1 it was meant for (TEST_R4_02.txt). The required arm and every other check are unchanged.

Usage: python -B test_r4_02.py <job dir from make_standin.py> <out .txt (new)>
  S  source: every function and class other than plan, parse_arms, Dense.load and main has the same syntax tree in r3
     and r4, and so has the loop of main that builds inputs, predicts and stores (its 'with torch.inference_mode()').
  P  plan() over the real table: main and N1 equal; N2 displacements equal and items = r3 items without O, same order;
     S0 = the first main item. N1b on the 95 first-hour windows. Totals against contract r3.
  R  the two real main() loops on the stand-in, model predictor: every arm of r3 gives the same rows and landed rows in
     r4 (N2 without O); S0_0 equals the S0 rows of main_0. Metadata differs only where r4 says so.
  W  weights: seeds 06, 07, 08 accepted by r4; 08 refused by r3; 08 with the order digest of 07 refused by r4; S0:0.1 refused.
  K  the marker run of r4 through n0_checks_r5 (P, T, U), n0_marker_readback_r2 (K) and n0_landed_check_r3 (D).
  N  negative controls: three mutants of r4 (displacement arithmetic; S0 arm fed another roster; O kept) must each fail R;
     the old K readback must fail on an r4 run.
"""
import ast, hashlib, importlib.util, json, os, sqlite3, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
N0 = HERE.parents[1]
J, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
assert not OUT.exists()
lines, bad = [], []
ENV = dict(os.environ, N0_MAIN_ENTRY=str(J / 'entry'), N0_SOURCES=str(J / 'sources'), PYTHONPATH=str(J / 'pylib'),
           PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', CUDA_VISIBLE_DEVICES='')
ARMS = 'main:0,N1:0,N1:0.1,N1:0.3,N1:1,N1:3,N1b:0,N1b:0.1,N1b:0.3,N1b:1,N1b:3,N2:0,N2:0.01,N2:0.1'
ORDER = {20261006: '0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',
         20261007: '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
         20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'}


def say(x):
    lines.append(x); print(x, flush=True)


def check(name, ok, detail=''):
    say(f'{name} {"PASS" if ok else "FAIL"} {detail}'.rstrip())
    if not ok:
        bad.append(name)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# S ------------------------------------------------------------------------------------------------------------------
def units(path):
    tree = ast.parse(path.read_text(encoding='utf-8'))
    out = {}
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            for m in node.body:
                out[f'{node.name}.{getattr(m, "name", "doc")}'] = ast.dump(m)
        elif isinstance(node, ast.FunctionDef):
            out[node.name] = ast.dump(node)
            if node.name == 'main':
                loops = [n for n in node.body if isinstance(n, ast.With)]
                assert len(loops) == 1
                out['main/inference_loop'] = ast.dump(loops[0])
                store = [n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == 'store_landed']
                out['main/store_landed'] = ast.dump(store[0])
        elif isinstance(node, ast.Assign):
            out['const ' + ast.unparse(node.targets[0])] = ast.dump(node.value)
    return out


a, b = units(N0 / 'n0_ledger_r3.py'), units(N0 / 'n0_ledger_r4.py')
changed = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
check('S_SOURCE', changed == ['Dense.load', 'const UNPERTURBED', 'main', 'parse_arms', 'plan'],
      f'units {len(a)} changed {changed}')

# P ------------------------------------------------------------------------------------------------------------------
os.environ.update({k: ENV[k] for k in ('N0_MAIN_ENTRY', 'N0_SOURCES')})
mods = {}
for tag in ('r3', 'r4'):
    spec = importlib.util.spec_from_file_location(f'ledger_{tag}', N0 / f'n0_ledger_{tag}.py')
    mods[tag] = importlib.util.module_from_spec(spec); spec.loader.exec_module(mods[tag])
T5 = N0.parents[1]
WIN = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
assert sha(WIN) == mods['r4'].WINDOWS_SHA == mods['r3'].WINDOWS_SHA
rows = [json.loads(x) for x in WIN.read_text().splitlines()]
index = mods['r4'].window_indices(rows)
assert index == mods['r3'].window_indices(rows)
first95 = set((N0 / 'first_hour/first_hour_windows.txt').read_text().split())
tot = dict(main=0, S0=0, N2=0, O_removed=0, N1=0, N1b=0); wrong = []
t0 = time.time()
for r in rows:
    i = index[r['scenario_id']]
    for product, amps in (('main', (0.0,)), ('N1', (0.0, 0.1)), ('N1b', (0.0, 0.1, 0.3, 1.0, 3.0) if r['window_id'] in first95 else ())):
        for amp in amps:
            x, y = (mods[t].plan(r, product, amp, i) for t in ('r3', 'r4'))
            if x != y:
                wrong.append((product, amp, r['window_id']))
            if amp == amps[0]:
                tot[product] += len(y[1])
    main = mods['r4'].plan(r, 'main', 0.0, i)[1]
    s0 = mods['r4'].plan(r, 'S0', 0.0, i)
    if s0 != ({}, [('S0', r['roster'], None, None, {})]) or s0[1][0] != main[0]:
        wrong.append(('S0', 0, r['window_id']))
    tot['S0'] += len(s0[1])
    for amp in (0.0, 0.01, 0.1):
        x, y = (mods[t].plan(r, 'N2', amp, i) for t in ('r3', 'r4'))
        keep = [it for it in x[1] if it[0].split(':')[0] != 'O']
        if x[0] != y[0] or list(x[0]) != list(y[0]) or keep != y[1] or len(x[1]) - len(keep) != len(r['roster']) - 1:
            wrong.append(('N2', amp, r['window_id']))
        if amp == 0.0:
            tot['N2'] += len(y[1]); tot['O_removed'] += len(x[1]) - len(y[1])
check('P_PLAN', not wrong and tot['main'] == 3299254 and tot['N2'] == 3150786 and tot['N1'] == 2996460 and tot['S0'] == 5858,
      f'windows {len(rows)} totals {json.dumps(tot)} mismatches {len(wrong)} {wrong[:3]} seconds {time.time() - t0:.0f}')


# R ------------------------------------------------------------------------------------------------------------------
import torch  # noqa: E402
torch.manual_seed(7)


def weight(seed, order, name):
    d = J / 'weights' / name; d.mkdir(parents=True, exist_ok=True)
    torch.save(dict(model=dict(w=torch.randn(7, 16, dtype=torch.float64)), epoch=30,
                    run=dict(seed=seed, order_sha256=order, members=387903, batch_size=16, updates_per_epoch=24244)), d / 'last.pt')
    return d / 'last.pt'


def run(script, out, arms, seed=20261006, ck=None, predictor='model'):
    cmd = [sys.executable, '-B', str(script), '--model', 'densetnt', '--seed', str(seed), '--inputs', str(J / 'native'), '--output', str(J / out),
           '--arms', arms, '--windows', str(J / 'sample.txt'), '--rotate', '--predictor', predictor] + (['--checkpoint', str(ck)] if ck else [])
    p = subprocess.run(cmd, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')
    (J / f'{out}.log').write_text(p.stdout, encoding='utf-8')
    return p.returncode, p.stdout.strip().splitlines()[-1:] or ['']


def load(out, arm, table='rows'):
    db = sqlite3.connect(f'file:{(J / out / (arm + ".sqlite")).as_posix()}?mode=ro', uri=True)
    has = db.execute("SELECT COUNT(*) FROM sqlite_master WHERE name=?", (table,)).fetchone()[0]
    got = db.execute(f'SELECT * FROM {table} ORDER BY 1,2').fetchall() if has else None
    db.close()
    return got


def names(arms):
    return [f'{p}_{float(x):g}' for p, x in (q.split(':') for q in arms.split(','))]


def compare(r3_run, r4_run, s0_run):
    """(failures, facts): r4 rows against r3 rows, per arm; S0 rows against the main arm of r3."""
    fails, facts = [], []
    for arm in names(ARMS):
        x, y = load(r3_run, arm), load(r4_run, arm)
        want = [t for t in x if not (arm.startswith('N2') and t[1].startswith('O:'))]
        lx, ly = load(r3_run, arm, 'landed'), load(r4_run, arm, 'landed')
        mx, my = dict(load(r3_run, arm, 'metadata')), dict(load(r4_run, arm, 'metadata'))
        md = sorted(k for k in set(mx) | set(my) if mx.get(k) != my.get(k))
        if y != want:
            fails.append((arm, 'rows'))
        if lx != ly:
            fails.append((arm, 'landed'))
        if md != (['excluded_actions', 'n0_sha256'] if arm.startswith('N2') else ['n0_sha256']):
            fails.append((arm, 'metadata', md))
        facts.append((arm, len(x), len(y), len(ly) if ly else 0))
    s0 = load(s0_run, 'S0_0'); want = [t for t in load(r3_run, 'main_0') if t[1] == 'S0']
    if s0 != want or load(s0_run, 'S0_0', 'landed') is not None:
        fails.append(('S0_0', 'rows or landed'))
    facts.append(('S0_0', len(want), len(s0), 0))
    return fails, facts


ck = {s: weight(s, o, f'ok_{s}') for s, o in ORDER.items()}
L3, L4 = J / 'r3/n0_ledger_r3.py', J / 'r4/n0_ledger_r4.py'
codes = [run(L3, 'run_r3', ARMS, ck=ck[20261006]), run(L4, 'run_r4', ARMS, ck=ck[20261006]), run(L4, 'run_s0', 'S0:0', ck=ck[20261006])]
assert [c for c, _ in codes] == [0, 0, 0], codes
fails, facts = compare('run_r3', 'run_r4', 'run_s0')
for f in facts:
    say(f'R_ARM {f[0]} rows_r3 {f[1]} rows_r4 {f[2]} landed {f[3]}')
check('R_RUN', not fails, f'arms {len(facts)} mismatches {fails[:4]}')
distinct = len({t[2:] for t in load('run_r3', 'N1_0.1')}), len(load('run_r3', 'N1_0.1'))
check('R_SENSITIVE', distinct[0] == distinct[1], f'N1_0.1 distinct outputs {distinct[0]} of {distinct[1]} rows (the stand-in model sees each draw)')
run(L4, 'run_r4_mixed', 'S0:0,' + ARMS, ck=ck[20261006])
fails, _ = compare('run_r3', 'run_r4_mixed', 'run_r4_mixed')
check('R_MIXED', not fails, f'S0 in the same run as the other arms, mismatches {fails[:4]}')

# W ------------------------------------------------------------------------------------------------------------------
for seed in ORDER:
    c, last = run(L4, f'w_r4_{seed}', 'S0:0', seed=seed, ck=ck[seed])
    check(f'W_ACCEPT_{seed}', c == 0)
c, last = run(L3, 'w_r3_08', 'main:0', seed=20261008, ck=ck[20261008])
check('W_R3_REFUSES_08', c != 0 and last[0].startswith('KeyError: 20261008'), last[0][:80])
c, last = run(L4, 'w_r4_08_wrong', 'S0:0', seed=20261008, ck=weight(20261008, ORDER[20261007], 'wrong_08'))
check('W_R4_REFUSES_WRONG_ORDER', c != 0 and last[0].startswith('AssertionError'), last[0][:80])
c, last = run(L4, 'w_s0_amp', 'S0:0.1', ck=ck[20261006])
check('W_R4_REFUSES_S0_AMPLITUDE', c != 0 and last[0].startswith('AssertionError'), last[0][:80])

# K ------------------------------------------------------------------------------------------------------------------
c, _ = run(L4, 'k_r4', 'S0:0,' + ARMS, predictor='marker')
assert c == 0


def tool(script, *extra):
    p = subprocess.run([sys.executable, '-B', str(script), *map(str, extra), '--inputs', str(J / 'native'), '--windows', str(J / 'sample.txt')],
                       env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')
    tail = (p.stdout.strip().splitlines() or [''])[-1]
    return p.returncode, tail


c, t = tool(J / 'r4/n0_checks_r5.py', '--model', 'densetnt', '--scratch', J / 'scratch_c', '--out', J / 'checks.json')
check('K_CHECKS_PTU', c == 0 and t.startswith('N0_CHECKS PASS'), t[:330])
c, t = tool(J / 'r4/n0_marker_readback_r2.py', '--run', J / 'k_r4', '--out', J / 'k.json')
k = json.loads((J / 'k.json').read_text())
check('K_READBACK', c == 0 and t.startswith('N0_K PASS'), f'arms {len(k["arms"])} rows {sum(v["rows"] for v in k["arms"].values())} negatives {json.dumps(k["negatives"])}')
c, t = tool(J / 'r4/n0_landed_check_r3.py', '--model', 'densetnt', '--run', J / 'k_r4', '--scratch', J / 'scratch_d', '--out', J / 'd.json')
check('K_LANDED', c == 0 and t.startswith('N0_D PASS'), t[:260])

# N ------------------------------------------------------------------------------------------------------------------
src = L4.read_text(encoding='utf-8')
for name, old, new, arm in (
        ('N_DISPLACEMENT', 'amplitude * np.cos(theta), amplitude * np.sin(theta)', 'amplitude * np.cos(theta), amplitude * np.sin(theta + 1e-2)', 'N1_0.1'),
        ('N_S0_ROSTER', "for k, r, o, i in actions(row) if k == 'S0']", "for k, r, o, i in [('S0', row['roster'][:1] + row['roster'][:0:-1], None, None)]]", 'S0_0'),
        ('N_O_KEPT', " if not k.startswith('O:')]", ']', 'N2_0')):
    assert src.count(old) == 1, name
    m = J / 'r4' / f'{name}.py'; m.write_text(src.replace(old, new), encoding='utf-8')
    c, last = run(m, f'm_{name}', 'S0:0,' + ARMS, ck=ck[20261006])
    fails, _ = compare('run_r3', f'm_{name}', f'm_{name}') if c == 0 else ([('exit', c, last)], None)
    check(name, c == 0 and any(f[0] == arm for f in fails), f'mutant caught by {sorted({f[0] for f in fails})}')
(J / 'r4/old_readback.py').write_bytes((N0 / 'n0_marker_readback.py').read_bytes())
run(L4, 'k_r4_n2', 'N2:0', predictor='marker')
c, t = tool(J / 'r4/old_readback.py', '--run', J / 'k_r4_n2', '--out', J / 'k_old.json')
check('N_OLD_READBACK', t.startswith('N0_K FAIL'), t[:120])

say(f'SOURCES r3 {sha(N0 / "n0_ledger_r3.py")} r4 {sha(N0 / "n0_ledger_r4.py")} test {sha(__file__)}')
say(f'TEST_R4 {"PASS" if not bad else "FAIL"} failed {bad}')
OUT.write_bytes(('\n'.join(lines) + '\n').encode())
sys.exit(0 if not bad else 1)
