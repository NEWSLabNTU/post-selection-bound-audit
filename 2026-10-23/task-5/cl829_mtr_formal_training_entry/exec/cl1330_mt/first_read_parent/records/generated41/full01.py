"""The full set: lists and histories through ledger41.Source, one part in 24 of a seed's digests, and shards of that part.
Usage: full01.py <root prepared by speed_generated41.py>"""
import sys, time
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np, common41, generated41 as G, ledger41, json
from store41 import Refused
root, LOG = Path(sys.argv[1]), []
def check(name, seen, want):
    LOG.append(seen == want)
    print(('ok   ' if seen == want else 'FAIL ') + name + '\n       observed ' + repr(seen)[:300] + '\n       expected ' + repr(want)[:300], flush=True)
t = time.time(); g = G.Generated(root, seeds=()); e = g.entries()
src = ledger41.Source(g, e['inputs'], e['ledgers'], [5858, 3150786, 148468], 'last_two_valid')
src.roster()
check('roster() with the counts of the study', [len(src.ids), src.scenes, max(len(f.physical) for f in (src.fixed[i] for i in (0, G.LARGEST, 5857)))], [5858, 5867, 7441])
print('       roster %.0f s, peak %d MB; cuts %s' % (time.time() - t, common41.peak_mb(), src.cuts), flush=True)
wrong = ledger41.Source(g, e['inputs'], e['ledgers'], [5858, 3150787, 148468], 'last_two_valid')
try:
    wrong.roster(); seen = 'accepted'
except Refused as x:
    seen = str(x)
check('roster() with one action more', seen, 'roster_totals')
del wrong
t, b = time.time(), g.bytes
src.histories()
check('histories(): windows without a constant velocity are few', 0 < sum(x is None for x in src.cv) < 60, True)
print('       histories %.0f s for %.1f GB, peak %d MB; two rules differ %d, none %d, folds %s' % (time.time() - t, (g.bytes - b) / 1e9, common41.peak_mb(), src.cv_rules_differ,
      sum(x is None for x in src.cv), np.bincount([ledger41.items18_k31 and __import__('fit29.features', fromlist=['x']).scenario_fold(s) for s in src.ids]).tolist()), flush=True)
del src
g = G.Generated(root); t = time.time()
k = g.prepare(20261006, 5, 24)
sec, mine = time.time() - t, json.loads((root / 'index/20261006.5-24.json').read_bytes())['rows']['F']
acts = sum(g.actions[r[0]] for r in mine)
check('part 5 of 24: windows', k, len(mine))
print('       four arms of %d windows, %d actions: %.1f s = %.1f us per action and arm of F and C; a seed on one thread about %.0f min; peak %d MB' % (
    k, acts, sec, 1e6 * sec / acts / 2, 24 * sec / 60 * 3150786 / 24 / acts, common41.peak_mb()))
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
