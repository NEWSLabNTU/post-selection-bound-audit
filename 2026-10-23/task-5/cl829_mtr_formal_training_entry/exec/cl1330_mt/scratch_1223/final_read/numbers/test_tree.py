"""The changed tree against the delivered one, on the made-up set of 25 windows, one process at a time.
1 an ordinary made-up release: the label-free pass of all three seeds (old and new program), then the read of 06 through the entry (new); the
  receipts of the old and the new pass differ only by the new fields; the ten records of 06 have the digests of an earlier run of the delivered program
2 measure41 on made numbers with known distances; a tolerance the fits do not meet: refused as before, and the distances are said
3 whole numbers only, except in the fields allowed in run41.py
Usage: test_tree.py <tree> <varied_ppp> <new folder> <admin folder of an earlier plain run>"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

TREE, DATA, OUT, OLD = (Path(x).resolve() for x in sys.argv[1:5])
SEEDS = (20261006, 20261007, 20261008)
J = lambda p: json.loads(Path(p).read_bytes())
sys.path[:0] = [str(TREE / 'rehearsal'), str(TREE / 'code')]
import issue41
import parent41
import measure41
import numpy as np
from fit29 import independent

LOG, PARTS = [], J(DATA / 'parts.json')


def check(name, ok, *more):
    LOG.append(bool(ok))
    print('ok  ' if ok else 'FAIL', name, *more, flush=True)


def run(here, code, seeds=SEEDS, **changes):
    here.mkdir(mode=0o700, parents=True)
    release, pin = issue41.issue(here / 'issue', TREE / code, PARTS, root=str(here / 'root'), **changes)
    if code == 'code':
        r = parent41.prepare(parent41.c.release(str(release), pin), release)
        admin = r.admin
    else:                                                # the delivered program makes its own folders
        p = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(Path(__file__).with_name('prepare_was.py')), str(TREE / code), str(release), pin], capture_output=True)
        assert p.returncode == 0, p.stderr.decode()[-500:]
        admin = here / 'root/admin'
    said = {}
    for s in seeds:
        p = subprocess.run([sys.executable, '-B', '-s', str(TREE / code / 'prelabel41.py'), str(release), pin, str(s)], capture_output=True, env=parent41.environment())
        said[s] = (p.returncode, [json.loads(x) for x in p.stdout.decode().splitlines()])
    return release, pin, admin, said


OUT.mkdir(mode=0o700)
_, _, was, codes = run(OUT / 'was', 'code_was')
check('delivered program: three passes', [x[0] for x in codes.values()] == [0, 0, 0])
release, pin, now, codes = run(OUT / 'now', 'code')
check('changed program: three passes', [x[0] for x in codes.values()] == [0, 0, 0], [x[1][-1] for x in codes.values() if x[0]])
new = {'apart_mm', 'apart_feature', 'apart_windows', 'unequal', 'below_a_hundredth', 'S0_F_to_C_mm', 'label_source', 'read_seconds'}
for s in SEEDS:
    a, b = J(was / ('PRELABEL_%d.json' % s)), J(now / ('PRELABEL_%d.json' % s))
    check('%d: the old fields are the same, but release, seconds and peak' % s, set(b) - set(a) == new and all(a[k] == b[k] for k in a if k not in ('release', 'seconds', 'peak_mb')), 'label source:', b['label_source'])
spec = importlib.util.spec_from_file_location('run41', TREE / 'rehearsal/run41.py')
run41 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run41)
may = {('EXIT', 'seconds')} | {('PRELABEL', k) for k in ('cuts', 'threshold_N6', 'threshold_S', 'C', 'W4', 'W1', 'W2', 'apart_feature', 'mean', 'median', 'largest')}
found = {('PRELABEL', k) for s in SEEDS for k in run41.fractions(J(now / ('PRELABEL_%d.json' % s)), 'text')}
check('numbers that are not whole: only the fields allowed', found <= may, sorted(k for _, k in found))
p = subprocess.run([sys.executable, '-B', '-s', str(TREE / 'code/parent41.py'), str(release), pin, '20261006'], capture_output=True)
a, b = J(OLD / 'HANDED_20261006.json'), J(now / 'HANDED_20261006.json') if (now / 'HANDED_20261006.json').exists() else None
check('the read of 06 through the entry: exit 0, acceptance 0', p.returncode == 0 and b and b['acceptance'] == 0, p.stdout.decode()[-300:] if p.returncode else '')
check('its ten records have the digests of the delivered program', b and a['handed']['receipts'] == b['handed']['receipts'], len(b['handed']['receipts']) if b else 0)

# 2
rng, n = np.random.default_rng(3), 12
base, n6, s = rng.normal(size=(3, n))
par = {(arm, k): (1., .5, 3, 7.) for arm in ('N6', 'S') for k in range(5)}
par['S', 4] = (1., .5, 0, float('inf'))
ref = dict(C=base.copy(), W4=n6 - base, W1=s - base, W2=s - n6, choice=np.full(n, -1), acted={k: np.zeros(n, bool) for k in ('N6', 'S')}, parameters=par)
chosen = lambda arm, step: [dict(outer_fold=k, chosen=dict(alpha=1., grid=par[arm, k][2], tau=par[arm, k][3], **{step: .5})) for k in range(5)]
seen = lambda: NS(baseline=base, totals={'N6|F0': n6, 'S|F0': s}, acted={'N6|F0': np.zeros(n, bool), 'S|F0': np.zeros(n, bool)}, s_choice=np.full(n, -1), per_fold={'N6|F0': chosen('N6', 'p'), 'S|F0': chosen('S', 'lam')})
right = dict(vars(independent))
for name, change, field, size in (('nothing', lambda o, r: None, None, 0.), ('C', lambda o, r: r['C'].__setitem__(3, r['C'][3] + .25), 'C', .25), ('W4', lambda o, r: r['W4'].__setitem__(3, r['W4'][3] + .25), 'W4', .25),
                                  ('W1', lambda o, r: r['W1'].__setitem__(0, r['W1'][0] - .25), 'W1', .25), ('W2', lambda o, r: r['W2'].__setitem__(11, r['W2'][11] + .25), 'W2', .25),
                                  ('threshold N6', lambda o, r: o.per_fold['N6|F0'][2]['chosen'].update(tau=7.25), 'threshold_N6', .25), ('threshold S', lambda o, r: o.per_fold['S|F0'][1]['chosen'].update(tau=6.75), 'threshold_S', .25),
                                  ('a threshold infinite on one side', lambda o, r: o.per_fold['S|F0'][1]['chosen'].update(tau=float('inf')), 'threshold_S', 'not finite'),
                                  ('one action', lambda o, r: o.acted['S|F0'].__setitem__(2, True), 'unequal', 1), ('one choice', lambda o, r: o.s_choice.__setitem__(2, 4), 'unequal', 1),
                                  ('one setting', lambda o, r: o.per_fold['N6|F0'][0]['chosen'].update(p=.75), 'unequal', 1), ('a series of another length', lambda o, r: r.update(C=r['C'][:-1]), 'C', 'not comparable')):
    o, r, refused = seen(), {k: (v.copy() if hasattr(v, 'copy') and k != 'parameters' else v) for k, v in ref.items()}, False
    change(o, r)
    m = measure41.Apart()
    with m:
        try:
            independent.compare_fold(o, r, 1e-9)
        except ValueError:
            refused = True
    d = m.document((1e-7, 1e-10), 0.)
    got = d['unequal'] if field == 'unequal' else d['apart_mm'].get(field)
    others = [v for k, v in d['apart_mm'].items() if k != field]
    check('known distance: ' + name, refused == (field is not None) and (got == size or field is None) and all(v == 0 or v < 1e-15 for v in others) and d['below_a_hundredth'] == (field in (None, 'unequal')), got)
check('afterwards the module is as it was', all(getattr(independent, k) is right[k] for k in measure41.Apart.NAMES))
shift = measure41.Shift()
q = rng.normal(size=(2, 1, 64, 30, 2)).astype(np.float32)
for raw in (dict(traj=q[0], top1=np.array([5], np.int16)), ):
    shift.formal(raw)
moved = q[0].copy()
moved[0, 7] = q[0][0, 5] + np.float32(.5)                # another path wins in C, everywhere half a metre off in both directions
shift.certificate(dict(traj=moved, top1=np.array([7], np.int16)))
check('S0 of the two ledgers: 500*sqrt(2) mm', abs(shift.document()['largest'] - 500 * 2 ** .5) < 1e-3, shift.document())
_, _, admin, codes = run(OUT / 'strict', 'code', SEEDS[:1], science=lambda x: dict(x, tolerance=[1e-13, 1e-9]))
rc, said = codes[SEEDS[0]]
check('a tolerance the fits do not meet: refused in compare_fold, and by how much', rc == 10 and said[-1]['where'][-2][2] == 'compare_fold' and said[-2]['apart_mm']['threshold_S'] > 1e-14 and not said[-2]['below_a_hundredth']
      and not (admin / 'PRELABEL_20261006.json').exists(), {k: said[-2].get(k) for k in ('state', 'apart_mm', 'apart_feature')})
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
