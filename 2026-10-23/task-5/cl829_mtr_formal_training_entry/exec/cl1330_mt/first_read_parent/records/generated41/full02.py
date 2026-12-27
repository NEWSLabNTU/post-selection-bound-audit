"""The prepared full set: a second shared step gives the same input digests, all twelve ledgers open, and single windows of every
seed go through the reader and order_view. Usage: full02.py <root>"""
import json, sys, time
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np, common41, generated41 as G, ledger41
from primary_local import order_view
root, LOG = Path(sys.argv[1]), []
def check(name, seen, want):
    LOG.append(seen == want)
    print(('ok   ' if seen == want else 'FAIL ') + name + '\n       observed ' + repr(seen)[:300] + '\n       expected ' + repr(want)[:300], flush=True)
t = time.time(); old = json.loads((root / 'index/shared.json').read_bytes())
g = G.Generated(root); g.prepare('shared')
new = json.loads((root / 'index/shared.json').read_bytes())
lists = lambda x: {k: v for k, v in x['files'].items() if k.startswith('inputs/')}
check('history digests and lists as in the first run', [new['rows'] == old['rows'], lists(new) == lists(old)], [True, True])
print('       %.0f s' % (time.time() - t)); t = time.time()
g = G.Generated(root); e = g.entries()
check('counts', e['counts'], [5858, 3150786, 148468])
src = ledger41.Source(g, e['inputs'], e['ledgers'], e['counts'], 'last_two_valid')
src.roster()
for s in G.SEEDS:
    src.open(s)
print('       twelve ledgers opened, %.0f s, peak %d MB' % (time.time() - t, common41.peak_mb()), flush=True); t = time.time()
src.history = {}
bytes_, windows, actions = g.bytes, 0, 0
pick = sorted({G.LARGEST, 5857, *np.random.default_rng(1).choice(5858, 60, replace=False).tolist()})
for i in pick:
    z = g.scene(i)
    src.history[i] = (None, None)
for s in G.SEEDS:
    for i in pick:
        for main, beside in (('F', 'O'), ('C', 'O_CERT')):
            w, raw, side, oside, oarr = src.window(s, main, beside, i)
            order_view.project(main, s, w, side, oside, oarr)
            windows += 1; actions += len(raw['probs'])
            del w, raw, side, oside, oarr
check('sampled windows accepted, the largest among them', [windows, G.LARGEST in pick], [6 * len(pick), True])
sec = time.time() - t
print('       %d actions of F and C with their order rows, %.2f GB: %.0f s = %.0f us per action, get and checks together; peak %d MB' % (actions, (g.bytes - bytes_) / 1e9, sec, 1e6 * sec / actions, common41.peak_mb()))
size = lambda p: sum(x.stat().st_size for x in (root / p).rglob('*') if x.is_file()) / 1e6
print('       on disk: inputs %.0f MB, labels %.0f, ledgers %.0f, tables %.0f, index %.0f' % tuple(size(p) for p in ('inputs', 'labels', 'ledgers', 'tables', 'index')))
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if False in LOG else 0)
