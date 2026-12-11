"""CL182 §2 check (no truth read, no analysis): store_s1.npz vs the seed-1 actions.csv and ledger.

  1. store top1_ade / min_ade / top1_mode == actions.csv J_top1_mm / minADE_mm / top1_mode, value for value (exact float
     equality after parsing the CSV text; the max abs difference is reported as well);
  2. action identity and order: per window (store order = sorted window ids), the ledger shard's identity sequence
     (window, a_type, o_slot, o_id, i_id; read as in CL165/CL181 s5_accept: side_json, a_type, o_slot, i_index only)
     equals the actions.csv rows of that window in file order; and the store fingerprint of every action equals
     cl169_store.fingerprint(traj[j][..., :2], probs[j]) recomputed from the same ledger shard (model outputs only);
  3. counts: store windows / actions == ledger windows / actions == actions.csv rows.

usage: python -B cl182_store_check.py STORE ACTIONS_CSV LEDGER_DIR CL169_DIR
"""
import csv
import hashlib
import json
import os
import sys

import numpy as np


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main(store, actions, ledger, cl169):
    sys.path.insert(0, cl169)
    import cl169_store as ST
    z = np.load(store, allow_pickle=False)
    hdr = json.loads(bytes(z['header_json']).decode('utf-8'))
    wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    offs, t1, mn, mode, fp = z['offsets'], z['top1_ade'], z['min_ade'], z['top1_mode'], z['fp']
    lrows = {}
    for l in open(os.path.join(ledger, 'LEDGER.jsonl'), encoding='utf-8'):
        r = json.loads(l)
        lrows[r['window_id']] = r
    csv.field_size_limit(2 ** 31 - 1)
    acts = {}
    with open(actions, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            acts.setdefault(r['window_id'], []).append(
                (int(r['a_type']), int(r['o_slot']), r['o_id'], r['i_id'], float(r['J_top1_mm']), float(r['minADE_mm']), int(r['top1_mode'])))
    res = {'store_sha256': sha256_file(store), 'store_header_ledger_sha256': hdr.get('ledger_header_sha256'),
           'store_windows': len(wids), 'store_actions': int(offs[-1]), 'ledger_windows': len(lrows),
           'ledger_actions': sum(int(r['n_actions']) for r in lrows.values()), 'actions_csv_windows': len(acts),
           'actions_csv_rows': sum(len(v) for v in acts.values()), 'store_window_order_sorted': wids == sorted(wids),
           'store_windows_equal_ledger_windows': set(wids) == set(lrows) == set(acts)}
    nv = {'top1_ade': 0, 'min_ade': 0, 'top1_mode': 0}
    dmax = {'top1_ade': 0.0, 'min_ade': 0.0}
    id_diff, fp_diff, cnt_diff = [], 0, []
    for k, w in enumerate(wids):
        a, b = int(offs[k]), int(offs[k + 1])
        rows = acts.get(w, [])
        lr = lrows[w]
        if not (b - a == len(rows) == int(lr['n_actions'])):
            cnt_diff.append(w)
            continue
        with np.load(os.path.join(ledger, lr['file']), allow_pickle=False) as s:
            side = json.loads(bytes(s['side_json']).decode('utf-8'))
            at, os_, ii = s['a_type'], s['o_slot'], s['i_index']
            traj, probs = np.asarray(s['traj'])[..., :2], np.asarray(s['probs'])
        led_id = [(int(at[j]), int(os_[j]), '' if int(os_[j]) < 0 else str(side['slot_ids'][int(os_[j])]),
                   '' if int(ii[j]) < 0 else str(side['cand_ids'][int(ii[j])])) for j in range(len(at))]
        csv_id = [(r[0], r[1], r[2], r[3]) for r in rows]
        if led_id != csv_id:
            id_diff.append(w)
        for j in range(b - a):
            x = rows[j]
            if t1[a + j] != x[4]:
                nv['top1_ade'] += 1
            if mn[a + j] != x[5]:
                nv['min_ade'] += 1
            if int(mode[a + j]) != x[6]:
                nv['top1_mode'] += 1
            dmax['top1_ade'] = max(dmax['top1_ade'], abs(float(t1[a + j]) - x[4]))
            dmax['min_ade'] = max(dmax['min_ade'], abs(float(mn[a + j]) - x[5]))
            if int(fp[a + j]) != ST.fingerprint(traj[j], probs[j]):
                fp_diff += 1
    res.update(count_mismatch_windows=len(cnt_diff), count_mismatch_first=cnt_diff[:5],
               values_not_equal=nv, max_abs_diff_mm=dmax, identity_mismatch_windows=len(id_diff),
               identity_mismatch_first=id_diff[:5], fingerprint_mismatch_actions=fp_diff)
    res['ok'] = (res['store_windows'] == res['ledger_windows'] == res['actions_csv_windows'] and
                 res['store_actions'] == res['ledger_actions'] == res['actions_csv_rows'] and res['store_window_order_sorted']
                 and res['store_windows_equal_ledger_windows'] and not cnt_diff and not any(nv.values())
                 and not id_diff and fp_diff == 0)
    print(json.dumps(res, indent=1, sort_keys=True))
    return 0 if res['ok'] else 6


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:5]))
