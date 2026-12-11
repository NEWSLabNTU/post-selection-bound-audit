"""CL715: window lists for the B speed test. The ledger CLI processes sorted(cache window ids); the speed test uses its first 50
cached windows ("头 50 个窗口", dispatch section 3 row B). Also prints the cache's total window and action counts (from the cache
metas, no model) so that the extrapolation uses actions, not windows.
usage: python -B cl715_make_lists.py CACHE_DIR OUT_FIRST50.txt OUT_COUNTS.json
"""
import json
import os
import sys

from cl131 import cache_build as CB
from cl131 import ledger as L

import cl715_lib as X


def main():
    cache, out_list, out_counts = sys.argv[1:4]
    if X.exists_any([out_list, out_counts]):
        print('STOP: output exists'); return 2
    _, crows = CB.cache_index(cache)
    cached, per = [], {}
    for wid in sorted(crows):
        meta, _ = CB.load_window(cache, dict(crows[wid], npz_file=None))
        if meta['status'] == 'cached':
            cached.append(wid)
            per[wid] = len(L.actions_for(meta))
    first = cached[:50]
    X.write_new(out_list, ''.join(w + '\n' for w in first))
    counts = {'cached_windows': len(cached), 'all_actions': sum(per.values()), 'first50_actions': sum(per[w] for w in first),
              'windows_gt_128_actions': sum(1 for w in cached if per[w] > 128)}
    X.write_new(out_counts, X.canonical(counts) + '\n')
    print(json.dumps(counts))
    return 0


if __name__ == '__main__':
    sys.exit(main())
