"""CL254 training-split driver (machine holding the training H5; SPEC_CL254_v1_1.md a3828752..., supplement 01).

Subcommands
  inventory - step 1, CPU, no future field: per root, every record's center_objects_id (records visited in on-disk
              address order); for the ego records (center_objects_id == cfg['ego_id']) track_index_to_predict,
              obj_trajs_mask and scenario_id.  Writes one index csv per root (address order) and INVENTORY.json.
  pathcheck - spec 1 'forward path check': the same reader (read_inputs) and forward (forward_batch) on a pack of
              200 dev records (label-free S0 inputs taken from the 241 cache, stored under the H5 field names) against
              the ledger S0 outputs stored in the pack.  No future field exists in the pack.
  run       - step 5.  A spawned worker reads the ego records of every root once, in order (inputs + the training
              truth), forwards S0 once per seed and returns e / e_mix / u to the parent through a pipe; the worker
              then exits (GPU released).  The parent computes T1 (TR), T2 (TR), tables T10 / T3 and their use on TR,
              writes the aggregates and per-record scalars, then waits for the dev-fitted P10 table (aggregates only,
              brought from 241) to compute the descriptive reverse direction.  Trajectories are never written.
  synth     - builds a small synthetic H5 root (random arrays, same field names) for the engineering dry run.
"""
import argparse
import csv
import hashlib
import json
import math
import multiprocessing as mp
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl247_core as Z  # noqa: E402
import cl254_core as K  # noqa: E402

INPUT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask', 'track_index_to_predict')
TRUTH_FIELDS = ('center_gt_trajs', 'center_gt_trajs_mask')          # same names / frames / validity logic as H5Truth
PATH_TOL_M = 1e-5
GIB = float(1 << 30)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def strip(o):
    if isinstance(o, dict):
        return {str(k): strip(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip(v) for v in o]
    if isinstance(o, np.floating):
        o = float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.ndarray):
        return strip(o.tolist())
    if isinstance(o, float) and not math.isfinite(o):
        return repr(o)
    return o


