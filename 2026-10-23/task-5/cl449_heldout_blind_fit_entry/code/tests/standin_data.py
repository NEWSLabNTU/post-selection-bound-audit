"""Synthetic stand-in inputs in the real file formats (feature table, folds.csv, cache index, ledgers, binding).
Test tooling only: never imported by the worker.  Deterministic for a given seed."""
import csv
import hashlib
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for p in (ROOT, os.path.join(ROOT, 'frozen', 'cl162v12'), os.path.join(ROOT, 'frozen', 'cl131')):
    if p not in sys.path:
        sys.path.insert(0, p)

K = 14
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


def fold_rows(days_by_stratum):
    rows = []
    for st, days in days_by_stratum.items():
        hs = sorted((sha_bytes(('selector-fold-v1|' + d).encode('utf-8')), d) for d in days)
        for r, (h, d) in enumerate(hs):
            rows.append((d, st, r, r % 5, h))
    return rows


def make(out, seed=0, n_days=(12, 3), recs=(1, 3), wins=(3, 6), p_repl=0.85, Lmax=4):
    """Writer-shaped stand-in (CL449 supplement 02 item 4, see WRITER_SHAPES)."""
    from cl162 import features_v1 as FV
    from cl131 import common as CM
    rng = np.random.default_rng(seed)
    os.makedirs(out, exist_ok=True)
    strata = {}
    for si, nd in enumerate(n_days):
        st = ('synthville', '未认证')[si]          # second stratum: the non-ASCII unauthenticated-source key
        strata[st] = ['2021.%02d.%02d_veh-%02d' % (1 + si, 1 + d, 10 + si) for d in range(nd)]
    frows = fold_rows(strata)
    fold_of = {r[0]: (r[1], r[3]) for r in frows}
    write_csv(os.path.join(out, 'folds.csv'), ['vehicle_day', 'city_stratum', 'rank_in_stratum', 'fold', 'sha256'], frows)
    # ---- windows
    W = []
    for st, days in strata.items():
        for d in days:
            for r in range(int(rng.integers(recs[0], recs[1] + 1))):
                rec = '%s.%02d.00.00_%s' % (d.split('_')[0], 8 + r, d.split('_')[1])
                for w in range(int(rng.integers(wins[0], wins[1] + 1))):
                    anchor = 1600000000000000 + 10 ** 6 * (37 * w + 1000 * r) + \
                        int(sha_bytes(('%s|%d|%d' % (d, r, w)).encode())[:6], 16) % 1000
                    repl = bool(rng.random() < p_repl)
                    L = int(rng.integers(1, Lmax + 1)) if repl else 0
                    W.append({'window_id': '%s|%d|ego' % (rec, anchor), 'vehicle_day': d, 'recording_id': rec,
                              'city_stratum': st, 'fold': fold_of[d][1], 'L_w': L, 'replaceable': int(repl),
                              'v0': float(rng.choice([0.0, rng.uniform(0, 0.5), rng.uniform(0.5, 5), rng.uniform(5, 15)]))})
    W.sort(key=lambda r: r['window_id'].encode('utf-8'))
    widx = 0
    rows_ev, rows_wi = [], []
    idx_oi, m_o, m_i, x_o = [], [], [], []
    row_off = cand_off = 0
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
    first_nonrepl = True
    for r in W:
        if r['replaceable']:
            r['N_w'] = K + r['L_w']                        # writer identity L = max(N - 14, 0)
        else:
            r['N_w'] = 0 if first_nonrepl else int(rng.integers(0, K + 1))   # one S0-only window, then 0..14 objects
            first_nonrepl = False
        if r['replaceable']:
            r['widx'] = widx
            L = r['L_w']
            rows_wi.append((widx, r['window_id'], r['vehicle_day'], r['recording_id'], r['N_w'], L, row_off, K * L, cand_off))
            for o in range(1, K + 1):
                for i in range(L):
                    idx_oi.append((widx, o, i, K + 1 + i))
            mo = rng.normal(size=K); mi = rng.normal(size=L)
            if widx % 7 == 3:
                mo[2] = np.nan; mi[0] = np.nan          # writer encodes unavailable H_cv geometry as NaN
            m_o.append(mo); m_i.extend(mi.tolist())
            xo = rng.normal(size=(K, 43))
            xo[0, ctx_pos[16]] = r['v0'] + 0.1 * rng.normal()
            xo[0, ctx_pos[17]] = 2.0 * r['v0'] + abs(rng.normal())
            x_o.append(xo)
            row_off += K * L; cand_off += L; widx += 1
        else:
            r['widx'] = -1
        rows_ev.append((r['window_id'], r['vehicle_day'], r['recording_id'], r['city_stratum'], r['fold'], r['N_w'],
                        r['L_w'], r['replaceable'], r['widx'], repr(r['v0'])))
    fdir = os.path.join(out, 'features')
    os.makedirs(fdir, exist_ok=True)
    write_csv(os.path.join(fdir, 'eval_windows.csv'), ['window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold',
                                                       'N_w', 'L_w', 'replaceable', 'widx', 'ego_speed_t0_mps'], rows_ev)
    write_csv(os.path.join(fdir, 'windows_index.csv'), ['widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w',
                                                        'row_offset', 'n_rows', 'cand_offset'], rows_wi)
    write_csv(os.path.join(fdir, 'columns_v1_0.csv'), ['table', 'position', 'name', 'definition'],
              [('x_o', j, nm, 'synthetic') for j, nm in enumerate(FV.X_O_NAMES)])
    np.save(os.path.join(fdir, 'index_oi.npy'), np.array(idx_oi, dtype=np.int32).reshape(-1, 4))
    np.save(os.path.join(fdir, 'hcv_m_o.npy'), np.array(m_o, dtype=np.float64).reshape(-1, K))
    np.save(os.path.join(fdir, 'hcv_m_i.npy'), np.array(m_i, dtype=np.float64))
    np.save(os.path.join(fdir, 'x_o.npy'), np.concatenate(x_o).astype(np.float64))
    man = {}
    for nm in sorted(os.listdir(fdir)):
        man[nm] = {'bytes': os.path.getsize(os.path.join(fdir, nm)), 'sha256': sha_file(os.path.join(fdir, nm))}
    with open(os.path.join(fdir, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1, sort_keys=True)
    # ---- cache index with real per-window metadata and NPZ files (digests of the actual bytes)
    cdir = os.path.join(out, 'cache')
    os.makedirs(os.path.join(cdir, 'w'), exist_ok=True)
    tools = CM.tools_sha256()
    cheader = {'split': 'synthetic', 'tools_sha256': tools, 'version': 'cl131-cache-1', 'K': 14, 'A': 15,
               'window_list_sha256': sha_bytes(b'synthetic window list'), 'h5_sha256': None}   # writer: nullable H5 SHA
    with open(os.path.join(cdir, 'HEADER.json'), 'w', encoding='utf-8') as f:
        f.write(canon(cheader) + '\n')
    npz_sha, metas = {}, {}
    with open(os.path.join(cdir, 'WINDOWS.jsonl'), 'w', encoding='utf-8') as f:
        for j, r in enumerate(W):
            key = sha_bytes(r['window_id'].encode())[:24]
            n_occ = K if r['replaceable'] else r['N_w']
            slot_ids = ['ego'] + ['obj%02d' % q for q in range(n_occ)] + [None] * (K - n_occ)   # null padding
            cand_ids = sorted(['c%03d' % q for q in range(r['L_w'])], key=lambda x: x.encode('utf-8'))
            meta = {'window_id': r['window_id'], 'vehicle_day': r['vehicle_day'], 'recording_id': r['recording_id'],
                    'status': 'cached', 'N_w': r['N_w'], 'L_w': r['L_w'], 'slot_ids': slot_ids, 'cand_ids': cand_ids,
                    'n_valid': n_occ + 1, 'n_occ': n_occ, 'h5_group': 'grp_%05d' % j, 'ego_speed_t0_mps': r['v0']}
            mbytes = (canon(meta) + '\n').encode('utf-8')
            with open(os.path.join(cdir, 'w', key + '.json'), 'wb') as g:
                g.write(mbytes)
            buf = io.BytesIO()
            np.savez(buf, s0_obj_trajs=rng.normal(size=(15, 21, 3)).astype(np.float32),
                     s0_obj_trajs_mask=np.ones((15, 21), dtype=bool))
            nbytes = buf.getvalue()
            with open(os.path.join(cdir, 'w', key + '.npz'), 'wb') as g:
                g.write(nbytes)
            npz_sha[r['window_id']] = sha_bytes(nbytes)
            metas[r['window_id']] = meta
            f.write(canon({'window_id': r['window_id'], 'status': 'cached', 'meta_file': 'w/%s.json' % key,
                           'meta_sha256': sha_bytes(mbytes), 'npz_file': 'w/%s.npz' % key,
                           'npz_sha256': npz_sha[r['window_id']]}) + '\n')
    # ---- ledgers (one per system)
    led = {}
    for s in SYSTEMS:
        ldir = os.path.join(out, 'ledger_s%d' % s)
        os.makedirs(os.path.join(ldir, 'w'), exist_ok=True)
        srng = np.random.default_rng([seed, s])
        ck = 'epoch=100-synthetic%d.ckpt' % s
        header = {'batch_size': 128, 'cache_header_sha256': sha_bytes(canon(cheader).encode('utf-8')),
                  'model': {'checkpoint_path': '/synthetic/%s' % ck, 'checkpoint_sha256': sha_bytes(ck.encode()),
                            'matmul_precision': 'highest', 'deterministic': True},
                  'split': 'synthetic', 'store': 'full', 'tools_sha256': tools, 'version': 'cl131-ledger-1'}
        with open(os.path.join(ldir, 'HEADER.json'), 'w', encoding='utf-8') as f:
            f.write(canon(header) + '\n')
        lines = []
        nan_done = False
        t = np.arange(1, 61) / 10.0
        for r in W:
            L = r['L_w']
            meta = metas[r['window_id']]
            n_occ = meta['n_occ']
            acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, n_occ + 1)] + \
                   [(2, o, i) for o in range(1, K + 1) for i in range(L)]
            n = len(acts)
            base = np.zeros((6, 60, 5), dtype=np.float64)
            for m in range(6):
                base[m, :, 0] = r['v0'] * t + 0.3 * (m - 2.5) * t / 6.0
                base[m, :, 1] = 0.05 * (m - 2.5) * t ** 2 / 6.0
                base[m, :, 2:] = 0.5
            p0 = srng.dirichlet(np.ones(6))
            traj = np.empty((n, 6, 60, 5), dtype=np.float32); probs = np.empty((n, 6), dtype=np.float32)
            for j, (kind, o, i) in enumerate(acts):
                tj = base.copy()
                if kind != 0:
                    ang = srng.uniform(0, 2 * np.pi)
                    amp = srng.uniform(0.02, 0.6)
                    tj[:, :, 0] += amp * np.cos(ang) * t / 6.0
                    tj[:, :, 1] += amp * np.sin(ang) * t / 6.0
                pj = p0 if kind == 0 else np.abs(p0 + 0.02 * srng.normal(size=6))
                traj[j] = tj; probs[j] = (pj / pj.sum()).astype(np.float32)
            if r['replaceable'] and not nan_done:      # FP32 writer output without a finiteness guarantee: an unused
                traj[1, :, 3, 0] = np.nan                # deletion row of one replaceable window is non-finite
                probs[1, 2] = np.nan
                nan_done = True
            side = {'window_id': r['window_id'], 'slot_ids': meta['slot_ids'],
                    'cand_ids': meta['cand_ids'], 'cache_npz_sha256': npz_sha[r['window_id']],
                    'n_actions': n, 'post_ids_sha256': [], 'tensor_sha256': [], 'checks': {}}
            arr = {'top1': np.array([int(np.argmax(np.nan_to_num(q.astype(np.float64), nan=-1.0))) for q in probs],
                                    dtype=np.int16), 'probs': probs,
                   'a_type': np.array([a[0] for a in acts], dtype=np.int8),
                   'o_slot': np.array([a[1] for a in acts], dtype=np.int16),
                   'i_index': np.array([a[2] for a in acts], dtype=np.int32), 'traj': traj}
            buf = io.BytesIO()
            np.savez(buf, side_json=np.frombuffer(canon(side).encode('utf-8'), dtype=np.uint8), **arr)
            name = 'w/%s.npz' % sha_bytes(r['window_id'].encode())[:24]
            data = buf.getvalue()
            with open(os.path.join(ldir, name), 'wb') as f:
                f.write(data)
            lines.append(canon({'window_id': r['window_id'], 'file': name, 'sha256': sha_bytes(data), 'n_actions': n,
                                'cache_npz_sha256': npz_sha[r['window_id']]}))
        with open(os.path.join(ldir, 'LEDGER.jsonl'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
        led[s] = (ldir, ck)
    counts = []
    for a in range(5):
        ws = [r for r in W if r['fold'] == a]
        counts.append([len({r['vehicle_day'] for r in ws}), len({r['recording_id'] for r in ws}), len(ws),
                       sum(r['replaceable'] for r in ws)])
    return {'out': out, 'features': fdir, 'cache': cdir, 'ledgers': led, 'counts': counts, 'cache_header': cheader,
            'metas': metas, 'windows': W,
            'n': len(W)}


def binding(info, system, code_table, runtime, family='A', label_seed=1, fixture=None, delay=5, maxrt=3600, period=5):
    fdir, cdir = info['features'], info['cache']
    ldir, ck = info['ledgers'][system]
    with open(os.path.join(fdir, 'MANIFEST.json'), encoding='utf-8') as f:
        man = json.load(f)
    files = {nm: man[nm]['sha256'] for nm in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy',
                                              'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')}
    with open(os.path.join(cdir, 'HEADER.json'), encoding='utf-8') as f:
        ch = json.load(f)
    return {'schema': 'cl449-blindfit-binding-v1', 'system': system, 'mode': 'standin', 'fixture': fixture,
            'labels': {'kind': 'standin', 'family': family, 'label_seed': label_seed},
            'code': code_table, 'runtime': runtime, 'publish_delay_s': delay, 'publish_period_s': period,
            'max_runtime_s': maxrt,
            'expected_fold_counts': info['counts'],
            'inputs': {'features_dir': fdir, 'features_manifest_sha256': sha_file(os.path.join(fdir, 'MANIFEST.json')),
                       'features_files': files, 'folds_csv': os.path.join(info['out'], 'folds.csv'),
                       'folds_csv_sha256': sha_file(os.path.join(info['out'], 'folds.csv')), 'split': 'synthetic',
                       'cache_dir': cdir, 'cache_header_sha256': sha_file(os.path.join(cdir, 'HEADER.json')),
                       'cache_windows_sha256': sha_file(os.path.join(cdir, 'WINDOWS.jsonl')),
                       'cache_header_canonical_sha256': sha_bytes(canon(ch).encode('utf-8')),
                       'ledger_dir': ldir, 'ledger_header_sha256': sha_file(os.path.join(ldir, 'HEADER.json')),
                       'ledger_index_sha256': sha_file(os.path.join(ldir, 'LEDGER.jsonl')), 'ledger_batch_size': 128,
                       'checkpoint_filename': ck, 'checkpoint_sha256': sha_bytes(ck.encode()),
                       'tools_sha256': ch['tools_sha256']}}


WRITER_SHAPES = (
    # (writer, value shape, present in this stand-in, how the entry handles it, independent check)
    ('cache_build.build_window', 'slot_ids with None padding after n_valid (nonreplaceable windows)', 'yes',
     'sidecar must equal metadata incl. nulls; keys = semantics.enumerate_actions', 'T:test_writer_shapes_*'),
    ('cache_build.build_window', 'S0-only window (N_w = 0: no deletion, no swap)', 'yes', 'enumeration has only S0',
     'T:test_writer_shapes_*'),
    ('cache_build.build_window', 'L_w = max(N_w - 14, 0); cand_ids UTF-8 sorted', 'yes', 'checked against metadata and eval table',
     'T:test_writer_shapes_*'),
    ('cache_build.build_cache', 'per-window meta JSON + NPZ, both SHA-indexed in WINDOWS.jsonl', 'yes',
     'meta via load_window (SHA), NPZ byte SHA', 'T:test_cache_payload_tamper_refused'),
    ('cache_build.build_cache', 'header h5_sha256 null (optional hash argument)', 'yes (stand-in); real header has it',
     'real mode compares it with the bound H5 SHA', 'realbind / worker real branch'),
    ('cache_build.build_cache', 'status no_h5_record / t1_fail rows', 'no (not evaluation windows)',
     'refused: every evaluation window must be cached', 'inputs.LabelFree'),
    ('cache_build / ledger', 'appended repair rows in WINDOWS.jsonl / LEDGER.jsonl (duplicate keys)', 'no',
     'line count must equal distinct keys (refused)', 'inputs.LabelFree'),
    ('model_adapter / ledger', 'FP32 traj / probs without a finiteness guarantee', 'yes (one unused deletion row)',
     'only S0 and legal swaps must be finite', 'T:test_writer_shapes_*, F01'),
    ('features_v1', 'H_cv geometry NaN for unavailable objects', 'yes', 'PC.Dev H_cv path; not an F0 input', 'T:test_writer_shapes_*'),
    ('features_v1', 'widx -1 on nonreplaceable rows', 'yes', 'PC.Dev', 'all runs'),
    ('policy_features (folds)', 'non-ASCII unauthenticated-source stratum key', 'yes', 'fold rule per stratum', 'T:test_fold_rule_*'),
    ('policy_features (folds)', 'single-recording day', 'yes', 'agg3 / weights', 'T:test_agg3_and_pdiff_shares_by_hand'),
    ('CL133 H5 writer', 'center_gt_trajs (F, 4) float32 xy vx vy, mask (F,) 0/1, F > 30', 'yes (make_h5)',
     'shape / mask checks, first 30 xy finite before the scorer', 'T:test_real_reader_positive_and_nan'),
    ('CL133 H5 writer', 'NaN xy inside the valid mask', 'yes (make_h5 nan_window)', 'typed non-finite stop (flag 1)',
     'T:test_real_reader_positive_and_nan, F15'),
)


def make_h5(info, path, nan_window=None):
    """Writer-shaped synthetic dev H5 (CL133 layout: one group per centre; center_gt_trajs (60, 4) float32 x y vx vy,
    center_gt_trajs_mask (60,) float32 0/1; masked coordinates zero).  Group names come from the cache metadata."""
    import h5py
    rng = np.random.default_rng(7)
    with h5py.File(path, 'w') as f:
        for r in info['windows']:
            meta = info['metas'][r['window_id']]
            g = f.create_group(meta['h5_group'])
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
            g.create_dataset('obj_trajs_future_state', data=np.zeros((3, 60, 4), dtype=np.float32))
