"""What the run before 06 gave (pre06_53.py), against what mainline's note 6bcb8c2f asks. Made-up truths; no label was opened and none is here.
  1  the bands of W4 and W2 of 06, by fit29.joint.band on the 20,000 draws of the read, and once more by another way (counts instead of rows, the two-pass quantile of fit29.dual):
     planted, both above zero; blank, both with zero inside
  2  F_gain and F_pick are there in both; the gain at the place S chose is W1 of the window within 1e-7 mm; beside it, from the truth file and the kept rows and without any function
     of the programs, the gain of EVERY replacement against C-eval, with C-eval got back from F_gain itself where that is not possible: see gains()
  3  the acceptance: its exit code, its last line, and every line that names F_gain or F_pick (there is one only where something is wrong or absent)
  4  the hours of each step
The last line says how many of the asked things do not hold. Usage: read53.py <folder of pre06_53.py> <kept rows of 06> [<file for the numbers, new>]"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import common41 as c
import try53
from fit29 import dual, joint
from read53_records import last, record

J = lambda p: json.loads(Path(p).read_bytes())
BAD = []


def ask(name, seen, want):
    ok = seen == want
    BAD.extend([] if ok else [name])
    print('  ok  ' if ok else '  BAD ', name, '| observed', seen, '| expected', want)


def gains(D, y, table, first, size):
    """From the definition, for every replacement of every window: J(S0 - c, y) - J(V - c, y) in mm. c is C-eval, the median of S0 - y over the replaceable windows of the other
    four folds in the same tenth of the speed; worked out here."""
    E, can = D.S0 - y, D.L >= 1
    shift = np.empty_like(E)
    for a in range(5):
        t = np.flatnonzero(can & (D.fold != a))
        cut = np.quantile(D.v[t], np.arange(1, 10) / 10)
        layer = np.searchsorted(cut, D.v, side='right')
        for k in range(10):
            m = (D.fold == a) & (layer == k)
            if m.any():
                shift[m] = np.median(E[t[layer[t] == k]], axis=0)
    worst = 0.
    for i in np.flatnonzero(can):
        r = E[i] - shift[i]
        g = 1000 * (np.hypot(*r.T).sum() - np.hypot(*(r + D.menus[i] - D.S0[i]).transpose(2, 0, 1)).sum(1)) / 30
        worst = max(worst, float(np.abs(g - table[first[i]:first[i] + size[i]]).max()))
    return worst, 1000 * (np.linalg.norm(E, axis=2) - np.linalg.norm(E - shift, axis=2)).mean(1)


base, D = Path(sys.argv[1]).resolve(), try53.load(sys.argv[2])
made, draws, numbers = J(base / 'MADE.json'), c.registered(D.n), {}
print('design', made['design'], '| windows', D.n, '| with a replacement', int((D.L >= 1).sum()))
for which in ('planted', 'blank'):
    print('==', which, '| planted:', made[which]['items'], '| truth', made[which]['truth'][:16])
    root = base / which / 'root'
    admin = root / 'admin'
    ask('the stops', [p.name for p in sorted(admin.glob('HOLD_*'))], [])
    codes = {p.stem[5:]: J(p) for p in sorted(admin.glob('EXIT_*.json'))}
    ask('the exits', {k: v['rc'] for k, v in codes.items()}, dict({'prelabel_%d_01' % s: 0 for s in c.SEEDS}, **{'20261006_01': 0}))
    for k, v in codes.items():
        print('       ', k, 'ended', v['at'], '| %.0f min' % (v['seconds'] / 60), '| peak', v['peak_mb'], 'MB')
    if not (admin / 'HANDED_20261006.json').exists():
        ask('06 is handed over', False, True)
        continue
    folders = J(admin / 'HANDED_20261006.json')['folders']
    check = [J(p) for p in sorted(admin.glob('CHECK_20261006_*.json'))][-1]
    ask('acceptance', (check['rc'], check['out'].splitlines()[-1]), (0, 'F ACCEPTED, C accepted'))
    ask('lines of the acceptance that name F_gain or F_pick', [x for x in check['out'].splitlines() if 'F_gain' in x or 'F_pick' in x], [])
    got = {a: last(folders, a) for a in ('F_product', 'F_statistics', 'F_acted', 'F_gain', 'F_pick')}
    ask('the two records are there, at the first try', [got[a].name if got[a] else None for a in ('F_gain', 'F_pick')], ['F_gain', 'F_pick'])
    if None in got.values():
        continue
    (hp, p), (_, s), (_, x), (hg, g), (hk, k) = (record(got[a]) for a in ('F_product', 'F_statistics', 'F_acted', 'F_gain', 'F_pick'))
    two = dual.second(np.column_stack((p['W4'], p['W2'], p['W1'])), draws)
    band = {w: joint.band(p[w], draws) for w in ('W4', 'W2', 'W1')}
    ask('the band by another way, largest difference below 1e-9 mm', bool(np.abs(two - np.array(list(band.values()))).max() < 1e-9), True)
    for w in ('W4', 'W2', 'W1'):
        print('        %s %.4f mm, band %.4f to %.4f' % (w, *band[w]))
    for w in ('W4', 'W2'):
        where = 'above zero' if band[w][1] > 0 else 'below zero' if band[w][2] < 0 else 'zero inside'
        ask(w, where, 'above zero' if which == 'planted' else 'zero inside')
    size = g['replacements'].astype(int)
    first, at, j = np.cumsum(size) - size, np.flatnonzero(x['S|F0'] == 1), s['S_choice'].astype(int)
    ask('replacements of each window as in the menus', bool(np.array_equal(size, [len(m) for m in D.menus])) and len(g['gain']) == size.sum(), True)
    off = np.abs(g['gain'][first[at] + j[at]] - p['W1'][at])
    ask('F_gain at the place S chose against W1: within 1e-7 mm', bool(len(at) and off.max() <= 1e-7), True)
    print('        windows compared', len(at), '| largest difference %.2e mm' % off.max(), '| W1 where S did not act, largest', float(np.abs(np.delete(p['W1'], at)).max()))
    with np.load(base / which / 'MADE_UP_TRUTH.npz') as z:
        y = z['y']
    worst, ceval = gains(D, y, g['gain'], first, size)
    ask('F_gain of every replacement against the definition, worked out anew: within 1e-7 mm', worst <= 1e-7, True)
    print('        replacements', len(g['gain']), '| largest difference %.2e mm' % worst, '| the gain of C-eval itself against F_statistics %.2e mm' % np.abs(ceval - s['baseline']).max())
    ask('F_pick: twenty draws or none, item 12a comes out again in every window', (sorted(set(k['draws'])) in ([20.], [0., 20.]), hk['item_12a']['same_mean'] == hk['item_12a']['windows'] > 0), (True, True))
    print('        windows with draws', hk['item_12a']['windows'], '| draws with a winner %d of %d' % ((k['pick'] >= 0).sum(), k['draws'].sum()))
    print('        acted: N6 %d, S %d of %d' % (x['N6|F0'].sum(), len(at), x['replaceable'].sum()), '| error of S0 %.1f mm' % p['errors'].mean())
    numbers[which] = dict(band={w: list(b) for w, b in band.items()}, acted=dict(N6=int(x['N6|F0'].sum()), S=len(at)), gain_at_choice=float(off.max()), gain_all=worst)
print('NOT AS ASKED', len(BAD), BAD)
if len(sys.argv) > 3:
    with open(sys.argv[3], 'x') as f:
        json.dump(numbers, f, indent=1)
sys.exit(1 if BAD else 0)