def dump(path, obj):
    tmp = path + '.part'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(strip(obj), f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def dec(v):
    if isinstance(v, bytes):
        return v.decode('utf-8')
    if isinstance(v, np.ndarray):
        return dec(v.reshape(-1)[0]) if v.size == 1 else str(v)
    return str(v)


def check_files(cfg):
    got = {}
    for name, (path, want) in sorted(cfg['files'].items()):
        got[name] = sha256_file(path)
        if got[name] != want:
            raise RuntimeError('%s SHA %s != %s' % (name, got[name], want))
    from cl131.common import tools_sha256
    got['tools_sha256'] = tools_sha256()
    if got['tools_sha256'] != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256 %s' % got['tools_sha256'])
    return got


# ================================================================================================ shared reader / forward
def read_inputs(g):
    """The label-free model inputs of one H5 record, exactly as stored."""
    out = {f: g[f][()] for f in INPUT_FIELDS[:4]}
    out['ti'] = int(np.asarray(g['track_index_to_predict'][()]).reshape(()))
    return out


def forward_batch(adapter, items):
    """One S0 forward of a batch of records through cl131.model_adapter.LabelFreeAutoBot.forward."""
    return adapter.forward(np.stack([x['obj_trajs'] for x in items]), np.stack([x['obj_trajs_mask'] for x in items]),
                           np.stack([x['map_polylines'] for x in items]), np.stack([x['map_polylines_mask'] for x in items]),
                           np.array([x['ti'] for x in items], dtype=np.int64))


class FakeAdapter:
    """Engineering dry run only (cfg['fake_model']): a deterministic numpy stand-in, no network, no GPU."""

    def __init__(self, seed):
        self.seed = int(seed)
        self.identity = {'fake': True, 'seed': self.seed}

    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        b = len(obj_trajs)
        t = 0.1 * np.arange(1, 61, dtype=np.float32)
        traj = np.zeros((b, 6, 60, 5), dtype=np.float32)
        probs = np.zeros((b, 6), dtype=np.float32)
        for j in range(b):
            row = np.asarray(obj_trajs[j][int(track_index[j])], dtype=np.float32)
            v = float(np.hypot(row[20, 35], row[20, 36]))
            for k in range(6):
                traj[j, k, :, 0] = (v + 0.3 * (k - 2) + 0.01 * (self.seed % 7)) * t
                traj[j, k, :, 1] = 0.05 * (k - 3) * t
                probs[j, k] = 1.0 + ((j + k + self.seed) % 6)
            probs[j] /= probs[j].sum()
        return traj, probs


def load_adapters(cfg, log):
    if cfg.get('fake_model'):
        return {int(s['system']): FakeAdapter(s['system']) for s in cfg['seeds']}, {'fake_model': True}
    import torch
    from cl131 import model_adapter as MA
    from cl131.common import load_json
    if not torch.cuda.is_available():
        raise RuntimeError('no CUDA device')
    free, total = torch.cuda.mem_get_info(torch.device(cfg['device']))
    info = {'device': cfg['device'], 'gpu_name': torch.cuda.get_device_name(torch.device(cfg['device'])),
            'free_gib_before_load': free / GIB, 'total_gib': total / GIB}
    log('[cl254] GPU free %.2f GiB of %.2f' % (free / GIB, total / GIB))
    if free / GIB < float(cfg['min_free_gib']):
        raise RuntimeError('GPU free memory %.2f GiB < %s GiB' % (free / GIB, cfg['min_free_gib']))
    bound = load_json(cfg['bound_json'])
    ad = {}
    for s in cfg['seeds']:
        ad[int(s['system'])] = MA.load_checkpoint_model(cfg['unitraj_root'], bound, s['ckpt'], s['ckpt_sha256'], cfg['device'],
                                                        cfg['matmul_precision'])
    info['identity'] = {str(k): v.identity for k, v in ad.items()}
    return ad, info


# ================================================================================================ recording attribution
def recording_of(cfg, group_name, scenario_id, lookup):
    """Recording of a training record, or None.  cfg['recording_source']: 'none' | 'lookup' (scenario_id -> recording
    from the table named in the config, read once by the caller)."""
    if cfg.get('recording_source', 'none') == 'lookup':
        return lookup.get(scenario_id)
    return None


def load_recording_lookup(cfg):
    if cfg.get('recording_source', 'none') != 'lookup':
        return {}
    out = {}
    with open(cfg['recording_lookup'], newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            out[r['scenario_id']] = r['recording_id']
    return out


# ================================================================================================ inventory (step 1)
def inventory(cfg, out_dir, log):
    import h5py
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    os.makedirs(out_dir)
    fchk = check_files(cfg)
    res = {'roots': [], 'files': fchk, 'started': started, 'fields_opened': ['center_objects_id', 'track_index_to_predict',
                                                                           'obj_trajs_mask', 'scenario_id']}
    ego_id = cfg['ego_id']
    tot = {'records': 0, 'ego': 0, 'hist_fail': 0, 'ti_nonzero': 0}
    seen = set()
    dup = 0
    for ri, root in enumerate(cfg['roots']):
        t0 = time.time()
        n = n_ego = hist_fail = ti_nz = 0
        with h5py.File(root['h5'], 'r') as f, open(os.path.join(out_dir, 'INDEX_%02d.csv' % ri), 'w', newline='', encoding='utf-8') as fo:
            w = csv.writer(fo, lineterminator='\n')
            w.writerow(['group', 'scenario_id', 'track_index', 'hist_ok', 'address'])
            names = list(f)
            addr = np.array([f.id.links.get_info(nm.encode('utf-8')).u for nm in names], dtype=np.int64)
            for i in np.argsort(addr, kind='mergesort'):          # on-disk order: one sequential pass
                name = names[int(i)]
                g = f[name]
                n += 1
                if dec(g['center_objects_id'][()]) != ego_id:
                    continue
                n_ego += 1
                ti = int(np.asarray(g['track_index_to_predict'][()]).reshape(()))
                m = np.asarray(g['obj_trajs_mask'][()]).astype(bool)[ti]
                ok = bool(m[list(K.HIST_NEED)].all())
                sid = dec(g['scenario_id'][()])
                dup += int(sid in seen)
                seen.add(sid)
                hist_fail += int(not ok)
                ti_nz += int(ti != 0)
                w.writerow([name, sid, ti, int(ok), int(addr[int(i)])])
        row = {'root_id': root['root_id'], 'records': n, 'h_count': root['h_count'], 'records_equal_h_count': n == root['h_count'],
               'ego_records': n_ego, 'ego_hist_19_20_invalid': hist_fail, 'ego_track_index_nonzero': ti_nz,
               'seconds': round(time.time() - t0, 1)}
        res['roots'].append(row)
        for k_, v_ in (('records', n), ('ego', n_ego), ('hist_fail', hist_fail), ('ti_nonzero', ti_nz)):
            tot[k_] += v_
        log('[cl254 inventory] %s' % json.dumps(row))
        dump(os.path.join(out_dir, 'INVENTORY.partial.json'), res)
    res['total'] = dict(tot, ego_scenarios=len(seen), ego_duplicate_scenario_records=dup)
    res['finished'] = time.strftime('%Y-%m-%d %H:%M:%S %z')
    dump(os.path.join(out_dir, 'INVENTORY.json'), res)
    return 0


def read_index(index_dir, ri):
    with open(os.path.join(index_dir, 'INDEX_%02d.csv' % ri), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


# ================================================================================================ path check
def pathcheck(cfg, pack, out_dir, log):
    import h5py
    os.makedirs(out_dir)
    fchk = check_files(cfg)
    adapters, ginfo = load_adapters(cfg, log)
    bs = int(cfg['batch_size'])
    res = {'files': fchk, 'gpu': ginfo, 'pack_sha256': sha256_file(pack), 'batch_size': bs, 'systems': {},
           'criterion': 'max |x, y| difference over the 6 modes and 60 output frames <= 1e-5 m and identical Top-1'}
    ok_all = True
    with h5py.File(pack, 'r') as f:
        names = sorted(f.keys())
        wids = [dec(f[nm].attrs['window_id']) for nm in names]
        if wids != sorted(wids):
            raise RuntimeError('pack not in window_id order')
        res['records'] = len(names)
        res['first_window'], res['last_window'] = wids[0], wids[-1]
        res['pack_fields'] = sorted(f[names[0]].keys())
        for sysv, ad in sorted(adapters.items()):
            mx_xy = mx_xy30_top1 = mx_all = mx_p = 0.0
            top_same = 0
            for st in range(0, len(names), bs):
                chunk = names[st:st + bs]
                traj, probs = forward_batch(ad, [read_inputs(f[nm]) for nm in chunk])
                for j, nm in enumerate(chunk):
                    lt = np.asarray(f[nm]['ledger_%d_traj' % sysv][()]); lp = np.asarray(f[nm]['ledger_%d_probs' % sysv][()])
                    d = np.abs(traj[j].astype(np.float64) - lt.astype(np.float64))
                    mx_xy = max(mx_xy, float(d[..., :2].max())); mx_all = max(mx_all, float(d.max()))
                    mx_p = max(mx_p, float(np.abs(probs[j].astype(np.float64) - lp.astype(np.float64)).max()))
                    k_new = int(np.argmax(np.asarray(probs[j], dtype=np.float64))); k_led = int(np.argmax(np.asarray(lp, dtype=np.float64)))
                    top_same += int(k_new == k_led)
                    mx_xy30_top1 = max(mx_xy30_top1, float(d[k_led, :30, :2].max()))
            ok = bool(mx_xy <= PATH_TOL_M and top_same == len(names))
            ok_all &= ok
            res['systems'][str(sysv)] = {'max_abs_xy_all_modes_60_frames_m': mx_xy, 'max_abs_xy_top1_30_frames_m': mx_xy30_top1,
                                         'max_abs_all_5_outputs': mx_all, 'max_abs_probability': mx_p,
                                         'top1_identical': top_same, 'records': len(names), 'pass': ok}
            log('[cl254 pathcheck] %s %s' % (sysv, json.dumps(res['systems'][str(sysv)])))
    res['pass'] = ok_all
    dump(os.path.join(out_dir, 'PATHCHECK.json'), res)
    return 0 if ok_all else 3


# ================================================================================================ worker (scan + forward)
def worker(cfg, index_dir, conn):
    def log(s):
        print(s, file=sys.stderr, flush=True)
    try:
        import h5py
        from cl131 import cache_build as CB
        lookup = load_recording_lookup(cfg)
        adapters, ginfo = load_adapters(cfg, log)
        systems = sorted(adapters)
        conn.send(('gpu', ginfo))
        bs = int(cfg['batch_size'])
        for ri, root in enumerate(cfg['roots']):
            t0 = time.time()
            idx = read_index(index_dir, ri)
            cnt = {'ego': len(idx), 'fail_future30': 0, 'fail_hist1920': 0, 'fail_both': 0, 'included': 0, 'index_hist_mismatch': 0,
                   'cv_none': 0}
            acc = {k_: [] for k_ in ('group', 'scenario', 'rec', 'v0', 'a0', 'tier', 'ti', 'dt')}
            U, E, EM, ADE = [], {s: [] for s in systems}, {s: [] for s in systems}, {s: [] for s in systems}
            batch, by, bcv = [], [], []

            def flush():
                if not batch:
                    return
                y = np.stack(by)
                U.append(y - np.stack(bcv))
                for s in systems:
                    traj, probs = forward_batch(adapters[s], batch)
                    mq = K.model_quantities(traj, probs, y)
                    E[s].append(mq['e']); EM[s].append(mq['e_mix']); ADE[s].append(mq['ade'])
                del batch[:], by[:], bcv[:]
            with h5py.File(root['h5'], 'r') as f:
                for r in idx:
                    g = f[r['group']]
                    ti = int(np.asarray(g['track_index_to_predict'][()]).reshape(()))
                    ot = g['obj_trajs'][()]
                    om = g['obj_trajs_mask'][()]
                    hq = K.history_quantities(CB, ot[ti], om[ti])
                    gm = np.asarray(g['center_gt_trajs_mask'][()])
                    fut_ok = bool(gm[:C.SCORE_FRAMES].astype(bool).all())
                    cnt['index_hist_mismatch'] += int(hq['hist_ok'] != bool(int(r['hist_ok'])))
                    if not fut_ok or not hq['hist_ok']:
                        cnt['fail_future30'] += int(not fut_ok); cnt['fail_hist1920'] += int(not hq['hist_ok'])
                        cnt['fail_both'] += int((not fut_ok) and (not hq['hist_ok']))
                        continue
                    if hq['cv'] is None:
                        cnt['cv_none'] += 1
                        continue
                    y = np.asarray(g['center_gt_trajs'][()], dtype=np.float64)[:C.SCORE_FRAMES, :2]
                    batch.append({'obj_trajs': ot, 'obj_trajs_mask': om, 'map_polylines': g['map_polylines'][()],
                                  'map_polylines_mask': g['map_polylines_mask'][()], 'ti': ti})
                    by.append(y); bcv.append(hq['cv'])
                    sid = r['scenario_id']
                    acc['group'].append(r['group']); acc['scenario'].append(sid)
                    acc['rec'].append(recording_of(cfg, r['group'], sid, lookup))
                    acc['v0'].append(hq['v0']); acc['a0'].append(hq['a0']); acc['tier'].append(hq['tier']); acc['ti'].append(ti)
                    acc['dt'].append(hq['dt_dev'])
                    cnt['included'] += 1
                    if len(batch) == bs:
                        flush()
                flush()
            n = cnt['included']
            z = np.zeros((0, 30, 2))
            payload = {'root': ri, 'count': cnt, 'seconds': round(time.time() - t0, 1), 'acc': acc,
                       'U': np.concatenate(U) if n else z,
                       'E': {s: (np.concatenate(E[s]) if n else z) for s in systems},
                       'EM': {s: (np.concatenate(EM[s]) if n else z) for s in systems},
                       'ADE': {s: (np.concatenate(ADE[s]) if n else np.zeros(0)) for s in systems}}
            conn.send(('root', payload))
            log('[cl254 worker] root %d %s %s %.0f s' % (ri, root['root_id'], json.dumps(cnt), time.time() - t0))
        calls = {str(s): {'calls': getattr(adapters[s], 'calls', None), 'items': getattr(adapters[s], 'items', None)} for s in systems}
        conn.send(('done', calls))
    except BaseException as exc:  # noqa: BLE001 - reported to the parent, which stops
        import traceback
        traceback.print_exc()
        conn.send(('error', repr(exc)))
    finally:
        conn.close()


# ================================================================================================ parent statistics
def t1_block(Ux, cells, rec, has_rec):
    out = {}
    for cname, m in cells:
        ent = {}
        for ti, tn in zip(K.T_IDX, K.T_NAMES):
            ent[tn] = {'window': K.dist_stats(Ux[m, ti])}
            if has_rec:
                ent[tn]['recording'] = K.dist_stats_w(Ux[:, ti], K.rec_weights(rec, m))
        out[cname] = ent
    return out


def t2_block(src, cells, rec, has_rec):
    """src (n, 30, 2): mean / median of x, y at t = 10, 20, 30 for every cell."""
    out = {}
    for cname, m in cells:
        ent = {}
        for ci, cn in enumerate(('x', 'y')):
            for ti, tn in zip(K.T_IDX, K.T_NAMES):
                e = {'window': K.mean_median(src[m, ti, ci])}
                if has_rec:
                    e['recording'] = K.mean_median(src[:, ti, ci], K.rec_weights(rec, m))
                ent['%s|%s' % (cn, tn)] = e
        out[cname] = ent
    return out


def ade_block(ade, st3, rec, has_rec):
    out = {}
    for l in range(3):
        m = st3 == l
        e = {'window': {'n': int(m.sum()), 'mean': float(ade[m].mean()) if m.any() else math.nan}}
        if has_rec:
            e['recording'] = {'n': int(m.sum()), 'mean': K.wmean(ade, K.rec_weights(rec, m))}
        out['P3=%s' % K.P3_NAMES[l]] = e
    return out


def gain_means(G, st3, rec, has_rec):
    out = {'all': {'window': {'n': int(len(G)), 'mean': float(G.mean())}}}
    if has_rec:
        out['all']['recording'] = {'mean': K.wmean(G, K.rec_weights(rec, np.ones(len(G), dtype=bool)))}
    for l in range(3):
        m = st3 == l
        out['P3=%s' % K.P3_NAMES[l]] = {'window': {'n': int(m.sum()), 'mean': float(G[m].mean()) if m.any() else math.nan}}
        if has_rec:
            out['P3=%s' % K.P3_NAMES[l]]['recording'] = {'mean': K.wmean(G, K.rec_weights(rec, m))}
    return out


def avg_tree(trees):
    """Arithmetic mean over systems of every numeric leaf (counts stay equal across systems)."""
    t0 = trees[0]
    if isinstance(t0, dict):
        return {k_: avg_tree([t[k_] for t in trees]) for k_ in t0}
    if isinstance(t0, (int, float, np.integer, np.floating)) and not isinstance(t0, bool):
        return float(np.mean([float(t) for t in trees]))
    return t0


def run(cfg, index_dir, out_dir, log):
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    fchk = check_files(cfg)
    systems = sorted(int(s['system']) for s in cfg['seeds'])
    ctx = mp.get_context('spawn')
    parent_conn, child_conn = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=worker, args=(cfg, index_dir, child_conn))
    proc.start()
    child_conn.close()
    parts, gpu, calls = [], None, None
    while True:
        try:
            kind, val = parent_conn.recv()
        except EOFError:
            kind, val = 'error', 'worker closed the pipe without a result'
        if kind == 'gpu':
            gpu = val
        elif kind == 'root':
            parts.append(val)
            log('[cl254] received root %d: %s' % (val['root'], json.dumps(val['count'])))
        elif kind == 'done':
            calls = val
            break
        else:
            proc.join()
            raise RuntimeError('worker failed: %s' % val)
    proc.join()
    log('[cl254] worker exited rc %s' % proc.exitcode)
    os.makedirs(out_dir)
    # ---------------- assemble (memory only)
    cat = lambda key: np.concatenate([np.asarray(p['acc'][key]) for p in parts])  # noqa: E731
    root_of = np.concatenate([np.full(p['count']['included'], p['root'], dtype=np.int64) for p in parts])
    groups = [g for p in parts for g in p['acc']['group']]
    scen = [g for p in parts for g in p['acc']['scenario']]
    recs = [g for p in parts for g in p['acc']['rec']]
    v0, a0, tier = cat('v0').astype(np.float64), cat('a0').astype(np.float64), cat('tier').astype(np.int64)
    U = np.concatenate([p['U'] for p in parts])
    E = {s: np.concatenate([p['E'][s] for p in parts]) for s in systems}
    EM = {s: np.concatenate([p['EM'][s] for p in parts]) for s in systems}
    ADE = {s: np.concatenate([p['ADE'][s] for p in parts]) for s in systems}
    n = len(v0)
    has_rec = n > 0 and all(r is not None for r in recs)
    rec = np.array(recs) if has_rec else None
    counts = {'roots': [dict(p['count'], root_id=cfg['roots'][p['root']]['root_id'], seconds=p['seconds']) for p in parts]}
    counts['total'] = {k_: int(sum(p['count'][k_] for p in parts)) for k_ in parts[0]['count']}
    counts['TR'] = n
    counts['a0_not_estimable'] = int(np.sum(tier < 0))
    counts['recordings'] = int(len(set(recs))) if has_rec else None
    counts['track_index_nonzero'] = int(np.sum(cat('ti') != 0))
    counts['max_abs_dt_minus_0.1'] = float(np.max(cat('dt'))) if n else 0.0
    counts['duplicate_scenario'] = int(n - len(set(scen)))
    st3 = P.stratum_p3(v0)
    cells = K.cells(st3, tier)
    counts['P3'] = {K.P3_NAMES[l]: int(np.sum(st3 == l)) for l in range(3)}
    counts['P3xA0'] = {nm: int(m.sum()) for nm, m in cells[3:]}
    counts['P3_a0_not_estimable'] = {K.P3_NAMES[l]: int(np.sum((st3 == l) & (tier < 0))) for l in range(3)}
    out = {'meta': {'started': started, 'spec_sha256': cfg['spec_sha256'], 'numpy': np.__version__, 'files': fchk, 'gpu': gpu,
                    'forward_calls': calls, 'batch_size': cfg['batch_size'], 'recording_equal_available': bool(has_rec),
                    'recording_source': cfg.get('recording_source', 'none'), 'host': os.uname().nodename,
                    'script_sha256': {f: sha256_file(os.path.join(HERE, f)) for f in
                                      ('cl254_train.py', 'cl254_core.py', 'cl247_core.py', 'cl244_core.py', 'cl243_core.py', 'cl240_core.py')}},
           'counts': counts}
    # ---------------- T1 (TR)
    out['T1'] = t1_block(U[:, :, 0], cells, rec, has_rec)
    # ---------------- T2 (TR)
    t2 = {}
    for s in systems:
        t2[str(s)] = {'top1': t2_block(E[s], cells, rec, has_rec), 'mix': t2_block(EM[s], cells, rec, has_rec),
                      'ade': ade_block(ADE[s], st3, rec, has_rec)}
    t2['cv'] = t2_block(-U, cells, rec, has_rec)
    t2['average'] = avg_tree([t2[str(s)] for s in systems])
    out['T2'] = t2
    # ---------------- T3: tables fitted on TR, and T10 used on TR itself
    tables, own = {}, {}
    for s in systems:
        t10 = K.fit_t10(E[s], v0)
        t3 = K.fit_t3(E[s], v0)
        tables[str(s)] = {'T10': K.table_to_json(t10), 'T3': K.table_to_json(t3)}
        g, miss = K.apply_table(E[s], K.strata_for(v0, t10['cuts']), t10['table'])
        own[str(s)] = dict(gain_means(g, st3, rec, has_rec), missing_layer_records=miss)
    own['average'] = avg_tree([own[str(s)] for s in systems])
    out['T3_TR'] = {'T10_on_TR': own}
    tb = {'spec_sha256': cfg['spec_sha256'], 'n_TR': n, 'systems': tables}
    dump(os.path.join(out_dir, 'TR_TABLES.json'), tb)
    # ---------------- per-record scalars (allowed: v0, a0, layer, u_x / e_x at three times, ADE)
    with open(os.path.join(out_dir, 'TR_RECORD_SCALARS.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['root', 'group', 'recording', 'v0', 'a0', 'a0_tier', 'P3'] + ['u_x_%s' % t for t in K.T_NAMES] +
                   ['e_x_%s|%d' % (t, s) for s in systems for t in K.T_NAMES] + ['ade_mm|%d' % s for s in systems])
        for k in range(n):
            w.writerow([int(root_of[k]), groups[k], '' if recs[k] is None else recs[k], repr(float(v0[k])), repr(float(a0[k])),
                        int(tier[k]), int(st3[k])] + [repr(float(U[k, t, 0])) for t in K.T_IDX] +
                       [repr(float(E[s][k, t, 0])) for s in systems for t in K.T_IDX] + [repr(float(ADE[s][k])) for s in systems])
    out['meta']['tables_done'] = time.strftime('%Y-%m-%d %H:%M:%S %z')
    dump(os.path.join(out_dir, 'SUMMARY_TRAIN.json'), out)
    with open(os.path.join(out_dir, 'tables.done'), 'w') as f:
        f.write(sha256_file(os.path.join(out_dir, 'TR_TABLES.json')) + '\n')
    log('[cl254] tables written; waiting for the dev-fitted P10 table')
    # ---------------- reverse direction (descriptive): dev-fitted P10 table used on TR
    src, ready = os.path.join(out_dir, 'DEV_TABLE_IN.json'), os.path.join(out_dir, 'DEV_TABLE_IN.ready')
    deadline = time.time() + 3600.0 * float(cfg['wait_dev_table_hours'])
    while not os.path.exists(ready):
        if time.time() > deadline:
            log('[cl254] no dev table before the deadline')
            dump(os.path.join(out_dir, 'REVERSE.json'), {'status': 'timeout'})
            return 5
        time.sleep(10)
    want = open(ready).read().split()[0]
    got = sha256_file(src)
    if got != want:
        dump(os.path.join(out_dir, 'REVERSE.json'), {'status': 'sha mismatch', 'got': got, 'want': want})
        return 6
    dv = json.load(open(src, encoding='utf-8'))
    rev = {'dev_table_sha256': got, 'systems': {}}
    for s in systems:
        t = K.table_from_json(dv['systems'][str(s)]['DEV10_all_replaceable'])
        g, miss = K.apply_table(E[s], K.strata_for(v0, t['cuts']), t['table'])
        rev['systems'][str(s)] = dict(gain_means(g, st3, rec, has_rec), missing_layer_records=miss)
    rev['average'] = avg_tree([rev['systems'][str(s)] for s in systems])
    rev['status'] = 'ok'
    rev['finished'] = time.strftime('%Y-%m-%d %H:%M:%S %z')
    dump(os.path.join(out_dir, 'REVERSE.json'), rev)
    return 0


# ================================================================================================ synthetic root (dry run)
def synth(out_h5, n, seed):
    import h5py
    r = np.random.default_rng(seed)
    with h5py.File(out_h5, 'w') as f:
        for j in range(n):
            g = f.create_group('synth_sample-%06d' % j)
            ego = (j % 3) != 2
            v = float(r.choice([0.0, 0.2, 2.0, 8.0, 14.0]))
            a = float(r.normal(0, 0.8))
            tau = 0.1 * (np.arange(21) - 20)
            ot = np.zeros((15, 21, 39), dtype=np.float32)
            ot[0, :, 0] = v * tau + 0.5 * a * tau ** 2
            ot[0, :, 32] = 0.1 * np.arange(21)
            ot[0, 20, 35] = v
            ot[1:] = r.normal(0, 5, size=(14, 21, 39)).astype(np.float32)
            om = np.ones((15, 21), dtype=bool)
            if j % 11 == 0:
                om[0, 19] = False
            if j % 13 == 0:
                om[0, 12] = False
            tf = 0.1 * np.arange(1, 61)
            gt = np.zeros((60, 4), dtype=np.float32)
            gt[:, 0] = v * tf + 0.5 * a * tf ** 2 + r.normal(0, 0.05, size=60)
            gt[:, 1] = r.normal(0, 0.05, size=60)
            gmk = np.ones(60, dtype=np.float32)
            if j % 17 == 0:
                gmk[25] = 0
            g['obj_trajs'] = ot; g['obj_trajs_mask'] = om
            g['map_polylines'] = r.normal(0, 1, size=(8, 20, 29)).astype(np.float32)
            g['map_polylines_mask'] = np.ones((8, 20), dtype=bool)
            g['track_index_to_predict'] = np.int64(0)
            g['center_objects_id'] = 'ego' if ego else 'obj%d' % j
            g['scenario_id'] = 'sc%06d' % (j // 3)
            g['center_gt_trajs'] = gt; g['center_gt_trajs_mask'] = gmk
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a_ = sub.add_parser('inventory'); a_.add_argument('--config', required=True); a_.add_argument('--out', required=True)
    a_ = sub.add_parser('pathcheck'); a_.add_argument('--config', required=True); a_.add_argument('--pack', required=True)
    a_.add_argument('--out', required=True)
    a_ = sub.add_parser('run'); a_.add_argument('--config', required=True); a_.add_argument('--index', required=True)
    a_.add_argument('--out', required=True)
    a_ = sub.add_parser('synth'); a_.add_argument('--out', required=True); a_.add_argument('--n', type=int, default=600)
    a_.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(argv)
    lg = lambda s: print(s, file=sys.stderr, flush=True)  # noqa: E731
    if a.cmd == 'synth':
        return synth(a.out, a.n, a.seed)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    if a.cmd == 'inventory':
        return inventory(cfg, a.out, lg)
    if a.cmd == 'pathcheck':
        return pathcheck(cfg, a.pack, a.out, lg)
    return run(cfg, a.index, a.out, lg)


if __name__ == '__main__':
    sys.exit(main())
