"""One seed of n windows of the generated set through ledger41 and staged_r10.seed_stage with everything as registered, then the
acceptance: does the fit find something in these numbers? Usage: fit01.py <new folder> <n> <seed>"""
import io, json, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np, common41 as c, generated41 as G, ledger41, staged_r10 as staged
from store41 import Sink, fresh
LOG = []
def check(name, seen, want):
    LOG.append(seen == want)
    print(('ok   ' if seen == want else 'FAIL ') + name + '\n       observed ' + repr(seen)[:400] + '\n       expected ' + repr(want)[:400], flush=True)
root, n, seed, t = Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3]), time.time()
g = G.Generated(root / 'set', seeds=(seed,), n=n)
g.prepare('shared'); g.prepare(seed)
e = g.entries()
print('       prepared %.0f s, counts %s' % (time.time() - t, e['counts']), flush=True); t = time.time()
src = ledger41.Source(g, e['inputs'], e['ledgers'], e['counts'], 'last_two_valid')
src.roster(); src.histories(); src.open(seed)
q = e['labels']['seeds'][str(seed)]
y = list(np.load(io.BytesIO(g.get(q['truth']['path'], q['truth']['sha256'])))['y'])
marks = json.loads(g.get(q['annotations']['path'], q['annotations']['sha256']))
chosen = [frozenset(marks.get(s, dict(selected=()))['selected']) for s in src.ids]
pair = c.paired(src, e, seed)
view = NS(seed=seed, model='MTR', cuts=src.cuts, table=ledger41.table(g, e['tables'][str(seed)], seed), tolerance=(1e-6, 1e-9),
          stream=c.formal(src, seed, pair, y, chosen), independent=c.second_view(src, seed, y))
cert = NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))
draws = c.registered(n)
out = staged.seed_stage(seed, src.ids, src.origin, view, draws, cert, pair.orders(), Sink(fresh(root, 'records'), lambda x: None), c.binding(src, e, seed))
print('       seed_stage %.0f s, peak %d MB' % (time.time() - t, c.peak_mb()), flush=True)
check('gate, failure, unfinished', [out.gate and out.product.gate['pass'], out.failure, staged.unfinished(out)], [True, None, []])
p = out.product
mean = lambda x: float(np.mean(x))
print('       gate %s' % {k: round(v, 1) if isinstance(v, float) else v for k, v in p.gate.items()})
print('       mean gains mm: W1 %.2f W2 %.2f W3 %.2f W4 %.2f; windows acted by S %s, W4 not zero in %d, W2 not zero in %d' % (mean(p.W1), mean(p.W2), mean(p.W3), mean(p.W4), out.native27['acted'], np.count_nonzero(p.W4), np.count_nonzero(p.W2)))
check('some windows act, some abstain', [out.native27['acted'] > 0, out.native27['abstain_nonempty'] > 0, bool(np.count_nonzero(p.W4))], [True, True, True])
check('the external table gains', mean(p.W3) > 0, True)
r = subprocess.run([sys.executable, '-B', str(Q / 'code/check_records40.py'), str(root / 'records')], capture_output=True)
print('       ' + r.stdout.decode('utf-8', 'replace')[-300:].strip().replace('\n', '\n       '))
check('acceptance of the records', r.returncode, 0)
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
