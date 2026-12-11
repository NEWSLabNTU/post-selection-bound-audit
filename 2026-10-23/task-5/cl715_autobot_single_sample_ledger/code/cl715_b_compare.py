"""CL715 B comparison (dispatch section 3 row B): formal dev ledger (batch 128) vs the batch-1 ledger of the same seed, every action.

Per window, both shards are read through the deployed tool's load_shard (SHA verified against each LEDGER.jsonl) and the action
identities (a_type, o_slot, i_index) must be equal. Quantities, over all actions, not grouped:
  max |dxy| over 6 modes x first 30 frames; max |dprob|; number of actions whose Top-1 index differs; on Top-1-equal actions the
  30-frame mean Euclidean distance between the two Top-1 trajectories (mm): its maximum and the counts > 0.01 mm and > 0.1 mm.
The formal store 'full' is sliced to [:, :, :30, :2] before comparing (cl715_lib.compare_window_b).
The per-action distance is saved for later readings (NaN where Top-1 differs), in ledger order of the formal LEDGER.jsonl rows sorted
by window id, with an index file; it is not grouped by batch position, batch, slot or action type here.
usage: python -B cl715_b_compare.py --formal DIR --new DIR --out-dir NEW_DIR
"""
import argparse
import json
import os
import sys
import time

import numpy as np

from cl131 import ledger as L
from cl131.common import load_json

import cl715_lib as X


def compare_ledgers(formal, new, out_dir):
    os.makedirs(out_dir)                    # must not exist
    fh, nh = load_json(os.path.join(formal, 'HEADER.json')), load_json(os.path.join(new, 'HEADER.json'))
    header_cmp = {k: (fh.get(k) == nh.get(k)) for k in ('version', 'tools_sha256', 'cache_header_sha256', 'split', 'model')}
    header_cmp['formal_batch_size'], header_cmp['new_batch_size'] = fh['batch_size'], nh['batch_size']
    header_cmp['formal_store'], header_cmp['new_store'] = fh['store'], nh['store']
    frows, nrows = L._ledger_rows(formal), L._ledger_rows(new)
    missing = sorted(set(frows) - set(nrows))
    extra = sorted(set(nrows) - set(frows))
    total, dists, index, ident_bad = {}, [], [], []
    offset = 0
    for wid in sorted(frows):
        if wid not in nrows:
            continue
        fa, _ = L.load_shard(formal, frows[wid])
        na, _ = L.load_shard(new, nrows[wid])
        if not all(np.array_equal(fa[k], na[k]) for k in ('a_type', 'o_slot', 'i_index')):
            ident_bad.append(wid)
            continue
        st, d = X.compare_window_b(fa['traj'], fa['probs'], na['traj'], na['probs'])
        total = X.merge_b(total, st)
        dists.append(d)
        index.append({'window_id': wid, 'offset': offset, 'n': int(d.shape[0])})
        offset += d.shape[0]
    np.save(os.path.join(out_dir, 'top1_mean_dist_mm.npy'), np.concatenate(dists) if dists else np.zeros(0))
    with open(os.path.join(out_dir, 'top1_mean_dist_index.jsonl'), 'x', encoding='utf-8') as fhd:
        for r in index:
            fhd.write(X.canonical(r) + '\n')
    result = {'header_compare': header_cmp, 'windows_compared': len(index), 'windows_missing_in_new': len(missing),
              'windows_extra_in_new': len(extra), 'identity_mismatch_windows': ident_bad, 'totals': total,
              'missing_first': missing[:5]}
    X.write_new(os.path.join(out_dir, 'B_COMPARE.json'), X.canonical(result) + '\n')
    return result


def main():
    ap = argparse.ArgumentParser()
    for k in ('--formal', '--new', '--out-dir'):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    t0 = time.time()
    res = compare_ledgers(a.formal, a.new, a.out_dir)
    res['wall_s'] = round(time.time() - t0, 1)
    print(json.dumps(res))
    return 0


if __name__ == '__main__':
    sys.exit(main())
