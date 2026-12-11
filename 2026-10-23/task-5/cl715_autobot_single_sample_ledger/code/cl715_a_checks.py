"""CL715 A1-A3 (dispatch section 3) for one seed, label-free, on the formal dev ledger's batches.

Calls the deployed cl131 tool's cache reader (cache_build), action builder (semantics.build_actions) and forward
(model_adapter, loaded with load_checkpoint_model exactly as the ledger CLI does); changes no tool file.

Window and batch rule (fixed before any result): windows in sorted window-id order (the ledger's own order); among cached windows
with more than one batch of actions (n > 128) take the first 50. Batches are the ledger's: k-th batch = actions[128k : 128k+128].
Per window: the first batch (k = 0), the last batch (k = nb-1) and, when nb >= 3, the middle full batch k = 1 + (nb-3)//2.

Per selected batch (rows R, size b):
  R0  rebuild R in its original order and forward: every row must equal the formal ledger bitwise (gate: if a row differs in the
      first selected window, the seed stops with exit 4; otherwise counts are reported).
  A1  rows permuted with a fixed permutation (numpy default_rng([20261128, window index, k])); each row vs its formal output.
  A2  for each examined position p in {0, b//2, b-1}: same row count b, row p unchanged, every other position filled with rows of the
      same window outside this batch (in action order, reused cyclically if fewer than b-1); row p vs its formal output.
      Control: R without its last row (b-1 rows), row 0 vs its formal output (expected to differ per CODE_FREEZE_CL286 6.3).
Per window:
  A3  the last batch's r rows (if r < 128) at positions 0..r-1, filled up to 128 with the window's first actions outside the last
      batch; rows 0..r-1 vs formal: max |dxy| over 6 modes x 30 frames, max |dprob|, Top-1 changes. Windows with r = 128: listed.
Must-fail controls (first selected window, once per seed): A1-tamper and A3-tamper replace the input of position 0 with another
action of the same window; that row must be reported as different from the formal output it is compared with.
No truth, no scoring; output holds counts and difference statistics only (no trajectory values).
usage: python -B cl715_a_checks.py --seed S --cache DIR --formal DIR --ckpt PATH --ckpt-sha HEX --unitraj-root DIR
                                  --bound-json PATH --out NEW.json
"""
import argparse
import json
import os
import sys
import time

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import semantics as S
from cl131.common import load_json, sha256_json
from cl131.model_adapter import load_checkpoint_model

import cl715_lib as X

BATCH = 128
N_WINDOWS = 50
PERM_SEED = 20261128


