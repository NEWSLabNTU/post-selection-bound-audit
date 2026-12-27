"""Supersedes read53.py (kept): the pinned list, the number of windows and the design are asked for; a value that is no number is a fault; the bands are judged first and also when a
record is missing; S acting nowhere does not break it off; repairs the program did by itself are named; W1 without an act and the gain of C-eval are asked, not only printed.
What the run before 06 gave (pre06_53.py), against what mainline's note 6bcb8c2f asks. Made-up truths; no label was opened and none is here.
  1  the bands of W4 and W2 of 06, by fit29.joint.band on the 20,000 draws of the read, and once more by another way (counts instead of rows, the two-pass quantile of fit29.dual):
     planted, both above zero; blank, both with zero inside
  2  F_gain and F_pick are there in both; the gain at the place S chose is W1 of the window within 1e-7 mm; beside it, from the truth file and the kept rows and without any function
     of the programs, the gain of EVERY replacement against C-eval, with C-eval got back from F_gain itself where that is not possible: see gains()
  3  the acceptance: its exit code, its last line, and every line that names F_gain or F_pick (there is one only where something is wrong or absent)
  4  the hours of each step
The last line says how many of the asked things do not hold. What F_pick says beyond its layout, its counts and item 12a in its own header is not worked out again here.
Usage: read54.py <folder of pre06_54.py> <kept rows of 06> <number of windows> <design> [<file for the numbers, new>]"""
import json
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import common41 as c
import issue41
import try53
from fit29 import dual, joint
from read53_records import last, record

J = lambda p: json.loads(Path(p).read_bytes())
BAD, WHO = [], 'both'
PINNED = '43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533'


def ask(name, seen, want):
    ok = bool(seen == want)
    BAD.extend([] if ok else ['%s: %s' % (WHO, name)])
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
    worst = [0.]
    for i in np.flatnonzero(can):
        r = E[i] - shift[i]
        g = 1000 * (np.hypot(*r.T).sum() - np.hypot(*(r + D.menus[i] - D.S0[i]).transpose(2, 0, 1)).sum(1)) / 30
        worst.append(np.abs(g - table[first[i]:first[i] + size[i]]).max())
    return float(np.max(worst)), 1000 * (np.linalg.norm(E, axis=2) - np.linalg.norm(E - shift, axis=2)).mean(1)


base, D = Path(sys.argv[1]).resolve(), try53.load(sys.argv[2])
made, draws, numbers = J(base / 'MADE.json'), c.registered(D.n), {}
print('design', made['design'], '| windows', D.n, '| with a replacement', int((D.L >= 1).sum()))
ask('the pinned programs', made['programs'], PINNED)
ask('the number of windows', (D.n, made['windows']), (int(sys.argv[3]),) * 2)
ask('the design', made['design'], sys.argv[4])
for which in ('planted', 'blank'):
    WHO = which
    print('==', which, '| planted:', made[which]['items'], '| truth', made[which]['truth'][:16])
    root = base / which / 'root'
    admin = root / 'admin'
    ask('the stops', [p.name for p in sorted(admin.glob('HOLD_*'))], [])
    codes = {p.stem[5:]: J(p) for p in sorted(admin.glob('EXIT_*.json'))}
    x = J(admin / 'RELEASE.json')
    ask('the release: its code, its made-up truth, its windows', (sha256(issue41.wire(x['code'])).hexdigest(), {v['truth']['sha256'] for v in x['labels']['seeds'].values()}, x['counts'][0]),
        (PINNED, {made[which]['truth']}, D.n))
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
    lines = [json.loads(l) for l in (admin / 'STORE_20261006.jsonl').read_text().splitlines()]
    ask('repairs the program did by itself: folders, records written twice, other events', (len(folders), sorted(l['arm'] for l in lines if '_' in l['arm'] and l['arm'].rsplit('_', 1)[1].isdigit()), sorted({l['event'] for l in lines} - {'sealed'})), (1, [], []))
    if got['F_product'] is None:
        ask('F_product is there', False, True)
        continue
    hp, p = record(got['F_product'])
    two = dual.second(np.column_stack((p['W4'], p['W2'], p['W1'])), draws)
    band = {w: joint.band(p[w], draws) for w in ('W4', 'W2', 'W1')}
    ask('the band by another way, largest difference below 1e-9 mm', bool(np.abs(two - np.array(list(band.values()))).max() < 1e-9), True)
    for w in ('W4', 'W2', 'W1'):
        print('        %s %.4f mm, band %.4f to %.4f' % (w, *band[w]))
    for w in ('W4', 'W2'):
        where = 'above zero' if band[w][1] > 0 else 'below zero' if band[w][2] < 0 else 'zero inside'
        ask(w, where, 'above zero' if which == 'planted' else 'zero inside')
    numbers[which] = dict(band={w: list(b) for w, b in band.items()})
    if None in got.values():
        ask('every record compared here is there', sorted(k for k, v in got.items() if v is None), [])
        continue
    (_, s), (_, x), (hg, g), (hk, k) = (record(got[a]) for a in ('F_statistics', 'F_acted', 'F_gain', 'F_pick'))
    size = g['replacements'].astype(int)
    first, at, j = np.cumsum(size) - size, np.flatnonzero(x['S|F0'] == 1), s['S_choice'].astype(int)
    fits = bool(np.array_equal(size, [len(m) for m in D.menus])) and len(g['gain']) == size.sum()
    ask('replacements of each window as in the menus', fits, True)
    if not fits:
        continue
    off = np.abs(g['gain'][first[at] + j[at]] - p['W1'][at])
    ask('F_gain at the place S chose against W1: within 1e-7 mm', bool((off <= 1e-7).all()), True)
    far = float(off.max()) if len(at) else None          # None: S acted in no window, there was nothing to compare
    print('        windows compared', len(at), '| largest difference', far, 'mm')
    ask('W1 is zero where S did not act', bool((np.delete(p['W1'], at) == 0).all()), True)
    with np.load(base / which / 'MADE_UP_TRUTH.npz') as z:
        y = z['y']
    worst, ceval = gains(D, y, g['gain'], first, size)
    ask('F_gain of every replacement against the definition, worked out anew: within 1e-7 mm', worst <= 1e-7, True)
    own = float(np.abs(ceval - s['baseline']).max())
    ask('the gain of C-eval itself against F_statistics: within 1e-7 mm', own <= 1e-7, True)
    print('        replacements', len(g['gain']), '| largest difference %.2e mm' % worst, '| of C-eval %.2e mm' % own)
    ask('F_pick: twenty draws or none, item 12a comes out again in every window', (sorted(set(k['draws'])) in ([20.], [0., 20.]), hk['item_12a']['same_mean'] == hk['item_12a']['windows'] > 0), (True, True))
    print('        windows with draws', hk['item_12a']['windows'], '| draws with a winner %d of %d' % ((k['pick'] >= 0).sum(), k['draws'].sum()))
    print('        acted: N6 %d, S %d of %d' % (x['N6|F0'].sum(), len(at), x['replaceable'].sum()), '| error of S0 %.1f mm' % p['errors'].mean())
    numbers[which].update(acted=dict(N6=int(x['N6|F0'].sum()), S=len(at)), gain_at_choice=far, gain_all=worst, gain_ceval=own)
print('NOT AS ASKED', len(BAD), BAD)
if len(sys.argv) > 5:
    with open(sys.argv[5], 'x') as f:
        json.dump(numbers, f, indent=1)
sys.exit(1 if BAD else 0)
