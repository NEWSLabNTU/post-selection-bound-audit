"""Synthetic stand-in inputs in the real MTR file formats (31-slot feature table, folds.csv, history cache index, input list, MTR
ledger with 64 queries, binding).  Test tooling only: never imported by the worker.  Deterministic for a given seed."""
import csv
import hashlib
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for p in (ROOT, os.path.join(ROOT, 'frozen', 'cl162v12'), os.path.join(ROOT, 'frozen', 'cl131'), os.path.join(ROOT, 'frozen', 'wfledger')):
    if p not in sys.path:
        sys.path.insert(0, p)

K, SLOTS, QUERIES, KEPT = 31, 32, 64, 6
SYSTEMS = (20261006, 20261007, 20261008)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    with open(p, 'rb') as f:
        return sha_bytes(f.read())


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=True)


def write_csv(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


def write_json(path, obj):
    with open(path, 'wb') as f:
        f.write((canon(obj) + '\n').encode('utf-8'))
    return sha_file(path)


def fold_rows(days_by_stratum):
    rows = []
    for st, days in days_by_stratum.items():
        hs = sorted((sha_bytes(('selector-fold-v1|' + d).encode('utf-8')), d) for d in days)
        for r, (h, d) in enumerate(hs):
            rows.append((d, st, r, r % 5, h))
    return rows


def make(out, seed=0, n_days=(12, 3), recs=(1, 3), wins=(2, 4), p_repl=0.85, Lmax=2, systems=SYSTEMS[:1]):
    """Writer-shaped stand-in.  One ledger per system in `systems`."""
    from cl162 import features_v1 as FV
    from wfledger.history import actions_for
    from wfledger.ledger import action_rows, batch_slices
    rng = np.random.default_rng(seed)
    os.makedirs(out, exist_ok=True)
    strata = {}
    for si, nd in enumerate(n_days):
        st = ('synthville', '未认证')[si]
        strata[st] = ['2021.%02d.%02d_veh-%02d' % (1 + si, 1 + d, 10 + si) for d in range(nd)]
    frows = fold_rows(strata)
    fold_of = {r[0]: (r[1], r[3]) for r in frows}
    write_csv(os.path.join(out, 'folds.csv'), ['vehicle_day', 'city_stratum', 'rank_in_stratum', 'fold', 'sha256'], frows)
    W = []
    for st, days in strata.items():
        for d in days:
            for r in range(int(rng.integers(recs[0], recs[1] + 1))):
                rec = '%s.%02d.00.00_%s' % (d.split('_')[0], 8 + r, d.split('_')[1])
                for w in range(int(rng.integers(wins[0], wins[1] + 1))):
                    anchor = 1600000000000000 + 10 ** 6 * (37 * w + 1000 * r) + int(sha_bytes(('%s|%d|%d' % (d, r, w)).encode())[:6], 16) % 1000
                    repl = bool(rng.random() < p_repl)
                    L = int(rng.integers(1, Lmax + 1)) if repl else 0
                    key = {'recording_id': rec, 'anchor_us': anchor, 'center_id': 'ego'}
                    W.append({'window_id': sha_bytes(canon(key).encode('utf-8')), 'key': key, 'vehicle_day': d, 'recording_id': rec,
                              'city_stratum': st, 'fold': fold_of[d][1], 'L_w': L, 'replaceable': int(repl),
                              'v0': float(rng.choice([0.0, rng.uniform(0, 0.5), rng.uniform(0.5, 5), rng.uniform(5, 15)]))})
    W.sort(key=lambda r: r['window_id'].encode('utf-8'))
    widx = row_off = cand_off = 0
    rows_ev, rows_wi, idx_oi, m_o, m_i, x_o = [], [], [], [], [], []
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
    first_nonrepl = True
    for r in W:
        if r['replaceable']:
            L = r['L_w']
            r['N_w'], r['widx'] = K + L, widx
            rows_wi.append((widx, r['window_id'], r['vehicle_day'], r['recording_id'], r['N_w'], L, row_off, K * L, cand_off))
            idx_oi += [(widx, o, i, K + 1 + i) for o in range(1, K + 1) for i in range(L)]
            mo, mi = rng.normal(size=K), rng.normal(size=L)
            if widx % 7 == 3:
                mo[2] = np.nan
                mi[0] = np.nan
            m_o.append(mo)
            m_i.extend(mi.tolist())
            xo = rng.normal(size=(K, 43))
            xo[0, ctx_pos[16]] = r['v0'] + 0.1 * rng.normal()
            xo[0, ctx_pos[17]] = 2.0 * r['v0'] + abs(rng.normal())
            x_o.append(xo)
            row_off += K * L
            cand_off += L
            widx += 1
        else:
            r['N_w'], r['widx'] = 0 if first_nonrepl else int(rng.integers(1, K)), -1
            first_nonrepl = False
        rows_ev.append((r['window_id'], r['vehicle_day'], r['recording_id'], r['city_stratum'], r['fold'], r['N_w'], r['L_w'], r['replaceable'], r['widx'], repr(r['v0'])))
    fdir = os.path.join(out, 'features')
    os.makedirs(fdir, exist_ok=True)
    write_csv(os.path.join(fdir, 'eval_windows.csv'), ['window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold', 'N_w', 'L_w', 'replaceable', 'widx', 'ego_speed_t0_mps'], rows_ev)
    write_csv(os.path.join(fdir, 'windows_index.csv'), ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w', 'row_offset', 'n_rows', 'cand_offset'], rows_wi)
    write_csv(os.path.join(fdir, 'columns_v1_0.csv'), ['table', 'position', 'name', 'definition'], [('x_o', j, nm, 'synthetic') for j, nm in enumerate(FV.X_O_NAMES)])
    np.save(os.path.join(fdir, 'index_oi.npy'), np.array(idx_oi, dtype=np.int32).reshape(-1, 4))
    np.save(os.path.join(fdir, 'hcv_m_o.npy'), np.array(m_o, dtype=np.float64).reshape(-1, K))
    np.save(os.path.join(fdir, 'hcv_m_i.npy'), np.array(m_i, dtype=np.float64))
    np.save(os.path.join(fdir, 'x_o.npy'), np.concatenate(x_o).astype(np.float64))
    man = {nm: {'bytes': os.path.getsize(os.path.join(fdir, nm)), 'sha256': sha_file(os.path.join(fdir, nm))} for nm in sorted(os.listdir(fdir))}
    with open(os.path.join(fdir, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1, sort_keys=True)
    # ---- history cache index and input list
    cdir = os.path.join(out, 'cache')
    os.makedirs(cdir, exist_ok=True)
    metas, cwindows = {}, []
    for j, r in enumerate(W):
        n_occ = K if r['replaceable'] else r['N_w']
        slots = ['ego'] + ['obj%02d' % q for q in range(n_occ)] + [None] * (K - n_occ)
        cands = ['z%03d' % q for q in range(r['L_w'])]
        metas[r['window_id']] = {'window_id': r['window_id'], 'N_w': r['N_w'], 'L_w': r['L_w'], 'slot_ids': slots, 'cand_ids': cands, 'n_occ': n_occ, 'h5_group': 'grp_%05d' % j}
        cwindows.append({'window_id': r['window_id'], 'key': r['key'], 'vehicle_day': r['vehicle_day'], 'coverage': 'original', 'slot_ids': slots, 'candidate_ids': cands,
                         'shard_sha256': sha_bytes(b'shard%d' % j), 'history_sha256': sha_bytes(b'history%d' % j)})
    bindings = {k: sha_bytes(k.encode()) for k in ('h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256')}
    csha = write_json(os.path.join(cdir, 'INDEX.json'), {'schema': 'cl787-history-v1', 'K': K, 'slots': SLOTS, 'bindings': bindings, 'windows': cwindows})
    ilist = os.path.join(out, 'INPUT_WINDOWS.jsonl')
    with open(ilist, 'wb') as f:
        f.write(b''.join((canon({'window_id': r['window_id']}) + '\n').encode() for r in W))
    with open(os.path.join(out, 'groups.json'), 'wb') as f:
        f.write((canon({w: m['h5_group'] for w, m in metas.items()}) + '\n').encode())
    # ---- MTR ledgers (index folder beside w/)
    led = {}
    t = np.arange(1, 31) / 10.0
    for s in systems:
        ldir = os.path.join(out, 'ledger_s%d' % s)
        idir = os.path.join(ldir, 'index')
        os.makedirs(os.path.join(ldir, 'w'), exist_ok=True)
        os.makedirs(idir, exist_ok=True)
        srng = np.random.default_rng([seed, s])
        rows = []
        for r in W:
            m = metas[r['window_id']]
            acts = action_rows(m['slot_ids'], m['cand_ids'])
            n = len(acts)
            assert n == len(actions_for(m['slot_ids'], m['cand_ids']))
            mode = np.linspace(-2.5, 2.5, QUERIES)
            base = np.zeros((QUERIES, 30, 2))
            base[:, :, 0] = r['v0'] * t + 0.3 * mode[:, None] * t / 3.0
            base[:, :, 1] = 0.05 * mode[:, None] * t ** 2 / 3.0
            p0 = srng.dirichlet(np.full(QUERIES, 0.3))
            traj = np.empty((n, QUERIES, 30, 2), dtype=np.float32)
            prob = np.empty((n, QUERIES), dtype=np.float32)
            kept = np.empty((n, KEPT), dtype=np.int64)
            for j in range(n):
                tj = base
                pj = p0
                if j:
                    ang, amp = srng.uniform(0, 2 * np.pi), srng.uniform(0.02, 0.6)
                    tj = base + amp * np.array([np.cos(ang), np.sin(ang)])[None, None, :] * (t / 3.0)[None, :, None]
                    pj = np.abs(p0 + 0.004 * srng.normal(size=QUERIES))
                traj[j], prob[j] = tj, (pj / pj.sum()).astype(np.float32)
                if j and j % 11 == 0:                      # an exact tie at the top: the lower query index must win
                    a, b = np.argsort(-prob[j])[:2]
                    prob[j, a] = prob[j, b] = (prob[j, a] + prob[j, b]) / 2
                top = int(np.argmax(prob[j]))
                others = srng.permutation(np.setdiff1d(np.arange(QUERIES), [top]))[:KEPT - 1]
                order = srng.permutation(np.concatenate([[top], others]))   # returned order is not sorted by probability here
                kept[j] = order
            arr = dict(traj=traj, probs=prob, top1=np.argmax(prob, axis=1).astype(np.int64), kept_ids=kept, kept_traj=traj[np.arange(n)[:, None], kept],
                       a_type=np.array([{'S0': 0, 'D': 1, 'R': 2}[a['kind']] for a in acts], dtype=np.int8),
                       o_slot=np.array([a['slot'] for a in acts], dtype=np.int16), i_index=np.array([a['candidate'] for a in acts], dtype=np.int32))
            buf = io.BytesIO()
            np.savez(buf, **arr)
            data = buf.getvalue()
            name = 'w/%s.npz' % r['window_id'][:24]
            with open(os.path.join(ldir, name), 'wb') as f:
                f.write(data)
            rows.append({'window_id': r['window_id'], 'key': r['key'], 'vehicle_day': r['vehicle_day'], 'slot_ids': m['slot_ids'], 'candidate_ids': m['cand_ids'], 'actions': acts,
                         'input_sha256': [sha_bytes(('%s%d' % (r['window_id'], j)).encode()) for j in range(n)], 'batches': [list(x) for x in batch_slices(n, 'formal')],
                         'file': name, 'shard_sha256': sha_bytes(data)})
        run = 'synthetic-mtr-%d' % s
        head = {'schema': 'cl829-mtr-index-v1', 'packing': 'formal', 'batch_size': 128, 'K': K, 'slots': SLOTS, 'queries': QUERIES, 'store': 'full', 'cache_sha256': csha,
                'scientific_ledger': False, 'input_list_sha256': sha_file(ilist), 'model': {'seed': s, 'run_id': run, 'checkpoint_sha256': sha_bytes(run.encode()), 'float32_matmul_precision': 'highest'}}
        hsha = write_json(os.path.join(idir, 'HEADER.json'), head)
        write_json(os.path.join(idir, 'INDEX.json'), {'header_sha256': hsha, 'windows': rows})
        led[s] = (idir, run)
    counts = []
    for a in range(5):
        ws = [r for r in W if r['fold'] == a]
        counts.append([len({r['vehicle_day'] for r in ws}), len({r['recording_id'] for r in ws}), len(ws), sum(r['replaceable'] for r in ws)])
    return {'out': out, 'features': fdir, 'cache': cdir, 'input_list': ilist, 'ledgers': led, 'counts': counts, 'metas': metas, 'windows': W, 'n': len(W)}


def binding(info, system, code_table, runtime, family='A', label_seed=1, fixture=None, delay=5, maxrt=3600, period=5):
    fdir, cdir = info['features'], info['cache']
    ldir, run = info['ledgers'][system]
    with open(os.path.join(fdir, 'MANIFEST.json'), encoding='utf-8') as f:
        man = json.load(f)
    files = {nm: man[nm]['sha256'] for nm in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy', 'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')}
    return {'schema': 'cl449-blindfit-binding-v1', 'system': system, 'mode': 'standin', 'fixture': fixture,
            'labels': {'kind': 'standin', 'family': family, 'label_seed': label_seed}, 'code': code_table, 'runtime': runtime,
            'publish_delay_s': delay, 'publish_period_s': period, 'max_runtime_s': maxrt, 'expected_fold_counts': info['counts'],
            'inputs': {'features_dir': fdir, 'features_manifest_sha256': sha_file(os.path.join(fdir, 'MANIFEST.json')), 'features_files': files,
                       'folds_csv': os.path.join(info['out'], 'folds.csv'), 'folds_csv_sha256': sha_file(os.path.join(info['out'], 'folds.csv')), 'split': 'synthetic',
                       'cache_dir': cdir, 'cache_index_sha256': sha_file(os.path.join(cdir, 'INDEX.json')), 'input_list': info['input_list'],
                       'input_list_sha256': sha_file(info['input_list']), 'ledger_dir': ldir, 'ledger_header_sha256': sha_file(os.path.join(ldir, 'HEADER.json')),
                       'ledger_index_sha256': sha_file(os.path.join(ldir, 'INDEX.json')), 'ledger_batch_size': 128, 'run_id': run, 'checkpoint_sha256': sha_bytes(run.encode())}}


def make_h5(info, path, nan_window=None):
    """Writer-shaped synthetic dev H5: one group per window; center_gt_trajs (60, 4) float32, center_gt_trajs_mask (60,) float32."""
    import h5py
    rng = np.random.default_rng(7)
    with h5py.File(path, 'w') as f:
        for r in info['windows']:
            g = f.create_group(info['metas'][r['window_id']]['h5_group'])
            xy = np.zeros((60, 4), dtype=np.float32)
            t = np.arange(1, 61) / 10.0
            xy[:, 0] = r['v0'] * t + 0.1 * rng.normal(size=60)
            xy[:, 1] = 0.05 * rng.normal(size=60)
            xy[:, 2:] = rng.normal(size=(60, 2))
            mask = np.ones(60, dtype=np.float32)
            mask[50:] = 0.0
            xy[50:] = 0.0
            if r['window_id'] == nan_window:
                xy[11, 1] = np.nan
            g.create_dataset('center_gt_trajs', data=xy)
            g.create_dataset('center_gt_trajs_mask', data=mask)
