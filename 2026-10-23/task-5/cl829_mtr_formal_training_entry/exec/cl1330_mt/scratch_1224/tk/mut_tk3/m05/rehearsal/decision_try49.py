"""Supersedes decision_try43.py (kept): F_gain and F_pick (2026-12-25) are in its list of names. F_decision against other sources, on a finished made-up run. Test only. Supersedes decision_try42.py (kept): the run of the version before last was moved to
another drive, and its hand-over names the old place, so every folder is looked for below the root that is given; F_statistics has one column more than there.
  again    the projection of N6 and the two lengths worked out once more by a copy of fit29/independent.py in memory, which keeps what it scores with
  before   the other records and the joint files against those of the version before last (staged_r10) from the same data, byte for byte
  refused  records that are not what the fit had, given to check_records42.py; and a window whose annotation and set in hand contradict each other
Usage: decision_try49.py <data folder> <root of a finished run> <root of the same run by staged_r10> <new folder>"""
import inspect
import json
import shutil
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import check_records42 as K
import direct41 as D
from fit29 import independent, main

DATA, RUN, OLD, OUT = (Path(x).resolve() for x in sys.argv[1:5])
OUT.mkdir()
J, H = lambda p: json.loads(Path(p).read_bytes()), lambda b: sha256(b).hexdigest()
LOG = []


def check(name, got, want):
    LOG.append(got == want)
    print('ok  ' if LOG[-1] else 'FAIL', name, '\n       observed', str(got)[:500], '\n       expected', str(want)[:500], flush=True)


def below(root, f):
    """The folder f of a hand-over, below root wherever the run now lies."""
    parts = Path(f).parts
    return root.joinpath(*parts[len(parts) - parts[::-1].index('root'):])


def records(root, seed):
    return {p.name: p for f in J(root / ('admin/HANDED_%d.json' % seed))['folders'] for p in below(root, f).iterdir()}


def keeping():
    """independent.fit_view() that also keeps, for the outer fold a window belongs to, the projection and the length of every alpha."""
    text = inspect.getsource(independent.fit_view)
    for a, b in (('                    pred=hats[a][ii]\n', "                    pred=hats[a][ii]\n                    if inner==outer:KEPT[int(i),a]=[0.,length(pred),0]\n"),
                 ('                        check(math.isfinite(proj))\n', "                        check(math.isfinite(proj))\n                        if inner==outer:KEPT[int(i),a][::2]=[proj,1]\n")):
        assert text.count(a) == 1
        text = text.replace(a, b)
    env = dict(vars(independent), KEPT={})
    exec(compile(text, 'fit_view, keeping', 'exec'), env)
    return env


def again(seed):
    """From the ledgers of the made-up data by the plain loader of direct41, so through no module of the entry."""
    parts, env, seen = D.made(DATA), keeping(), []
    ms = D.load(parts)
    z = D.opened(parts['labels']['seeds'][str(seed)]['truth']['path'], parts['labels']['seeds'][str(seed)]['truth']['sha256'])
    y = z['y'].astype(float)
    fit = J(parts['tables'][str(seed)]['fit']['path'])
    right = independent.fit_view

    def view(*a, **k):
        seen.append((env['KEPT'], env['fit_view'](*a, **k)))
        return seen[-1][1]
    independent.fit_view = view
    try:
        D.one(str(DATA), str(RUN), str(OUT / ('again_%d' % seed)), seed, False)
    finally:
        independent.fit_view = right
    kept, reference = seen[-1]
    n = len(ms)
    out, f = {k: np.zeros(n) for k in ('projection', 'residual_N6_mm', 'residual_S_mm', 'axis')}, [independent.fold(m.sid) for m in ms]
    for i in range(n):
        if (i, independent.ALPHA[0]) in kept:
            six, s = reference['parameters']['N6', f[i]], reference['parameters']['S', f[i]]
            out['projection'][i], out['residual_N6_mm'][i], out['axis'][i] = kept[i, six[0]]
            out['residual_S_mm'][i] = kept[i, s[0]][1]
    return out, reference


FAKES = {}


def fake(name):
    def add(f):
        FAKES[name] = f
    return add


fake('the gain of N6 in place of the projection')(lambda h, v, p: v.update(projection=np.array(p['W4'])))
fake('the gain of N6 in m')(lambda h, v, p: v.update(projection=p['W4'] / 1000))
fake('the projection only where N6 acted')(lambda h, v, p: v.update(projection=np.where(p['n6'], v['projection'], 0.)))
fake('the projection of the next window')(lambda h, v, p: v.update(projection=np.where(v['axis'] == 1, np.roll(v['projection'], 1), 0.)))
fake('the projection in mm')(lambda h, v, p: v.update(projection=v['projection'] * 1000))
fake('the threshold of another fold')(lambda h, v, p: h['chosen']['N6'].__setitem__(slice(None), [dict(x, tau=y['tau']) for x, y in zip(h['chosen']['N6'], h['chosen']['N6'][1:] + h['chosen']['N6'][:1])]))
fake('another lambda of S')(lambda h, v, p: h['chosen']['S'][1].update(lam=.123))
fake('one window told as without an axis')(lambda h, v, p: v['axis'].__setitem__(int(np.flatnonzero(v['axis'])[0]), 0.))
fake('one window told as not replaceable')(lambda h, v, p: v['replaceable'].__setitem__(int(np.flatnonzero(v['replaceable'])[0]), 0.))
fake('the length of N6 taken from the next window')(lambda h, v, p: v.update(residual_N6_mm=np.where(v['replaceable'] == 1, np.roll(v['residual_N6_mm'], 1), 0.)))
fake('the length of S times its lambda')(lambda h, v, p: v.update(residual_S_mm=v['residual_S_mm'] * np.array([x['lam'] for x in h['chosen']['S']])[v['fold'].astype(int)]))
fake('one array more')(lambda h, v, p: v.update(last=v['projection']))


