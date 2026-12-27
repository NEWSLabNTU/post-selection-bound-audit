"""Between the quick look and the long run: do the very truths of this run show what they must? The quick fit gives the same bands as the read (same53.py, and the small pair run_b),
so a band that is not as asked here cannot come out as asked six hours later. Exit 0: go on. Exit 1: stop and report; the name and the four numbers stay, nothing is drawn again.
  signals of both kinds   W4 and W2 above zero            no signal   zero inside both bands
  A alone                 W4 above zero, W2 not           B alone     W2 above zero, W4 not: N6 has no fixed axis, it takes the one with the larger residuals of its speed layer,
                                                                      so that only a replacement finds B has to be shown for the numbers used
Usage: gate54.py <folder of try53.py fit with the truths AB, none, A, B in this order>"""
import json
import sys
from pathlib import Path

WANT = [('AB', dict(W4=('above',), W2=('above',))), ('none', dict(W4=('inside',), W2=('inside',))),
        ('A', dict(W4=('above',), W2=('inside', 'below'))), ('B', dict(W4=('inside', 'below'), W2=('above',)))]
bad, first = [], None
for k, (items, want) in enumerate(WANT):
    x = json.loads((Path(sys.argv[1]) / ('%03d.json' % k)).read_bytes())
    design, got = x['truth'].split(',')[:5], x['truth'].split(',')[5:]
    first = first or design
    assert design == first and got == [items], x['truth']
    for w in ('W4', 'W2'):
        mean, low, high = x['bands'][w]
        where = 'above' if low > 0 else 'below' if high < 0 else 'inside' if low <= 0 <= high else 'no number'
        ok = where in want[w]
        bad += [] if ok else ['%s of %s' % (w, items)]
        print('  ok  ' if ok else '  BAD ', '%-4s %s %.4f [%.4f, %.4f] | observed zero %s | expected %s' % (items, w, mean, low, high, {'above': 'below the band', 'below': 'above the band'}.get(where, where), ' or '.join(want[w])))
print('GATE', ','.join(first), 'go on' if not bad else 'STOP: ' + ', '.join(bad))
sys.exit(bool(bad))
