"""Review only. What donor_try43.meaning(), check_records42.verdict() and one_passes43.told() let through, on the made-up run plain_04.
Reads plain_03, plain_04, varied_ppp and program text; writes only below its own folder.
Usage: probe_tests.py <new folder name> <seed> [...]"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
from pathlib import Path

for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
import numpy as np

ME = Path(__file__).resolve().parent
ROOT = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
R, V = ROOT / 'first_read_s_donor', ROOT / 'scratch_1224/w/run41/v2'
OUT = ME / sys.argv[1]
SEEDS = [int(x) for x in sys.argv[2:]]
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---- which programs made the two runs
for name, code in (('plain_03', ROOT / 'first_read_final/code'), ('plain_04', R / 'code')):
    pins = json.loads((V / name / 'root/admin/RELEASE.json').read_bytes())['code']
    off = [k for k, h in pins.items() if not (code / k).is_file() or H(code / k) != h]
    print(name, 'programs in its release', len(pins), '| not the bytes of', code.parent.name, ':', off)

src = (R / 'rehearsal/donor_try43.py').read_text('utf-8')
head, _, tail = src.partition('\nfor seed in D.SEEDS:\n    refused(')
assert tail
sys.argv = ['donor_try43.py', str(V / 'varied_ppp'), str(V / 'plain_04/root'), str(V / 'plain_03/root'), str(OUT)]
env = dict(__name__='donor_try43_head', __file__=str(R / 'rehearsal/donor_try43.py'))
exec(compile(head, 'donor_try43 head', 'exec'), env)
K, NEW, LOG, long = env['K'], env['NEW'], env['LOG'], env['long']
real_caught = env['caught']


def quiet(f, *a):
    at = len(LOG)
    with contextlib.redirect_stdout(io.StringIO()) as t:
        try:
            f(*a)
        except Exception as e:
            return 'stops: %s %s' % (type(e).__name__, e)
    return 'passes, %d checks' % (len(LOG) - at) if all(LOG[at:]) else 'fails: ' + ' / '.join(x[5:75] for x in t.getvalue().splitlines() if x.startswith('FAIL'))


for seed in SEEDS:
    with contextlib.redirect_stdout(io.StringIO()):
        h, v = env['same'](seed)
        z = real_caught(seed)
    env['caught'] = lambda s, z=z: z
    v = {k: np.array(x) for k, x in v.items()}
    j, s = v[NEW], v['S_choice']
    acts = np.flatnonzero(j >= 0)
    print('\n==', seed, 'windows', len(j), 'S_donor acts in', len(acts))
    print('stored column is that of the fit made again:', np.array_equal(j, z.fit.donor_choice), '| as it is, meaning()', quiet(env['meaning'], seed, h, v))
    chosen = {r['outer_fold']: r['chosen'] for r in h['choices']['Sdonor|F0']}
    donor = env['donors'](z.dev)
    above, own, compared, rows = 0, 0, 0, []
    for i in np.flatnonzero(z.dev.repl):
        d, a = donor[i], int(z.dev.fold[i])
        if d < 0:
            print('  a window that can, without a donor:', i)
            continue
        Y, kind, c = z.acts[d]['Y'], z.acts[d]['kind'], chosen[a]
        move = Y[kind == 2] - Y[np.flatnonzero(kind == 0)[0]]
        prior, theirs = (c['lam'] * z.port['BASEB'][c['alpha']][a][q] for q in (i, d))
        g = long(prior) - long(move + prior)
        above += int((g.max() > K.fields31.back(c['tau'])) != (j[i] >= 0))
        if j[i] >= 0:
            other = int(np.argmax(long(theirs) - long(move + theirs)))
            own += other == int(j[i])
            compared += 0 <= s[i] < len(move)
            rows.append((int(i), int(d), int(j[i]), int(s[i]), len(move), other))
    print('windows whose score and threshold say other than the column:', above)
    print('acts whose index is also the best for the predicted residual of the donor itself:', own, 'of', len(acts))
    print('acts where the negative control "the column of S" compares a gain at all (S has an index inside that menu):', compared, 'of', len(acts))
    print('  (window, donor, stored, S_choice, menu of the donor, best by the donor\'s own residual)', rows[:9])

    def with_(change):
        w = dict(v, **{NEW: j.copy()})
        change(w[NEW])
        return w
    off = np.flatnonzero((j < 0) & (z.dev.repl))
    most = max(r['rows'] - 1 - r['order_rows'] for r, _ in K.journal(env['records'](env['RUN'], seed)['F'].read_bytes(), [], 'F')[1])
    cases = {
        'every act one place on': lambda x: x.__setitem__(acts, j[acts] + 1),
        'the last act one place on': lambda x: x.__setitem__(acts[-1], j[acts[-1]] + 1),
        'a window without an act is no number': lambda x: x.__setitem__(off[0], np.nan),
        'the last act told as none': lambda x: x.__setitem__(acts[-1], -1),
        'the last act: index = the length of the longest menu (%d)' % most: lambda x: x.__setitem__(acts[-1], most),
        'the last act: the last index of the longest menu': lambda x: x.__setitem__(acts[-1], most - 1),
        'a window without an act has index 0': lambda x: x.__setitem__(off[0], 0),
        'every act 0': lambda x: x.__setitem__(acts, 0)}
    there = env['records'](env['RUN'], seed)
    for q, (name, change) in enumerate(cases.items()):
        w = with_(change)
        x = OUT / ('v_%d_%d' % (seed, q))
        x.mkdir()
        for k, p in there.items():
            if k != 'F_statistics':
                shutil.copy(p, x / k)
        (x / 'F_statistics').write_bytes(env['D'].canon(h) + b''.join(np.asarray(w[k]).astype('<f8').tobytes() for k, _ in h['arrays']))
        r = K.verdict(x)
        print('  %-62s meaning(): %s | acceptance: %s %s' % (name, quiet(env['meaning'], seed, h, w), r[0], r[1][:2]))
        shutil.rmtree(x)

    # an equal best: the donor's menu gets a copy of the chosen replacement behind the last one; the column tells the copy, not the first
    i = int(acts[0])
    d = int(donor[i])
    keep = z.acts[d]
    row = np.flatnonzero(keep['kind'] == 2)[int(j[i])]
    z.acts[d] = dict(keep, Y=np.concatenate((keep['Y'], keep['Y'][row:row + 1])), kind=np.append(keep['kind'], 2))
    w = with_(lambda x: x.__setitem__(i, int((keep['kind'] == 2).sum())))
    print('  the later of two equal best replacements in the column:', quiet(env['meaning'], seed, h, w))
    z.acts[d] = keep

    # no act at all: what the two main checks of meaning() then say
    w = dict(v, **{NEW: np.full(len(j), -1.), 'Sdonor|F0': v['baseline'].copy()})
    print('  S_donor acts nowhere (column -1, gains of C-eval):', quiet(env['meaning'], seed, h, w))

# ---- told()
sys.path.insert(0, str(R / 'rehearsal'))
for name in ('one_passes43', 'one_passes44'):
    m = __import__(name)
    with contextlib.redirect_stdout(io.StringIO()) as t:
        bad = m.told(Path('D:/there_is_no_such_root'), [0, 0], ['prelabel', '20261006'])
    print('\n', name, 'told() after "prelabel 20261006", both 0, with a root that does not exist: failed', bad, '| printed', t.getvalue().strip())
