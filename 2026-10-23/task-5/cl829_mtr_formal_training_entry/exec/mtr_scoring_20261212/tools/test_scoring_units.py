"""Unit checks of the MTR changes against the accepted Wayformer code, on constructed numbers.  usage: python -B test_scoring_units.py BUNDLE_DIR
U1 the one-call norm gives the same bytes as the registered per-query loop (500 constructed actions, coordinates up to 200 m)
U2 the integer-grid radii equal the registered Fraction radii when all queries are kept (incl. exact zero distances, a 3-4-5 triangle, tiny and
   huge coordinates); a one-ulp change of a coordinate changes the enclosure (negative control)
U3 minADE uses the kept six only, the weighted loss all 64, Ea0 appears exactly for switched replacements
U4 six_kept keeps the registered Top-1; an exact tie whose lowest index was not kept is refused
U5 the ledger check refuses: probability sum, Top-1 not the lowest maximum, kept trajectory changed, repeated kept query, winner not the Top-1"""
import ast
import importlib.util
import sys
from pathlib import Path

import numpy as np

B = Path(sys.argv[1]) / 'candidate_01'
OLD = Path(__file__).resolve().parents[4] / 'cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s07/candidate_01/wfledger'
sys.path.insert(0, str(B))
from wfledger import ledger, radii, scoring  # noqa: E402

DONE = []


def ok(name, c, note=''):
    DONE.append(bool(c))
    print('PASS' if c else 'FAIL', name, note)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


old_radii = load(OLD / 'radii.py', 'old_radii')
src = ast.parse((OLD / 'scoring.py').read_text(encoding='utf-8'))
ns = dict(vars(scoring))
exec(compile(ast.Module(body=[n for n in src.body if isinstance(n, ast.FunctionDef) and n.name == 'loss_row'], type_ignores=[]), 'old', 'exec'), ns)
old_loss = ns['loss_row']
rng = np.random.default_rng(829)


def case(scale):
    t = (rng.normal(size=(64, 30, 2)) * scale).astype(np.float32)
    p = rng.random(64).astype(np.float32) ** 4
    p = (p / p.sum()).astype(np.float32)
    gt = (rng.normal(size=(30, 2)) * scale).astype(np.float32).astype(np.float64)
    return t, p, gt, int(p.argmax())


same = True
for k in range(500):
    t, p, gt, top = case(10.0 ** rng.integers(-4, 3) * 2)
    a, b = old_loss(t, p, gt, top), scoring.loss_row(t, p, gt, top, np.arange(64))
    same &= a['per_mode_ade_mm'] == b[1] and all(a[m] == b[0][m] for m in scoring.METRICS) and a['top1'] == b[0]['top1']
ok('U1 losses equal the registered loop', same, '500 actions')

equal, changed = True, 0
for k in range(40):
    t, p, gt, top = case([1e-6, 1.0, 30.0, 1e6][k % 4])
    t, p = t[:8], p[:8]
    t[0] = gt.astype(np.float32)
    t[1, :, 0], t[1, :, 1] = gt[:, 0] + 3, gt[:, 1] + 4
    top = int(p.argmax())
    loss = scoring.loss_row(t, p, gt, top, np.arange(8))
    full = old_loss(t, p, gt, top)
    a = old_radii.action_radii(np.asarray(t), p, gt, full)
    b = radii.action_radii(np.asarray(t), p, gt, loss[0], np.arange(8), 0)
    equal &= all(a[m] == b[m] for m in scoring.METRICS)
    moved = t.copy()
    moved[top, 5, 0] = np.nextafter(moved[top, 5, 0], np.float32(np.inf), dtype=np.float32)
    changed += radii.action_radii(moved, p, gt, loss[0], np.arange(8), 0)['top1_ade_mm'] != b['top1_ade_mm']
ok('U2 radii equal the registered radii', equal, '40 cases x 8 queries')
ok('U2 a one-ulp coordinate change is seen', changed >= 30, '%d of 40' % changed)

n = 5
t = np.stack([case(5.0)[0] for _ in range(n)])
p = np.stack([case(5.0)[1] for _ in range(n)])
gt = case(5.0)[2]
for j, q in enumerate((3, 3, 9, 3, 9)):
    p[j] = np.float32(0.5 / 63)
    p[j, q] = np.float32(0.5)