def refused(seed):
    there = records(RUN, seed)
    h0, v0 = K.record(there['F_decision'].read_bytes())
    p = K.record(there['F_product'].read_bytes())[1]
    p = dict(W4=np.array(p['W4']), n6=K.record(there['F_acted'].read_bytes())[1]['N6|F0'] == 1)
    names = [k for k in there if K.latest.__name__ and not k.startswith('F_decision') and '.' not in k]
    for name, change in FAKES.items():
        folder = OUT / ('%d_%d' % (seed, len(list(OUT.iterdir()))))
        folder.mkdir()
        for k in names:
            shutil.copy(there[k], folder / k)
        h, v = json.loads(json.dumps(h0)), {k: np.array(x) for k, x in v0.items()}
        change(h, v, p)
        same = h == h0 and list(v) == list(v0) and all(np.array_equal(v[k], v0[k]) for k in v)
        h['arrays'] = [[k, list(x.shape)] for k, x in v.items()]
        (folder / 'F_decision').write_bytes(D.canon(h) + b''.join(x.astype('<f8').tobytes() for x in v.values()))
        r = K.verdict(folder)
        if same:
            print('      ', name, 'changes nothing in this seed')
        else:
            check('%d refused: %s' % (seed, name), (r[0], bool(r[1]) and all('F_decision' in x for x in r[1])), (1, True))
            print('      ', sorted({x[12:] for x in r[1]})[:3])


for seed in D.SEEDS:
    there, old = records(RUN, seed), records(OLD, seed)
    _, v = K.record(there['F_decision'].read_bytes())
    mine, reference = again(seed)
    can = v['replaceable'] == 1
    off = {k: float(np.abs(mine[k] - v[k]).max()) for k in mine}
    print('       %d largest distances' % seed, off, '| projections %d positive %d negative | N6 acts in %d of %d windows that can' % (
        (v['projection'] > 0).sum(), (v['projection'] < 0).sum(), reference['acted']['N6'].sum(), can.sum()))
    check('%d the second calculation gives the same: projection to 1e-9 m, lengths to 1e-7 mm, axis' % seed, (off['projection'] < 1e-9, off['residual_N6_mm'] < 1e-7, off['residual_S_mm'] < 1e-7, off['axis']), (True, True, True, 0.))
    check('%d records of the version before last (r10), all but the one that gained a column with the same bytes' % seed, ([k for k, p in old.items() if '.' not in k and (k not in there or p.read_bytes() != there[k].read_bytes())], sorted(set(there) - set(old))), (['F_statistics'], ['F_decision', 'F_gain', 'F_pick']))
    refused(seed)


def joint(root):
    return below(root, J(sorted((root / 'admin').glob('JOINT_step_*'))[-1])['folder'])


a, b = ({p.name: p.read_bytes() for p in joint(r).iterdir()} for r in (RUN, OLD))
check('joint files: the same names, the same bytes, the exit record apart', (sorted(a) == sorted(b), [k for k in a if a[k] != b[k]]), (True, ['MTR_F_EXIT.json']))
x, z = json.loads(a['MTR_F_EXIT.json']), json.loads(b['MTR_F_EXIT.json'])
check('the exit records differ in the time only', sorted(k for k in set(x) | set(z) if x.get(k) != z.get(k)), ['at_ns'])
check('no word of the new record in the joint files', [k for k, t in a.items() if b'F_decision' in t or b'residual_N6' in t], [])


class Stop(Exception):
    pass


text = inspect.getsource(main.summarize_one)
check('the reader compares the word of the source with the set in hand', text.count('need(m.has_annotation is (m.selected_ids is not None))'), 1)
for has, chosen, want in ((True, frozenset(), 'on'), (False, None, 'on'), (True, None, 'stop'), (False, frozenset(), 'stop'), (1, frozenset(), 'stop')):
    m = D.NS(sid='a', superset_index=0, ego='e', slots=('e',), has_annotation=has, selected_ids=chosen)
    reduce, compare = main.native.reduce_window, main.independent.compare_indices

    def reached(*_):
        raise Stop
    main.native.reduce_window, main.independent.compare_indices = reached, lambda *_: None
    try:
        main.summarize_one('MTR', 20261006, ('a',), (0,), [(m, None, None, None, None)], None, (0, 0), np.zeros((1, 1)), None, None)
    except Stop:
        got = 'on'
    except ValueError:
        got = 'stop'
    finally:
        main.native.reduce_window, main.independent.compare_indices = reduce, compare
    check('has an annotation: %s, set in hand: %s' % (has, chosen), got, want)
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
