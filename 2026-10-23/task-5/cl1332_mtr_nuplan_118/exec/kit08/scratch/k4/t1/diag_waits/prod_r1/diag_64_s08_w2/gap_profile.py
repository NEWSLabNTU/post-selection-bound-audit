"""Where two ledgers of the same windows differ by more than the registered lines.  CPU, numpy only, no labels, read-only on both ledgers.
usage: python -B gap_profile.py A_DIR B_DIR OUT.json NAME
Digests are checked as in compare_ledgers.py (same folder).  Reported:
 - per action above 0.1 mm (max over 64 queries and 30 frames): window, action key, position in its batch of A, the queries above 0.1 mm with
   their largest gap, probability and whether they are kept / Top-1;
 - distribution of the per-action gap and of the per-query gap;
 - registered label-free quantities of Amendment 03 section 3 in the MTR form: e(a) = mean over 30 frames of the Top-1 displacement,
   e6(a) = largest per-query mean displacement over the 64 queries;
 - gap against position inside A's batch (0..127), to see whether the difference depends on position."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C


def main(v):
    da, db, out, name = Path(v[0]), Path(v[1]), Path(v[2]), v[3]
    ha, ra = C.rows_of(da)
    hb, rb = C.rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb]:
        raise SystemExit('windows differ')
    over, gaps, qgaps, e_top, e_64, pos = [], [], [], [], [], []
    for x, y in zip(ra, rb):
        a, sa = C.shard(da, x)
        b, sb = C.shard(db, y)
        if sa['tensor_sha256'] != sb['tensor_sha256']:
            raise SystemExit('input tensors differ')
        n = len(a['top1'])
        d = np.sqrt(((a['traj'].astype(np.float64) - b['traj'].astype(np.float64)) ** 2).sum(-1))      # (n, 64, 30)
        q = d.max(axis=2)
        g = q.max(axis=1)
        where = a['run_position'] if 'run_position' in a else np.arange(n)
        gaps.append(g)
        qgaps.append(q.reshape(-1))
        row = np.arange(n)
        e_top.append(np.sqrt(((a['traj'][row, a['top1']].astype(np.float64) - b['traj'][row, b['top1']].astype(np.float64)) ** 2).sum(-1)).mean(axis=1))
        e_64.append(d.mean(axis=2).max(axis=1))
        pos.append(where % ha['batch_size'] if ha.get('batch_size') else where)
        for j in np.flatnonzero(g > C.INVESTIGATE):
            qs = np.flatnonzero(q[j] > C.INVESTIGATE)
            over.append({'window': x['window_id'], 'kind': int(a['a_type'][j]), 'slot': int(a['o_slot'][j]), 'cand': int(a['i_index'][j]), 'row': int(j), 'batch_position': int(where[j] % ha['batch_size']),
                         'gap_mm': float(g[j] * 1000), 'queries_above': [{'q': int(k), 'gap_mm': float(q[j, k] * 1000), 'prob': float(a['probs'][j, k]), 'kept': bool(k in a['kept_ids'][j]), 'top1': bool(k == a['top1'][j])}
                                                                     for k in qs[np.argsort(-q[j, qs])][:8]], 'n_queries_above': int(len(qs)), 'median_query_gap_mm': float(np.median(q[j]) * 1000)})
    gaps, qgaps, e_top, e_64, pos = (np.concatenate(z) for z in (gaps, qgaps, e_top, e_64, pos))
    pct = lambda z: {str(p): float(np.percentile(z, p) * 1000) for p in (0, 50, 90, 99, 99.9, 100)}
    bins = {}
    for lo in range(0, int(pos.max()) + 1, 16):
        m = (pos >= lo) & (pos < lo + 16)
        if m.any():
            bins['%d-%d' % (lo, lo + 15)] = {'n': int(m.sum()), 'median_mm': float(np.median(gaps[m]) * 1000), 'above_0.1mm': int((gaps[m] > C.INVESTIGATE).sum())}
    res = {'pair': name, 'a': str(da), 'b': str(db), 'actions': len(gaps), 'above_0.1mm': int((gaps > C.INVESTIGATE).sum()), 'above_1mm': int((gaps > C.LINE).sum()),
           'queries': len(qgaps), 'queries_above_0.1mm': int((qgaps > C.INVESTIGATE).sum()), 'queries_above_1mm': int((qgaps > C.LINE).sum()),
           'gap_percentiles_mm': pct(gaps), 'query_gap_percentiles_mm': pct(qgaps), 'e_top1_percentiles_mm': pct(e_top), 'e_64_percentiles_mm': pct(e_64), 'by_batch_position': bins, 'over': over}
    out.write_text(json.dumps(res, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    brief = {k: w for k, w in res.items() if k != 'over'}
    print('PROFILE ' + json.dumps(brief, sort_keys=True))
    for r in sorted(over, key=lambda r: -r['gap_mm'])[:60]:
        print('OVER %s row %d k%d s%d c%d pos %d gap %.3f nq %d median %.5f %s' % (r['window'][:10], r['row'], r['kind'], r['slot'], r['cand'], r['batch_position'], r['gap_mm'], r['n_queries_above'],
              r['median_query_gap_mm'], ' '.join('q%d:%.2f/p%.4f%s%s' % (z['q'], z['gap_mm'], z['prob'], 'K' if z['kept'] else '', 'T' if z['top1'] else '') for z in r['queries_above'][:4])))


if __name__ == '__main__':
    main(sys.argv[1:])
