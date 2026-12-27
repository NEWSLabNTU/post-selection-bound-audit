"""How far apart the two separately written fits are on made-up data of the generated kind. Usage: t6_apart.py <n> <seed>"""
import io, json, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np
import common41 as c, generated41 as G, hooks41, ledger41
from fit29 import main, independent
n, seed = int(sys.argv[1]), int(sys.argv[2])
root = Path(__file__).resolve().parent / ('apart_%d_%d_%d' % (n, seed, time.time()))
root.mkdir()
hooks41.measure(str(root / 'measured.txt'), 'seed')
g = G.Generated(root / 'set', seeds=(seed,), n=n)
g.prepare('shared'); g.prepare(seed)
e = g.entries()
src = ledger41.Source(g, e['inputs'], e['ledgers'], e['counts'], 'last_two_valid')
src.roster(); src.histories(); src.open(seed)
q = e['labels']['seeds'][str(seed)]
y = list(np.load(io.BytesIO(g.get(q['truth']['path'], q['truth']['sha256'])))['y'])
pair = c.paired(src, e, seed)
t = time.time()
z = main.summarize_one('MTR', seed, src.ids, src.origin, c.formal(src, seed, pair, y, [frozenset()] * n), src.cuts, ledger41.table(g, e['tables'][str(seed)], seed),
                       c.registered(n), c.second_view(src, seed, y), (1., 1e-9))
print('gate', z.gate['pass'], '%.0f s' % (time.time() - t), 'peak', c.peak_mb())
for x in map(json.loads, (root / 'measured.txt').read_text().splitlines()):
    print('totals apart, mm', {k: float('%.2g' % v) for k, v in x['apart_mm'].items()}, '| thresholds apart, mm %.3g' % x['thresholds_mm'])
