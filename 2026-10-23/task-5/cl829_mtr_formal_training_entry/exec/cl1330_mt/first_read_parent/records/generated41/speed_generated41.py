"""Time and memory of get() on one thread, with the full set (n = 5858) whose shared part is prepared.
Usage: speed_generated41.py <root>   (prepares 'shared' there if it is missing)"""
import ctypes, json, sys, time
from hashlib import sha256
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np
import common41, downstream, generated41 as G, ledger41
root, s = Path(sys.argv[1]), 20261006
clock = time.perf_counter
t = clock(); g = G.Generated(root); print('Generated() %.0f ms, peak %d MB' % (1e3 * (clock() - t), common41.peak_mb()))
if not (root / 'index/shared.json').exists():
    t = clock(); g.prepare('shared'); print("prepare('shared') %.0f s, peak %d MB" % (clock() - t, common41.peak_mb()), flush=True)
rows = {arm: [None] * g.n for arm in G.ARMS}
g.sealed[str(s)] = dict(n=g.n, rows=rows)                # the index of a seed, only for the windows asked for
def best(f, k=5):
    z = []
    for _ in range(k):
        g.last.clear()                                   # as in the reader: nothing of this window is at hand
        a = clock(); f(); z.append(clock() - a)
    return 1e3 * sorted(z)[k // 2]
for i in (7, 9, G.LARGEST):
    na, m = g.actions[i], g.m[i]
    pins, at = {}, lambda arm: root / 'ledgers' / str(s) / arm / G.shard_name(g.ids[i])
    for arm in G.ARMS:
        blob, crc = g.shard(s, arm, i)
        rows[arm][i] = [G.sha(blob), *crc]; pins[arm] = rows[arm][i][0]; size = len(blob) if arm == 'F' else None
        if arm == 'F':
            full, digest_ms = blob, best(lambda: sha256(blob).digest())
    del blob
    print('window %d: %d actions, %d order rows, F %.1f MB' % (i, na, m, len(full) / 1e6))
    del full
    F, C = best(lambda: g.get(at('F'), pins['F'])), best(lambda: g.get(at('C'), pins['C']))
    def after(first, then):
        def f():
            g.last.clear(); g.get(at(first), pins[first]); a = clock(); g.get(at(then), pins[then]); return clock() - a
        return 1e3 * sorted(f() for _ in range(5))[2]
    O, K = after('F', 'O'), after('C', 'O_CERT')
    new = best(lambda: g.shard(s, 'F', i))
    row = g.index('shared')['rows'][i]
    h = best(lambda: g.get(root / 'inputs' / G.shard_name(g.ids[i]), row[0]))
    print('  get F %.1f ms = %.1f us per action (its sha256 alone %.1f ms); C %.1f ms = %.1f; making F with its CRC, no digest %.1f ms = %.1f' % (F, 1e3 * F / na, digest_ms, C, 1e3 * C / na, new, 1e3 * new / na))
    print('  get O after F %.2f ms = %.0f us per order row; O_CERT after C %.2f ms; history file %.2f ms = %.1f us per action; peak so far %d MB' % (O, 1e3 * O / m, K, h, 1e3 * h / na, common41.peak_mb()), flush=True)
    item, sel = json.loads((root / 'inputs/INPUT.json').read_bytes())['windows'][i], json.loads((root / 'inputs/SELECTION.json').read_bytes())['windows'][i]
    blob = g.get(at('F'), pins['F'])
    head = dict(frame=G.FRAME, packing='formal', model=dict(seed=s, checkpoint_sha256=G.H(s, 'checkpoint')))
    a = clock(); downstream.read_shard(blob, dict(sha256=pins['F'], window_id=g.ids[i], n_actions=na), item, sel, head)
    print('  for comparison downstream.read_shard of it, accepted: %.0f ms = %.0f us per action' % (1e3 * (clock() - a), 1e6 * (clock() - a) / na), flush=True)
    del blob, item, sel
