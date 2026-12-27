"""Usage: check_one.py <folder of the old program> <folder of the new program> <new folder>. Made-up seeds only.
1 every other record has the same bytes and the acceptance the same words; 2 the new record is accepted, missing it is only named;
3 records that are not what the fit had are refused, first with the second computation left as it is, then with it changed the same way."""
import json
import shutil
import subprocess

from setup_test import *

K, W = check_records40, staged.wire
old, new, out = map(Path, sys.argv[1:4])
out.mkdir(parents=True)
J = lambda p: json.loads(p.read_bytes())
a, b = J(old / 'receipts.json'), J(new / 'receipts.json')
passed, ids = a['passed'], d.ids
names = sorted(p.name for p in old.iterdir() if p.name != 'receipts.json')
d.check('the records of the old program', len(names), 10 if passed else 7)
d.check('all of them have the same bytes with the new record beside them', [x for x in names if (old / x).read_bytes() != (new / x).read_bytes()], [])
d.check('one file more', sorted(p.name for p in new.iterdir() if p.name != 'receipts.json'), sorted(names + ['F_decision']))
b['handed']['receipts'].pop('F_decision')
d.check('state, streams and what is left: the same but for the new receipt', b, a)


def judge(folder, side='code'):
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / side / 'check_records40.py'), str(folder)], capture_output=True)
    return p.returncode, p.stdout.decode('utf-8').splitlines()


was, now = judge(old, 'before'), judge(new)
d.check('acceptance: the same code and the same lines as the old one on the old records', now, was)
d.check('last and first line', (now[1][-1], 'gate ' + ('passed' if passed else 'failed') in now[1][0]), ('F ACCEPTED, C ' + ('accepted' if passed else 'not due'), True))
code, lines = judge(old)
d.check('without the record: the same code, one HELD line more', (code, [x for x in lines if x not in was[1]], lines[-1]),
        (was[0], ['HELD F_decision: not stored. It is descriptive, no other record needs it, and nothing waits for it'], was[1][-1]))
(out / 'half').mkdir()
for x in names:
    shutil.copy(new / x, out / 'half' / x)
(out / 'half/F_decision').write_bytes((new / 'F_decision').read_bytes()[:-8])
v = K.verdict(out / 'half')
d.check('a torn record is refused, C stands', (v[0], v[1], v[2]), (1, ['F_decision: not readable, ' + ('ValueError' if passed else 'JSONDecodeError')], was[1][-1].split('C ')[1]))


def variant(name, change, seen=True, both=False):
    f = out / ''.join(c for c in name if c.isalnum() or c in ' _')
    f.mkdir()
    for x in names:
        shutil.copy(new / x, f / x)
    h, v = K.record((new / 'F_decision').read_bytes())
    v = {k: np.array(x) for k, x in v.items()}
    before = {k: x.copy() for k, x in v.items()}
    change(h, v)
    if both:
        v['second'] = np.column_stack([v[k] for k in ('projection', 'residual_N6', 'residual_S')])
    same = all(k in before and np.array_equal(v[k], before[k]) for k in v if k != 'second') and h == K.record((new / 'F_decision').read_bytes())[0]
    h['arrays'] = [[k, list(x.shape)] for k, x in v.items()]
    (f / 'F_decision').write_bytes(W(h) + b''.join(x.astype('<f8').tobytes() for x in v.values()))
    r = K.verdict(f)
    if same:
        print('       ' + name + ': changes nothing in this seed')
        return
    mine = bool(r[1]) and all(x.startswith('F_decision') for x in r[1])
    d.check(('refused: ' if seen else 'CANNOT be seen from the records alone: ') + name, (r[0], mine, r[2]), ((1, True, was[1][-1].split('C ')[1]) if seen else (0, False, 'accepted')))
    print('       named:', sorted({x.split(' in fold')[0][12:] for x in r[1]}))


def put(k, f):
    def change(h, v):
        v[k] = f(v)
    return change