def main():
    ap = argparse.ArgumentParser()
    for k in ('--seed', '--cache', '--formal', '--ckpt', '--ckpt-sha', '--unitraj-root', '--bound-json', '--out'):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    t_start = time.time()
    fheader = load_json(os.path.join(a.formal, 'HEADER.json'))
    adapter = load_checkpoint_model(a.unitraj_root, load_json(a.bound_json), a.ckpt, a.ckpt_sha, 'cuda:0', 'highest')
    gate = {'identity_equal': X.canonical(adapter.identity) == X.canonical(fheader['model']),
            'formal_batch_size': fheader['batch_size'], 'formal_store': fheader['store']}
    cheader, crows = CB.cache_index(a.cache)
    gate['cache_header_equal'] = sha256_json(cheader) == fheader['cache_header_sha256']
    if not (gate['identity_equal'] and gate['cache_header_equal'] and fheader['batch_size'] == BATCH and fheader['store'] == 'full'):
        print('STOP: configuration differs from the formal ledger header', json.dumps(gate))
        X.write_new(a.out, X.canonical({'seed': a.seed, 'gate': gate, 'stopped': 'config'}) + '\n')
        return 3
    frows = L._ledger_rows(a.formal)
    selected = []
    for wid in sorted(crows):
        meta, _ = CB.load_window(a.cache, dict(crows[wid], npz_file=None))
        if meta['status'] != 'cached':
            continue
        if len(L.actions_for(meta)) > BATCH:
            selected.append(wid)
        if len(selected) == N_WINDOWS:
            break
    records, controls = [], {}
    tot = {name: [] for name in ('R0', 'A1', 'A2', 'A2_control_minus1', 'A3')}
    a3_top1 = 0
    a3_not_applicable = []
    for wi, wid in enumerate(selected):
        meta, arrays = CB.load_window(a.cache, crows[wid])
        acts = L.actions_for(meta)
        n = len(acts)
        farr, _ = L.load_shard(a.formal, frows[wid])
        ident_ok = (np.array_equal(farr['a_type'], np.array([x[0] for x in acts])) and
                    np.array_equal(farr['o_slot'], np.array([x[1] for x in acts])) and
                    np.array_equal(farr['i_index'], np.array([x[2] for x in acts])))
        if not ident_ok:
            print('STOP: action identities of %s differ between cache and formal ledger' % wid)
            return 5
        s0, cand = L.window_batches(meta, arrays)
        mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']

        def fwd(idx):
            chunk = [acts[j] for j in idx]
            built = S.build_actions(s0, cand, chunk)
            b = len(chunk)
            return adapter.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (b,) + mp.shape),
                                   np.broadcast_to(mm, (b,) + mm.shape), np.zeros(b, dtype=np.int64))

        def cmp(t, p, pos, ref):
            return X.row_compare(t[pos], p[pos], farr['traj'][ref], farr['probs'][ref])

        nb = (n + BATCH - 1) // BATCH
        ks = [0, nb - 1] + ([1 + (nb - 3) // 2] if nb >= 3 else [])
        ks = sorted(set(ks))
        wrec = {'window': wid, 'n_actions': n, 'n_batches': nb, 'batches': []}
        for k in ks:
            rows = list(range(BATCH * k, min(n, BATCH * k + BATCH)))
            b = len(rows)
            rec = {'k': k, 'b': b}
            t, p = fwd(rows)
            r0 = [cmp(t, p, j, rows[j]) for j in range(b)]
            rec['R0'] = X.summarize_rows(r0)
            rec['R0']['diff_positions'] = [j for j, r in enumerate(r0) if not r['bitwise']]
            tot['R0'] += r0
            if wi == 0 and rec['R0']['different']:
                wrec['batches'].append(rec); records.append(wrec)
                out = {'seed': a.seed, 'gate': gate, 'stopped': 'R0 differs in the first selected window', 'records': records}
                X.write_new(a.out, X.canonical(out) + '\n')
                print('STOP: R0 differs in the first selected window', json.dumps(rec['R0']))
                return 4
            perm = np.random.default_rng([PERM_SEED, wi, k]).permutation(b)
            shuffled = [rows[j] for j in perm]
            t, p = fwd(shuffled)
            a1 = [cmp(t, p, j, shuffled[j]) for j in range(b)]
            rec['A1'] = X.summarize_rows(a1)
            rec['A1']['diff'] = [(j, int(perm[j]), a1[j]['max_traj_all']) for j in range(b) if not a1[j]['bitwise']]
            tot['A1'] += a1
            if wi == 0 and k == 0 and n > BATCH:
                tamper = list(shuffled)
                tamper[0] = BATCH                      # first action of batch 1, not in batch 0
                t, p = fwd(tamper)
                controls['A1_tamper'] = dict(cmp(t, p, 0, shuffled[0]), must='different')
            pool = [j for j in range(n) if j not in set(rows)]
            a2 = []
            for pos in sorted({0, b // 2, b - 1}):
                fill = iter([pool[m % len(pool)] for m in range(b - 1)])
                batch = [rows[pos] if q == pos else next(fill) for q in range(b)]
                t, p = fwd(batch)
                r = cmp(t, p, pos, rows[pos])
                a2.append(dict(r, pos=pos))
            rec['A2'] = X.summarize_rows(a2)
            rec['A2']['examined'] = [(r['pos'], r['bitwise'], r['max_traj_all']) for r in a2]
            tot['A2'] += a2
            if b > 1:
                t, p = fwd(rows[:-1])
                c = cmp(t, p, 0, rows[0])
                rec['A2_control_minus1'] = c
                tot['A2_control_minus1'].append(c)
            wrec['batches'].append(rec)
        last = list(range(BATCH * (nb - 1), n))
        r = len(last)
        if r < BATCH:
            filler = [j for j in range(n) if j < BATCH * (nb - 1)][:BATCH - r]
            batch = last + filler
            t, p = fwd(batch)
            a3 = [cmp(t, p, j, last[j]) for j in range(r)]
            t1_new = X.top1(p[:r])
            t1_ref = X.top1(farr['probs'][last])
            ch = int(np.sum(t1_new != t1_ref))
            a3_top1 += ch
            wrec['A3'] = dict(X.summarize_rows(a3), r=r, top1_changed=ch)
            tot['A3'] += a3
            if 'A3_tamper' not in controls:
                tamper = list(batch)
                tamper[0] = filler[0]
                t, p = fwd(tamper)
                controls['A3_tamper'] = dict(cmp(t, p, 0, last[0]), must='different')
        else:
            a3_not_applicable.append(wid)
        records.append(wrec)
    summary = {k: X.summarize_rows(v) for k, v in tot.items()}
    summary['A3']['top1_changed'] = a3_top1
    summary['A3']['windows_full_last_batch_not_applicable'] = len(a3_not_applicable)
    controls_ok = all(not c['bitwise'] for c in controls.values()) and len(controls) == 2
    out = {'seed': a.seed, 'gate': gate, 'selected_windows': selected, 'summary': summary, 'controls': controls,
           'controls_ok': controls_ok, 'a3_not_applicable': a3_not_applicable, 'records': records,
           'forward_calls': adapter.calls, 'forward_items': adapter.items, 'wall_s': round(time.time() - t_start, 1)}
    X.write_new(a.out, X.canonical(out) + '\n')
    print(json.dumps({'seed': a.seed, 'gate': gate, 'summary': summary, 'controls_ok': controls_ok,
                      'controls': {k: (v['bitwise'], v['max_traj_all']) for k, v in controls.items()},
                      'forward_calls': adapter.calls, 'wall_s': out['wall_s']}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
