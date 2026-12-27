"""The column Sdonor_choice of F_statistics (owner, 2026-12-24 22:42), on a finished made-up run. Test only. Supersedes donor_try45.py (kept): the two records of 2026-12-25 are
left out of the comparison with the older program, with_without49.py looks at them. Every act has to
refuse every other replacement of the menu, not only the next one and that of S; made-up data where S and S_donor never act with different indices has no window for the latter.
  same     every other record, the other arrays of F_statistics and the joint files against those the delivered program wrote from the same data, byte for byte
  meaning  the donor of each window; among the replacements of the donor the one with the largest predicted gain for the window itself, that is with the predicted residual of the
           RECEIVING window; and the gain it gives, worked out here once more from the definitions: the stored index has to be that replacement, the first of equal ones, and
           the gain that of the stored total. No other replacement of the menu may fit
  refused  records whose column is missing, not whole or not what the fit chose, given to check_records42.py: refused, and the column is named;
           a fit that has no such choice: F_statistics cannot be written, and the acceptance says that it is absent
Usage: donor_try50.py <data folder> <root of a finished run> <root of the same run by the delivered program> <new folder>"""
import json
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import check_records42 as K
import direct41 as D
import staged_r11 as staged
from fit29 import cl298_core

DATA, RUN, OLD, OUT = (Path(x).resolve() for x in sys.argv[1:5])
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
LOG, NEW, ALL = [], 'Sdonor_choice', dict(seen=0, ties=0, S=0, others=[])


def check(name, got, want):
    LOG.append(got == want)
    print('ok  ' if LOG[-1] else 'FAIL', name, '\n       observed', str(got)[:500], '\n       expected', str(want)[:500], flush=True)


def records(root, seed):
    return {p.name: p for f in J(root / ('admin/HANDED_%d.json' % seed))['folders'] for p in Path(f).iterdir() if '.' not in p.name}


def same(seed):
    there, old = {k: p for k, p in records(RUN, seed).items() if k not in ('F_gain', 'F_pick')}, records(OLD, seed)
    check('%d the same records, and only F_statistics with other bytes' % seed, (sorted(there) == sorted(old), [k for k in old if old[k].read_bytes() != there[k].read_bytes()]), (True, ['F_statistics']))
    (h, v), (g, w) = (K.record(x['F_statistics'].read_bytes()) for x in (there, old))
    check('%d F_statistics: the header differs in the list of arrays, which has one more at its end, and in one sentence more about it' % seed,
          (sorted(k for k in set(h) | set(g) if h.get(k) != g.get(k)), h['arrays'][:-1] == g['arrays'], h['arrays'][-1], h['arms'].startswith(g['arms'] + '; Sdonor_choice = ')),
          (['arms', 'arrays'], True, [NEW, [len(v['baseline'])]], True))
    n = len(there['F_statistics'].read_bytes().partition(b'\n')[2]) - 8 * len(v['baseline'])
    check('%d F_statistics: the bytes of all the old arrays' % seed, there['F_statistics'].read_bytes().partition(b'\n')[2][:n] == old['F_statistics'].read_bytes().partition(b'\n')[2], True)
    return h, v


def caught(seed):
    """The registered fit once more, by the plain loader of direct41, with the objects it scored with."""
    box, right = {}, cl298_core.score_ext

    def keeping(dev, X, Y0, E, acts, donor, *a, **k):
        box.update(dev=dev, acts=acts, donor=donor, E=E, port=k['_debug'])
        box['fit'] = right(dev, X, Y0, E, acts, donor, *a, **k)
        return box['fit']
    cl298_core.score_ext = keeping
    try:
        D.one(str(DATA), str(RUN), str(OUT / ('again_%d' % seed)), seed, False)
    finally:
        cl298_core.score_ext = right
    return NS(**box)


def donors(dev):
    """Among the windows with an input to replace, in the same speed tier: sorted by speed, then name, the nearest in that order, the lower one first."""
    tier = [0 if v < .5 else 1 if v < 5 else 2 for v in dev.v0]
    out = np.full(dev.n, -1)
    for t in set(tier):
        row = sorted((i for i in range(dev.n) if tier[i] == t and dev.repl[i]), key=lambda i: (1. + abs(float(dev.v0[i])), dev.window_id[i].encode()))
        for at, i in enumerate(row):
            out[i] = row[at - 1] if at else row[1] if len(row) > 1 else -1
    return out