if passed:
    t, p = K.record((new / 'F_statistics').read_bytes())[1], K.record((new / 'F_product').read_bytes())[1]
    x, v0 = K.record((new / 'F_decision').read_bytes())[0], K.record((new / 'F_decision').read_bytes())[1]
    can = v0['replaceable'] == 1
    n6 = K.record((new / 'F_acted').read_bytes())[1]['N6|F0'] == 1
    tau = [K.fields31.back(f['N6'])['tau'] for f in x['folds']]
    print('       thresholds: %d infinite, %d minus infinite, %d finite; N6 acts in %d of %d; one fit for N6 and S in %d folds' % (
        tau.count(np.inf), tau.count(-np.inf), sum(map(np.isfinite, tau)), n6.sum(), can.sum(), sum(f['N6']['alpha'] == f['S']['alpha'] for f in x['folds'])))
    print('       projection: %d positive, %d negative; largest difference of the two computations %.1e' % (
        (v0['projection'] > 0).sum(), (v0['projection'] < 0).sum(), np.abs(np.column_stack([v0[k] for k in ('projection', 'residual_N6', 'residual_S')]) - v0['second']).max()))
    fold = np.array([independent.fold(k) for k in ids])
    level = np.array([y if 0 < y < np.inf else 1e-6 for y in tau])[fold]
    most = max(int((can & (fold == a) & (p['W4'] != 0)).sum()) for a in range(5))
    print('       windows with a gain of N6 in the fold that has most:', most)

    def other_tau(h, v):
        h['folds'][0]['N6']['tau'] = 0.123

    def other_lam(h, v):
        h['folds'][1]['S']['lam'] = 0.123

    def mask(k):
        def change(h, v):
            v[k][np.flatnonzero(can)[0]] = 0
        return change
    gains = {'the gain of N6': p['W4'], 'the gain of S': p['W1'], 'the gain of CF0': t['C|F0'] - t['baseline'], 'a thousandth of the gain of N6': p['W4'] / 1000}
    fakes = {'projection is ' + k: put('projection', lambda v, y=y: y) for k, y in gains.items()}
    fakes.update({
        'projection is the gain of N6 and a tiny number where that is zero': put('projection', lambda v: np.where(can & (p['W4'] == 0), 1e-9, p['W4'])),
        'projection is the threshold and the gain of N6 on top': put('projection', lambda v: np.where(can, np.where(n6, level + .1 + np.abs(p['W4']), level / 2) * np.where(p['W4'] < 0, -1, 1), 0.)),
        'projection only where N6 acted': put('projection', lambda v: np.where(n6, v['projection'], 0.)),
        'projection of the next window': put('projection', lambda v: np.where(can, np.roll(v['projection'], 1), 0.)),
        'projection in mm per frame': put('projection', lambda v: v['projection'] * 1000 / 30),
        'projection without its sign': put('projection', lambda v: np.abs(v['projection'])),
        'projection with the other sign': put('projection', lambda v: -v['projection']),
        'the two lengths exchanged': lambda h, v: v.update(residual_N6=v['residual_S'], residual_S=v['residual_N6']),
        'length of S times its lam': put('residual_S', lambda v: v['residual_S'] * np.array([K.fields31.back(f['S'])['lam'] for f in x['folds']])[fold]),
        'length of N6 from the next window': put('residual_N6', lambda v: np.where(can, np.roll(v['residual_N6'], 1), 0.)),
        'another threshold in the header': other_tau, 'another lam in the header': other_lam,
        'one window told as not replaceable': mask('replaceable'), 'one window told as without an axis': mask('defined'),
        'one array more': lambda h, v: v.update(last=v['projection'])})
    for k, c in fakes.items():
        variant(k, c)
    # A sign, or numbers made to fit every flag, cannot be told from the records alone; the order of the gain can, from 12 windows of a fold on.
    blind = {'projection without its sign', 'projection with the other sign'}
    if most < 12:
        blind |= {'projection is the gain of N6 and a tiny number where that is zero', 'projection is the threshold and the gain of N6 on top'}
    print('---- the second computation is faked along')
    for k, c in fakes.items():
        variant(k + ' both', c, k not in blind, both=True)
else:
    h, v = K.record((new / 'F_decision').read_bytes())
    d.check('gate refused: header only', (sorted(h), v), (sorted(['arm', 'arrays', 'gate', 'index', 'seed', 'source', 'version']), {}))
sys.exit(d.done())
