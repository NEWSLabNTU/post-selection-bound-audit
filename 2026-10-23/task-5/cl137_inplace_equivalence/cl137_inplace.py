"""CL137: in-place replacement (V1.2 4.2 wording) vs the compacted replacement of the CL135 ledger, label-free.

build_inplace() is NEW; cl131.semantics.build_actions (compacted, the registered semantics) is not touched.
In-place R(o,i): copy S0 and overwrite slot o with candidate i's rows for exactly the per-object fields the
compacted construction moves (cl131.common.AGENT_FIELDS: obj_trajs incl. type one-hot / time / heading / velocity /
acceleration columns, obj_trajs_mask, obj_trajs_pos, obj_trajs_last_pos).  Candidate rows are the cache's rows,
i.e. the same post-truncation transform; nothing is re-sorted.  Target slot, other slots and the map are S0's.

run: for every window of the 7b-T list, every R(o,i) (K*L_w of them), forward the in-place input once (batch 128,
fixed offsets per window, highest, deterministic) and compare with the ledger output of the same action identity.
Only model outputs are compared; no truth is opened.
"""
import argparse
import csv
import json
import sys

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import semantics as S
from cl131.common import A, AGENT_FIELDS, A_REP, InvariantFailed

TOL_M = 1e-3


def build_inplace(s0, cand, actions):
    """actions: [(A_REP, o, i)] -> dict field -> (n, A, ...) with slot o replaced by candidate i in place."""
    n = len(actions)
    out = {f: np.empty((n,) + s0[f].shape, dtype=s0[f].dtype) for f in AGENT_FIELDS}
    for j, (kind, o, i) in enumerate(actions):
        if kind != A_REP or not 1 <= o < A:
            raise InvariantFailed('in-place construction only for R(o,i) with a non-target slot, got %r' % ((kind, o, i),))
        for f in AGENT_FIELDS:
            out[f][j] = s0[f]
            out[f][j][o] = cand[f][i]
    return out


def inplace_ids(slot_ids, o, cand_ids, i):
    ids = list(slot_ids)
    ids[o] = cand_ids[i]
    return ids


def stratum_of(list_csv):
    return {r['window_id']: int(r['stratum']) for r in csv.DictReader(open(list_csv, encoding='utf-8'))}


def run(adapter, cache_dir, ledger_dir, list_csv, batch_size, out_csv):
    _, crows = CB.cache_index(cache_dir)
    lrows = L._ledger_rows(ledger_dir)
    strata = stratum_of(list_csv)
    rows = []
    for wid in strata:
        meta, arr = CB.load_window(cache_dir, crows[wid])
        if wid not in lrows:
            raise InvariantFailed('%s: not in the ledger' % wid)
        led, side = L.load_shard(ledger_dir, lrows[wid])
        if side['slot_ids'] != meta['slot_ids'] or side['cand_ids'] != meta['cand_ids']:
            raise InvariantFailed('%s: ledger identities differ from the cache' % wid)
        key = {(int(o), int(i)): j for j, (k, o, i) in enumerate(zip(led['a_type'], led['o_slot'], led['i_index'])) if k == A_REP}
        s0, cand = L.window_batches(meta, arr)
        acts = [a for a in L.actions_for(meta) if a[0] == A_REP]
        if len(acts) != len(key):
            raise InvariantFailed('%s: %d replacements in the cache, %d in the ledger' % (wid, len(acts), len(key)))
        mp, mm = arr['w_map_polylines'], arr['w_map_polylines_mask']
        for start in range(0, len(acts), batch_size):
            chunk = acts[start:start + batch_size]
            built = build_inplace(s0, cand, chunk)
            n = len(chunk)
            t, p = adapter.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (n,) + mp.shape),
                                   np.broadcast_to(mm, (n,) + mm.shape), np.zeros(n, np.int64))
            for b, (_, o, i) in enumerate(chunk):
                if (o, i) not in key:
                    raise InvariantFailed('%s: action R(%d,%d) not found in the ledger' % (wid, o, i))
                j = key[(o, i)]
                tc, pc = led['traj'][j], led['probs'][j]
                d = t[b][..., :2].astype(np.float64) - tc[..., :2].astype(np.float64)
                e = np.hypot(d[..., 0], d[..., 1])
                srt = np.sort(pc.astype(np.float64))
                rows.append({'window_id': wid, 'stratum': strata[wid], 'L_w': len(meta['cand_ids']), 'o_slot': o, 'i_index': i,
                             'max_abs_xy_30': float(np.abs(d[:, :30]).max()), 'max_abs_xy_60': float(np.abs(d).max()),
                             'max_euclid_30': float(e[:, :30].max()), 'max_euclid_60': float(e.max()),
                             'max_abs_prob': float(np.abs(p[b].astype(np.float64) - pc.astype(np.float64)).max()),
                             'top1_compact': int(np.argmax(pc)), 'top1_inplace': int(np.argmax(p[b])),
                             'compact_top1_margin': float(srt[-1] - srt[-2])})
    keys = list(rows[0])
    with open(out_csv, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return len(strata), len(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', required=True)
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--list-csv', required=True)
    ap.add_argument('--out-csv', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--bound-json', required=True)
    ap.add_argument('--checkpoint', required=True)
    ap.add_argument('--checkpoint-sha256', required=True)
    ap.add_argument('--device', default='cuda:0')
    ap.add_argument('--batch-size', type=int, default=128)
    a = ap.parse_args(argv)
    from cl131.model_adapter import load_checkpoint_model
    lh = json.load(open(a.ledger + '/HEADER.json', encoding='utf-8'))
    if lh['model']['checkpoint_sha256'] != a.checkpoint_sha256 or lh['model']['matmul_precision'] != 'highest' or lh['batch_size'] != a.batch_size:
        raise SystemExit('ledger header does not match the checkpoint / precision / batch size of this comparison')
    adapter = load_checkpoint_model(a.unitraj_root, json.load(open(a.bound_json, encoding='utf-8')), a.checkpoint,
                                    a.checkpoint_sha256, a.device, 'highest')
    nw, na = run(adapter, a.cache, a.ledger, a.list_csv, a.batch_size, a.out_csv)
    print(json.dumps({'windows': nw, 'actions': na, 'model': adapter.identity}))


if __name__ == '__main__':
    sys.exit(main())