long = lambda x: 1000 * np.hypot(x[..., 0], x[..., 1]).mean(-1)


def meaning(seed, h, v):
    z = caught(seed)
    dev, mine = z.dev, donors(z.dev)
    check('%d the donor of every window, worked out from speeds and names' % seed, int((mine != z.donor).sum()), 0)
    chosen = {r['outer_fold']: r['chosen'] for r in h['choices']['Sdonor|F0']}
    at, gain, ties, best, wrong, asked = [], [], 0, 0, {'any other replacement': 0, 'the column of S': 0}, {'any other replacement': 0, 'the column of S': 0}
    should = []
    for i in np.flatnonzero(mine >= 0):
        d, c = mine[i], chosen[int(dev.fold[i])]
        Y = z.acts[d]['Y']
        move = Y[z.acts[d]['kind'] == 2] - Y[np.flatnonzero(z.acts[d]['kind'] == 0)[0]]          # each replacement of the donor against its own S0
        prior = c['lam'] * z.port['BASEB'][c['alpha']][int(dev.fold[i])][i]
        guess, j = long(prior) - long(move + prior), int(v[NEW][i])
        if dev.repl[i] and guess.max() > K.fields31.back(c['tau']):
            should.append(int(i))
        if j < 0:
            continue
        ties += int((guess > guess.max() - 1e-9).sum() > 1)
        best += j == int(np.flatnonzero(guess > guess.max() - 1e-9)[0])
        real = long(z.port['Rout'][i]) - long(move + z.port['Rout'][i])
        told = v['Sdonor|F0'][i] - v['baseline'][i]
        at.append(int(i)), gain.append(abs(real[j] - told))
        s, other = int(v['S_choice'][i]), np.abs(move - move[j]).reshape(len(move), -1).max(1) > 0           # the other replacements, not the same trajectory twice
        off = np.abs(real - told) > 1e-9
        ALL['others'].append(int(other.sum()))
        asked['any other replacement'] += int(other.sum())
        wrong['any other replacement'] += int((other & off).sum())
        if 0 <= s < len(real) and other[s]:
            asked['the column of S'] += 1
            wrong['the column of S'] += bool(off[s])
    print('       %d S_donor acts in %d of %d windows that can; windows with an equal best %d; largest distance of a gain %.1e mm; menus of the donors up to %d' % (
        seed, len(at), dev.repl.sum(), ties, max(gain, default=0), max(len(x['kind']) for x in z.acts.values())))
    print('       %d another index has a gain to compare in' % seed, asked, 'cases and does not fit in', wrong)
    ALL.update(seen=ALL['seen'] + len(at), ties=ALL['ties'] + ties, S=ALL['S'] + asked['the column of S'])
    check('%d the windows with an index are exactly those whose best predicted gain is above the threshold of the fold' % seed, at, should)
    check('%d the stored index is the first of the best replacements of the donor, and its gain is that of the stored total' % seed, (best, sum(x < 1e-9 for x in gain)), (len(at),) * 2)
    check('%d the other windows hold -1 and have the gain of C-eval' % seed, (sorted(set(v[NEW][v[NEW] < 0])), bool((v['Sdonor|F0'] == v['baseline'])[v[NEW] < 0].all())), ([-1.], True))
    check('%d no other replacement of the menu fits, in any act' % seed, wrong, asked)
    return z


FAKES = {
    'one value that is no number': lambda v, f: f(NEW, np.where(np.arange(len(v[NEW])) == 3, np.nan, v[NEW])),
    'one window short': lambda v, f: f(NEW, v[NEW][:-1]),
    'the choices of S in its place': lambda v, f: f(NEW, v['S_choice']),
    'nothing chosen anywhere': lambda v, f: f(NEW, np.full(len(v[NEW]), -1.)),
    'one act told as none': lambda v, f: f(NEW, np.where(np.arange(len(v[NEW])) == np.flatnonzero(v[NEW] >= 0)[0], -1., v[NEW])),
    'an index no menu has': lambda v, f: f(NEW, np.where(v[NEW] >= 0, 5000., -1.)),
    'an index that is not whole': lambda v, f: f(NEW, np.where(v[NEW] >= 0, v[NEW] + .5, -1.)),
    'the column under another name': lambda v, f: (f('donor_choice', v[NEW]), v.pop(NEW))}


