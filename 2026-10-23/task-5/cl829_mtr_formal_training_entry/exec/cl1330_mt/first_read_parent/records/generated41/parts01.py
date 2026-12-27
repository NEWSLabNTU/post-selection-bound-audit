"""Where the time of one large F shard goes, and the peak memory of single get() calls in a fresh process."""
import sys, time
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np, common41, generated41 as G, zlib
g, i, s = G.Generated(sys.argv[1]), G.LARGEST, 20261006
print('before', common41.peak_mb(), 'MB')
if sys.argv[2] == 'memory':
    blob, crc = g.shard(s, 'F', i); pin = G.sha(blob); del blob
    g.sealed[str(s)] = dict(n=g.n, rows=dict(F={i: [pin, *crc]}))
    print('one shard made', common41.peak_mb(), 'MB')
    g.last.clear(); g.get(Path(sys.argv[1]) / 'ledgers' / str(s) / 'F' / G.shard_name(g.ids[i]), pin); print('get()', common41.peak_mb(), 'MB')
    sys.exit()
def t(name, f, k=5):
    z = []
    for _ in range(k):
        a = time.perf_counter(); f(); z.append(time.perf_counter() - a)
    print('%-28s %.1f ms' % (name, 1e3 * sorted(z)[k // 2]))
t('_scene', lambda: g._scene(i)); g.scene(i)
t('_paths', lambda: g._paths(s, i)); g.paths(s, i)
t('  offers', lambda: g.offers(np.random.default_rng(1), 7441, 3, np.full(7441, 3)))
t('_posts', lambda: g._posts(i, False)); g.posts(i, False)
blob, crc = g.shard(s, 'F', i)
t('shard, all of the above done', lambda: g.shard(s, 'F', i, crc))
t('  with its CRC', lambda: g.shard(s, 'F', i))