kept = np.stack([np.array([q, 1, 2, 4, 5, 6]) for q in (3, 3, 9, 3, 9)])
pred = ledger.Prediction((t, p, p.argmax(axis=1)))
pred.kept = kept
acts = [dict(kind=k, slot=s, candidate=c) for k, s, c in (('S0', -1, -1), ('D', 1, -1), ('D', 2, -1), ('R', 1, 0), ('R', 2, 0))]
meta = dict(window_id='w', actions=acts, input_sha256=['a'] * n)
rows, best = scoring.score_window(meta, pred, gt)
per = [1000 * np.linalg.norm(t[j].astype(np.float64) - gt, axis=2).mean(axis=1) for j in range(n)]
ok('U3 minADE over the kept six', all(abs(r['losses']['minade_mm'] - per[j][kept[j]].min()) < 1e-9 for j, r in enumerate(rows)) and any(abs(r['losses']['minade_mm'] - per[j].min()) > 1 for j, r in enumerate(rows)))
ok('U3 weighted over all 64', all(abs(r['losses']['weighted_ade_mm'] - float((p[j].astype(np.float64) * per[j]).sum())) < 1e-8 for j, r in enumerate(rows)))
ok('U3 Ea0 only for the switched replacement', ['native_winner_ade_mm' in r['losses'] for r in rows] == [False, False, False, False, True] and abs(rows[4]['losses']['native_winner_ade_mm'] - per[4][3]) < 1e-9)

tree = ast.parse((B / 'f3_inputs.py').read_text(encoding='utf-8'))
fs = dict(np=np)
exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in ('require', 'six_kept')], type_ignores=[]), 'f3', 'exec'), fs)
six = fs['six_kept'](t[0], p[0], 3, np.array([6, 5, 3, 4, 2, 1]))
ok('U4 six kept in query order, first maximum is the Top-1', six['trajectories'].shape == (6, 30, 2) and int(np.argmax(six['probabilities'])) == 2 and six['trajectories'][2].tobytes() == t[0, 3].tobytes())
tie = p[0].copy()
tie[7] = tie[3]
try:
    fs['six_kept'](t[0], tie, 3, np.array([7, 1, 2, 4, 5, 6]))
    ok('U4 tie with the lowest index not kept is refused', False)
except ValueError:
    ok('U4 tie with the lowest index not kept is refused', True)

p5 = np.full((2, 64), 1 / 64, dtype=np.float32)
p5[:, 10] += np.float32(0.25)
p5[:, 20:36] -= np.float32(0.25 / 16)
row = np.arange(2)[:, None]
k5 = np.array([[10, 1, 2, 3, 4, 5]] * 2)
good = dict(traj=t[:2], probs=p5, top1=np.array([10, 10], dtype=np.int16), kept_ids=k5, kept_traj=t[:2][row, k5])
ledger.validate_prediction(good, 2)


def refused(**kw):
    try:
        ledger.validate_prediction(dict(good, **kw), 2)
        return False
    except ValueError:
        return True


q = p5.copy()
q[0, 40] += np.float32(1e-4)
tied = p5.copy()
tied[0, 10] = tied[0, 9] = np.float32(0.1328125)
kt = good['kept_traj'].copy()
kt[1, 2, 3, 0] = np.nextafter(kt[1, 2, 3, 0], np.float32(9e9), dtype=np.float32)
kr = k5.copy()
kr[0, 1] = kr[0, 2]
kw = k5.copy()
kw[0, 0] = 11
ok('U5 probability sum', refused(probs=q))
ok('U5 Top-1 not the lowest maximum', refused(probs=tied))
ok('U5 kept trajectory changed', refused(kept_traj=kt))
ok('U5 repeated kept query', refused(kept_ids=kr, kept_traj=t[:2][row, kr]))
ok('U5 winner not returned', refused(kept_ids=kw, kept_traj=t[:2][row, kw]))
print('UNITS', 'PASS' if all(DONE) else 'FAIL', '%d/%d' % (sum(DONE), len(DONE)))
sys.exit(0 if all(DONE) else 1)