def refused(seed, z):
    there, old = records(RUN, seed), records(OLD, seed)

    def folder():
        x = OUT / ('%d_%d' % (seed, len(list(OUT.iterdir()))))
        x.mkdir()
        for k, p in there.items():
            if k != 'F_statistics':
                shutil.copy(p, x / k)
        return x

    def judge(name, x, words, only=True):
        r = K.verdict(x)
        check('%d refused, and named: %s' % (seed, name), (r[0], any(words in w for w in r[1]), all('F_statistics' in w or NEW in w for w in r[1])), (1, True, True))
        print('      ', sorted(set(r[1]))[:4])
    x = folder()
    shutil.copy(there['F_statistics'], x / 'F_statistics')
    r = K.verdict(x)
    check('%d as it is: accepted' % seed, (r[0] in (0, 3), r[1]), (True, []))
    x = folder()
    shutil.copy(old['F_statistics'], x / 'F_statistics')
    judge('the record of the delivered program, without the column', x, 'F_statistics: arrays, ' + NEW)
    h0, v0 = K.record(there['F_statistics'].read_bytes())
    for name, change in FAKES.items():
        h, v, x = json.loads(json.dumps(h0)), {k: np.array(w) for k, w in v0.items()}, folder()
        change(v, v.__setitem__)
        h['arrays'] = [[k, list(w.shape)] for k, w in v.items()]
        (x / 'F_statistics').write_bytes(D.canon(h) + b''.join(w.astype('<f8').tobytes() for w in v.values()))
        judge(name, x, NEW)
    v = dict(v0, **{NEW: np.where(v0[NEW] >= 0, 0, -1.)})
    x = folder()
    (x / 'F_statistics').write_bytes(D.canon(h0) + b''.join(w.astype('<f8').tobytes() for w in v.values()))
    print('       %d what the acceptance cannot see, as its text says: every act put to the first replacement ->' % seed, K.verdict(x)[:2])
    # The fit gives no such choice: two tries, nothing under the name of a record, and the others are not touched.
    x, told = folder(), []
    out = NS(seed=seed, index=h0['index'], receipts={'F': h0['source']}, unrecorded={}, gate=None, product=NS(gate=h0['gate']))
    fit = NS(**{k: w for k, w in vars(z.fit).items() if k != 'donor_choice'})

    class Try(D.Plain):
        def __init__(self, at):
            self.folder = Path(at)

        def begin_exclusive(self, seed, arm):
            told.append('begun')
            return super().begin_exclusive(seed, arm)

        def failed(self, *a):
            told.append(a)
    right, staged.fields31.table = staged.fields31.table, lambda g: h0['table']
    try:
        staged.keep(out, Try(x), 'F_statistics', lambda: staged.statistics_record(out, NS(fit=fit)))
    finally:
        staged.fields31.table = right
    check('%d a fit without the choice: tried twice, nothing written, both names in unrecorded' % seed, (told, out.unrecorded, 'F_statistics' in out.receipts),
          ([(seed, 'F_statistics', 'AttributeError'), (seed, 'F_statistics_2', 'AttributeError')], {'F_statistics': 'AttributeError', 'F_statistics_2': 'AttributeError'}, False))
    judge('and the acceptance then', x, 'F_statistics: absent')


def joint(root):
    return Path(J(sorted((root / 'admin').glob('JOINT_step_*'))[-1])['folder'])


for seed in D.SEEDS:
    refused(seed, meaning(seed, *same(seed)))
a, b = ({p.name: p.read_bytes() for p in joint(r).iterdir()} for r in (RUN, OLD))
check('joint files: the same names, the same bytes, the exit record apart', (sorted(a) == sorted(b), [k for k in a if a[k] != b[k]]), (True, ['MTR_F_EXIT.json']))
x, y = json.loads(a['MTR_F_EXIT.json']), json.loads(b['MTR_F_EXIT.json'])
check('the exit records differ in the time only', sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k)), ['at_ns'])
check('no word of the column in the joint files', [k for k, t in a.items() if NEW.encode() in t], [])
check('the three seeds together: S_donor acts somewhere, and every act had other replacements to refuse', (ALL['seen'] > 0, min(ALL['others'], default=0) > 0), (True, True))
print('       other replacements refused per act: from', min(ALL['others']), 'to', max(ALL['others']), '| acts in which the column of S names another one:', ALL['S'])
print('       windows with an equal best, all seeds', ALL['ties'])
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
