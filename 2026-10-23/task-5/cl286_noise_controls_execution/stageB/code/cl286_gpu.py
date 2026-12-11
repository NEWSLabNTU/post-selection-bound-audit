"""CL286 GPU stage (spec v0.3 section 4-5 + supplement 01 items 1-5): gate R, gate V, positive forwards, gate 8.

  python -B cl286_gpu.py r     --seed S --out GATE_DIR [--windows FILE]
  python -B cl286_gpu.py v     --seed S --out GATE_DIR --vdata DIR [--windows FILE]
  python -B cl286_gpu.py pos   --seed S --method N1|N1b|N2 --a A --data DATA --out RUN_DIR [--windows FILE]
  python -B cl286_gpu.py rv    --out GATE_DIR                 merge the per-seed R / V records into GATE_R / GATE_V
  python -B cl286_gpu.py seal  --data DATA --out GATE_DIR [--workers N]

Model: the formal adapter cl131.model_adapter.load_checkpoint_model with the formal header's checkpoint, SHA,
matmul precision and determinism, the bound UniTraj root and bound_seed2.json; the resulting identity must equal the
formal ledger header's `model` block key for key.  Batch size and store come from the formal header.

R (supplement 01 item 4): zero amplitude, every N1 draw of every replaceable window, through the shared production
  forward (cl286_forward.forward_noise_window, formal B, q order); nothing is written.  Before the xy30 crop every
  row's six modes x 60 frames x xy are compared with the formal S0 row of the same seed and window; probs and the
  int16 Top-1 of the rows that would be stored are compared with the formal S0 probs / top1.
V (supplement 01 item 3): zero amplitude N2 through the production run_n2 (unchanged cl131.ledger.run_window); after
  each shard is committed it is read back with load_shard, compared array by array and side field by side field
  with the formal shard of the same window, its SHA and the verdict are appended to V_<seed>.jsonl, then the shard
  (only this task's file) is deleted.  Inputs: the perturbed copies handed to run_window must be byte-equal to the
  cache sources.
pos: run_noise / run_n2 at the registered amplitude into DATA (supplement 01 item 1, /home; item 2, 1 TB stop line).
seal (gate 8): every positive file is read once, SHA-256 computed, shards parsed from the same bytes and checked
  against the committed index and the plan; PREDICTION_SHA256_CL286.txt lists path, bytes, SHA, seed, method, a.
No truth is read anywhere in this file.
"""
import argparse
import collections
import hashlib
import inspect
import io
import json
import math
import multiprocessing as mp
import os
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from cl131 import cache_build as CB          # noqa: E402
from cl131 import ledger as L                 # noqa: E402
from cl131 import semantics as S              # noqa: E402
from cl131.common import AGENT_FIELDS, A_S0, load_json, read_jsonl, sha256_file  # noqa: E402
import cl286_forward as F                     # noqa: E402

P = '/home/thsxw/cl131'
CACHE = P + '/formal_s20261007/cache_v2'
SEEDS = ('20261006', '20261007', '20261008')
LEDGER = {s: P + '/formal_s%s/ledger' % s for s in SEEDS}
LEDGER_HEADER_SHA = {'20261006': '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491',
                     '20261007': '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
                     '20261008': '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42'}
CACHE_HEADER_SHA = 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'
UNITRAJ = ('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/'
           'UniTraj_dea7c744_worker_patch')
BOUND_JSON = P + '/formal_s20261007/code/bound_seed2.json'
BOUND_SHA = 'f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'
CUBLAS = ':4096:8'
DEVICE = 'cuda:0'                     # inside the process; the physical card is chosen by CUDA_VISIBLE_DEVICES
R_FAIL_M, R_INVESTIGATE_M = 1e-3, 1e-4
EXPECT = {'replaceable': 2455, 'windows': 2915, 'rows': 1647996, 'actions': 1688922}
MAX_FAIL = 50


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def log(s):
    print('[%s] %s' % (now(), s), flush=True)


def wjson(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def code_bindings():
    names = ('cl286_forward.py', 'cl286_gpu.py', 'cl286_gates.py', 'cl286_analysis.py', 'cl286_constructed.py',
             'tests/cl286_reference.py')
    return {'code_sha256': {n: sha256_file(os.path.join(HERE, n)) for n in names if os.path.exists(os.path.join(HERE, n))},
            'tools_sha256': F.tools_sha256(), 'cache_header_sha256': sha256_file(os.path.join(CACHE, 'HEADER.json')),
            'formal_ledger_header_sha256': {s: sha256_file(os.path.join(LEDGER[s], 'HEADER.json')) for s in SEEDS}}


def formal_header(seed):
    hp = os.path.join(LEDGER[seed], 'HEADER.json')
    if sha256_file(hp) != LEDGER_HEADER_SHA[seed]:
        raise F.Stop('formal ledger header SHA differs: %s' % seed)
    if sha256_file(os.path.join(CACHE, 'HEADER.json')) != CACHE_HEADER_SHA:
        raise F.Stop('cache header SHA differs')
    return load_json(hp)


def load_adapter(seed):
    """Formal adapter for `seed`; its identity must equal the formal header's model block."""
    from cl131 import model_adapter as MA
    hdr = formal_header(seed)
    m = hdr['model']
    if os.environ.get('CUBLAS_WORKSPACE_CONFIG') != CUBLAS:
        raise F.Stop('CUBLAS_WORKSPACE_CONFIG is %r, formal %r' % (os.environ.get('CUBLAS_WORKSPACE_CONFIG'), CUBLAS))
    if sha256_file(BOUND_JSON) != BOUND_SHA:
        raise F.Stop('bound json SHA differs')
    ad = MA.load_checkpoint_model(UNITRAJ, load_json(BOUND_JSON), m['checkpoint_path'], m['checkpoint_sha256'], DEVICE,
                                  m['matmul_precision'], deterministic=m['deterministic'])
    diff = sorted(k for k in set(m) | set(ad.identity) if m.get(k) != ad.identity.get(k))
    if diff:
        raise F.Stop('adapter identity differs from the formal header model block: %s'
                     % {k: (m.get(k), ad.identity.get(k)) for k in diff})
    import torch
    env = {'CUDA_VISIBLE_DEVICES': os.environ.get('CUDA_VISIBLE_DEVICES'), 'CUBLAS_WORKSPACE_CONFIG': CUBLAS,
           'gpu_name': torch.cuda.get_device_name(0), 'torch_deterministic': torch.are_deterministic_algorithms_enabled(),
           'cudnn_deterministic': torch.backends.cudnn.deterministic, 'cudnn_benchmark': torch.backends.cudnn.benchmark,
           'float32_matmul_precision': torch.get_float32_matmul_precision(), 'pid': os.getpid(),
           'python': sys.version.split()[0], 'numpy': np.__version__}
    return ad, hdr, env


def window_list(path):
    _, crows, widx = F.window_order(CACHE)
    wids = sorted(widx, key=lambda s: s.encode('utf-8'))
    if path:
        keep = set(l.strip() for l in open(path, encoding='utf-8') if l.strip())
        wids = [x for x in wids if x in keep]
    return wids, crows, widx


def gpu_mem():
    import torch
    return {'max_allocated': int(torch.cuda.max_memory_allocated()), 'max_reserved': int(torch.cuda.max_memory_reserved())}


# ================================================================================================ gate R
def r_call_chain():
    """File:line evidence that N1 and N1b share every step after the input rows (spec section 4, R paragraph)."""
    def where(fn):
        lines, start = inspect.getsourcelines(fn)
        return {'file': os.path.relpath(inspect.getsourcefile(fn), HERE), 'start': start, 'end': start + len(lines) - 1}

    def method_lines(fn):
        lines, start = inspect.getsourcelines(fn)
        return [{'line': start + i, 'code': l.strip()} for i, l in enumerate(lines) if 'method' in l]

    return {
        'production_entry': {'run_noise': where(F.run_noise), 'forward_noise_window': where(F.forward_noise_window),
                             'noise_moves': where(F.noise_moves), 'build_noise_rows': where(F.build_noise_rows),
                             'shift_row': where(F.shift_row), 'draw_vectors': where(F.draw_vectors),
                             'write_shard': where(F.write_shard), 'read_noise_shard': where(F.read_noise_shard),
                             'adapter_forward': where(__import__('cl131.model_adapter', fromlist=['x']).LabelFreeAutoBot.forward)},
        'lines_naming_method': {'run_noise': method_lines(F.run_noise),
                                'forward_noise_window': method_lines(F.forward_noise_window)},
        'argument': ('the method enters forward_noise_window only through draw_vectors (not called at amplitude 0), '
                     'noise_moves (returns (slot, None) moves at amplitude 0, which shift_row skips) and the side '
                     'fields method/exp; batching (start = 0, B, ...), the adapter call, the row assignment '
                     'traj[start:start+b] = t[:, :, :30, :2], probs, top1, write_shard and read_noise_shard take no '
                     'method argument; run_noise names the output directory and validates the method only.  Gate P '
                     'showed the zero-amplitude rows of N1 and N1b byte-equal to the cache S0 for every draw; gate K '
                     'covered the writer / reader of both methods.  One R pass per seed (method N1 path) therefore '
                     'covers N1b.'),
        'storage': 'supplement 01 item 4: R compares in memory and writes nothing'}


def cmd_r(a):
    seed = a.seed
    ad, hdr, env = load_adapter(seed)
    B, store = int(hdr['batch_size']), hdr['store']
    if store != 'full':
        raise F.Stop('formal store is %s; R needs the full 60-frame S0' % store)
    wids, crows, widx = window_list(a.windows)
    lrows = L._ledger_rows(LEDGER[seed])
    st = collections.Counter()
    mx = {'traj_m': 0.0, 'probs': 0.0, 'stored_traj_m': 0.0}
    arg = {'traj_m': None, 'probs': None}
    hist = collections.Counter()
    fails, t0, started = [], time.time(), now()
    edges = (0.0, 1e-6, 1e-5, 1e-4, 1e-3)
    for n, wid in enumerate(wids, 1):
        meta, _ = CB.load_window(CACHE, dict(crows[wid], npz_file=None))
        k, Lw = F.window_counts(meta)
        if k * Lw == 0:
            st['windows_L0'] += 1
            continue
        formal, fside = L.load_shard(LEDGER[seed], lrows[wid])
        s0 = np.flatnonzero(formal['a_type'] == A_S0)
        if len(s0) != 1 or int(s0[0]) != 0:
            raise F.Stop('%s: formal shard S0 rows %s' % (wid, s0.tolist()))
        ref = formal['traj'][0]
        ref_xy = ref[..., :2].astype(np.float64)
        ref_p = formal['probs'][0].astype(np.float64)
        _, arrays = CB.load_window(CACHE, crows[wid])

        def observe_out(start, t, p):
            if t.shape[1:] != ref.shape or t.dtype != np.float32 or p.dtype != np.float32:
                raise F.Stop('%s: adapter output %s %s' % (wid, t.shape, t.dtype))
            d = np.abs(t[..., :2].astype(np.float64) - ref_xy).reshape(t.shape[0], -1).max(axis=1)
            dp = np.abs(p.astype(np.float64) - ref_p).max(axis=1)
            st['batches'] += 1
            st['rows_observed'] += t.shape[0]
            for x in d:
                hist[next((('<=%g' % e) for e in edges if x <= e), '>1e-3')] += 1
            j = int(np.argmax(d))
            if d[j] > mx['traj_m']:
                mx['traj_m'], arg['traj_m'] = float(d[j]), {'window_id': wid, 'q': start + j}
            j = int(np.argmax(dp))
            if dp[j] > mx['probs']:
                mx['probs'], arg['probs'] = float(dp[j]), {'window_id': wid, 'q': start + j}

        out, side = F.forward_noise_window(ad, meta, arrays, widx[wid], 'N1', None, 0.0, B, observe_out=observe_out)
        nrow = k * Lw
        if out['traj'].shape != (nrow, 6, 30, 2) or side['n_rows'] != nrow:
            raise F.Stop('%s: stored row shape %s' % (wid, out['traj'].shape))
        ds = float(np.abs(out['traj'].astype(np.float64) - ref_xy[:, :30, :]).max())
        mx['stored_traj_m'] = max(mx['stored_traj_m'], ds)
        bad = int(np.count_nonzero(out['top1'] != formal['top1'][0]))
        st['top1_diff'] += bad
        if bad and len(fails) < MAX_FAIL:
            fails.append({'window_id': wid, 'top1_diff_rows': bad})
        if not np.array_equal(out['top1'], np.argmax(out['probs'], axis=-1).astype(np.int16)):
            raise F.Stop('%s: stored top1 is not argmax' % wid)
        st['rows'] += nrow
        st['windows'] += 1
        st['batches_expected'] += math.ceil(nrow / B)
        if n % 200 == 0:
            log('R %s %d/%d windows, %d rows, max traj %.3e m, %.0f s' % (seed, n, len(wids), st['rows'], mx['traj_m'],
                                                                         time.time() - t0))
    full = a.windows is None
    num_ok = mx['traj_m'] <= R_FAIL_M and st['top1_diff'] == 0
    cover_ok = st['rows'] == st['rows_observed'] and st['batches'] == st['batches_expected'] and \
        (not full or (st['windows'] == EXPECT['replaceable'] and st['rows'] == EXPECT['rows']))
    rec = {'gate': 'R', 'seed': seed, 'started': started, 'finished': now(), 'seconds': round(time.time() - t0, 1),
           'batch_size': B, 'store_formal': store, 'counts': dict(st), 'max_abs_traj_xy_60f_m': mx['traj_m'],
           'argmax_traj': arg['traj_m'], 'max_abs_probs': mx['probs'], 'argmax_probs': arg['probs'],
           'max_abs_stored_xy30_m': mx['stored_traj_m'], 'top1_diff': st['top1_diff'], 'row_traj_diff_hist': dict(hist),
           'needs_investigation_gt_1e-4_m': mx['traj_m'] > R_INVESTIGATE_M, 'numeric_gate_ok': num_ok,
           'coverage_ok': cover_ok, 'fail_samples': fails, 'adapter_identity': ad.identity, 'env': env,
           'adapter_calls': ad.calls, 'adapter_items': ad.items, 'gpu_mem': gpu_mem(), 'windows_file': a.windows,
           'bindings': code_bindings(), 'truth_read': False, 'written_bytes': 0,
           'passed': bool(num_ok and cover_ok)}
    wjson(os.path.join(a.out, 'GATE_R_%s.json' % seed), rec)
    log(json.dumps({'R': seed, 'passed': rec['passed'], 'max_traj_m': mx['traj_m'], 'top1_diff': st['top1_diff']}))
    return 0 if rec['passed'] else 2


# ================================================================================================ gate V
def side_compare(fside, mside):
    """Every formal side field must be equal; the CL286 shard may only add the 'cl286' block."""
    diff = sorted(k for k in fside if fside.get(k) != mside.get(k))
    extra = sorted(set(mside) - set(fside) - {'cl286'})
    return diff, extra


def cmd_v(a):
    seed = a.seed
    ad, hdr, env = load_adapter(seed)
    B = int(hdr['batch_size'])
    wids, crows, widx = window_list(a.windows)
    vdir = os.path.join(a.vdata, seed, 'ledger')
    lrows = L._ledger_rows(LEDGER[seed])
    recp = os.path.join(a.out, 'V_%s.jsonl' % seed)
    st = collections.Counter()
    fails, t0, started = [], time.time(), now()
    held = {}

    def fail(msg, wid):
        st['failures'] += 1
        if len(fails) < MAX_FAIL:
            fails.append({'window_id': wid, 'msg': msg})

    def observe(info):
        wid = info['window_id']
        s0, cand = L.window_batches(info['meta'], info['arrays'])
        ok = all(S.arrays_equal(info['s0p'][f], s0[f]) and S.arrays_equal(info['candp'][f], cand[f]) for f in AGENT_FIELDS)
        ok = ok and all(d is None for (_, _, _, d) in info['objects'])
        held[wid] = ok
        if not ok:
            fail('zero-amplitude source copies differ from the cache', wid)

    def after_commit(row, side):
        wid = row['window_id']
        path = os.path.join(vdir, row['file'])
        nbytes = os.path.getsize(path)
        mine, mside = L.load_shard(vdir, row)
        ref, fside = L.load_shard(LEDGER[seed], lrows[wid])
        arr_diff = sorted(k for k in set(ref) | set(mine) if k not in ref or k not in mine or not S.arrays_equal(ref[k], mine[k]))
        n_el = {k: (int(np.count_nonzero(np.ascontiguousarray(ref[k]).view(np.uint8) != np.ascontiguousarray(mine[k]).view(np.uint8)))
                    if k in ref and k in mine and ref[k].shape == mine[k].shape and ref[k].dtype == mine[k].dtype else None)
                for k in arr_diff}
        sdiff, sextra = side_compare(fside, mside)
        n = int(side['n_actions'])
        eq = not arr_diff and not sdiff and not sextra and held.get(wid, False) and n == int(lrows[wid]['n_actions'])
        if not eq:
            fail('arrays %s side %s extra %s input_ok %s' % (arr_diff, sdiff, sextra, held.get(wid)), wid)
        os.remove(path)                      # supplement 01 item 3: only the shard this task just wrote
        gone = not os.path.exists(path)
        rec = {'window_id': wid, 'shard_sha256': row['sha256'], 'bytes': nbytes, 'n_actions': n,
               'batches': math.ceil(n / B), 'formal_shard_sha256': lrows[wid]['sha256'], 'equal': bool(eq),
               'array_diff': arr_diff, 'array_diff_bytes': n_el, 'side_diff': sdiff, 'side_extra': sextra,
               'input_copies_equal': held.get(wid), 'deleted': gone, 'time': now()}
        with open(recp, 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec, sort_keys=True) + '\n')
        st['shards'] += 1
        st['actions'] += n
        st['batches'] += math.ceil(n / B)
        st['bytes_written'] += nbytes
        st['equal'] += int(eq)
        st['deleted'] += int(gone)
        st['max_shard_bytes'] = max(st['max_shard_bytes'], nbytes)
        if st['shards'] % 200 == 0:
            log('V %s %d shards, %d actions, %d unequal, %.0f s' % (seed, st['shards'], st['actions'], st['failures'],
                                                                   time.time() - t0))

    stats = F.run_n2(CACHE, LEDGER[seed], vdir, ad, seed, None, windows=wids, amplitude=0.0, observe=observe,
                     after_commit=after_commit, header_extra={'role': 'gate V zero pass, shards deleted after compare'},
                     log=log)
    left = [x for x in os.listdir(os.path.join(vdir, 'w'))] if os.path.isdir(os.path.join(vdir, 'w')) else []
    full = a.windows is None
    recs = {}
    for r in read_jsonl(recp):
        recs[r['window_id']] = r
    unequal = sum(1 for r in recs.values() if not r['equal'])
    cover_ok = set(recs) == set(wids) and (not full or (len(recs) == EXPECT['windows'] and
                                                       sum(r['n_actions'] for r in recs.values()) == EXPECT['actions']))
    rec = {'gate': 'V', 'seed': seed, 'started': started, 'finished': now(), 'seconds': round(time.time() - t0, 1),
           'batch_size': B, 'run_n2_stats': stats, 'counts': dict(st), 'windows_recorded': len(recs),
           'actions_recorded': sum(r['n_actions'] for r in recs.values()),
           'batches_recorded': sum(r['batches'] for r in recs.values()), 'unequal_shards': unequal,
           'files_left_in_w': len(left), 'record_file': recp, 'record_sha256': sha256_file(recp),
           'ledger_index_sha256': sha256_file(os.path.join(vdir, 'LEDGER.jsonl')),
           'header_sha256': sha256_file(os.path.join(vdir, 'HEADER.json')), 'fail_samples': fails,
           'adapter_identity': ad.identity, 'env': env, 'adapter_calls': ad.calls, 'adapter_items': ad.items,
           'gpu_mem': gpu_mem(), 'windows_file': a.windows, 'bindings': code_bindings(), 'truth_read': False,
           'coverage_ok': cover_ok, 'passed': bool(unequal == 0 and st['failures'] == 0 and cover_ok and not left)}
    wjson(os.path.join(a.out, 'GATE_V_%s.json' % seed), rec)
    log(json.dumps({'V': seed, 'passed': rec['passed'], 'shards': len(recs), 'unequal': unequal}))
    return 0 if rec['passed'] else 2


def cmd_rv(a):
    out = {}
    for g in ('R', 'V'):
        per = {}
        for s in SEEDS:
            p = os.path.join(a.out, 'GATE_%s_%s.json' % (g, s))
            per[s] = load_json(p) if os.path.exists(p) else None
        ok = all(per[s] is not None and per[s]['passed'] and per[s]['windows_file'] is None for s in SEEDS)
        rec = {'gate': g, 'seeds': {s: (None if per[s] is None else {
            'record_sha256': sha256_file(os.path.join(a.out, 'GATE_%s_%s.json' % (g, s))), 'passed': per[s]['passed']})
            for s in SEEDS}, 'merged': now(), 'bindings': code_bindings(), 'truth_read': False, 'passed': ok}
        if g == 'R':
            got = [per[s] for s in SEEDS if per[s]]
            rec.update({'max_abs_traj_xy_60f_m': max((x['max_abs_traj_xy_60f_m'] for x in got), default=None),
                        'max_abs_probs': max((x['max_abs_probs'] for x in got), default=None),
                        'top1_diff': sum(x['top1_diff'] for x in got),
                        'rows': sum(x['counts'].get('rows', 0) for x in got),
                        'batches': sum(x['counts'].get('batches', 0) for x in got),
                        'needs_investigation_gt_1e-4_m': any(x['needs_investigation_gt_1e-4_m'] for x in got),
                        'call_chain': r_call_chain(), 'one_pass_per_seed': True})
        else:
            got = [per[s] for s in SEEDS if per[s]]
            rec.update({'shards': sum(x['windows_recorded'] for x in got), 'unequal_shards': sum(x['unequal_shards'] for x in got),
                        'actions': sum(x['actions_recorded'] for x in got), 'batches': sum(x['batches_recorded'] for x in got),
                        'bytes_written_then_deleted': sum(x['counts'].get('bytes_written', 0) for x in got)})
        wjson(os.path.join(a.out, 'GATE_%s.json' % g), rec)
        out[g] = ok
    log(json.dumps(out))
    return 0 if all(out.values()) else 2


# ================================================================================================ positive forwards
def share_dir(data, seed, method, a_idx):
    if method == 'N2':
        return os.path.join(data, 'N2', seed, str(a_idx), 'ledger')
    return os.path.join(data, method, seed, str(a_idx))


def cmd_pos(a):
    seed, method, ai = a.seed, a.method, int(a.a)
    if ai not in range(len(F.AMPS[method])):
        raise SystemExit('amplitude index')
    ad, hdr, env = load_adapter(seed)
    B = int(hdr['batch_size'])
    wids = window_list(a.windows)[0] if a.windows else None
    out_dir = share_dir(a.data, seed, method, ai)
    t0, started = time.time(), now()
    if method == 'N2':
        stats = F.run_n2(CACHE, LEDGER[seed], out_dir, ad, seed, ai, windows=wids, log=log)
    else:
        stats = F.run_noise(CACHE, LEDGER[seed], out_dir, ad, seed, method, ai, B, windows=wids, log=log)
    rec = {'seed': seed, 'method': method, 'a': ai, 'amplitude': F.AMPS[method][ai], 'out_dir': out_dir,
           'started': started, 'finished': now(), 'seconds': round(time.time() - t0, 1), 'stats': stats,
           'batch_size': B, 'adapter_identity': ad.identity, 'env': env, 'adapter_calls': ad.calls,
           'adapter_items': ad.items, 'gpu_mem': gpu_mem(), 'windows_file': a.windows, 'bindings': code_bindings(),
           'truth_read': False}
    wjson(os.path.join(a.out, 'POS_%s_%s_%d.json' % (seed, method, ai)), rec)
    log(json.dumps({'pos': [seed, method, ai], 'stats': stats, 'seconds': rec['seconds']}))
    return 0


# ================================================================================================ gate 8 (seal)
def seal_share(task):
    data, seed, method, ai = task
    d = share_dir(data, seed, method, ai)
    idx_name = 'LEDGER.jsonl' if method == 'N2' else 'INDEX.jsonl'
    fails, lines = [], []

    def fail(msg):
        if len(fails) < MAX_FAIL:
            fails.append({'share': [seed, method, ai], 'msg': msg})

    def sha_of(rel):
        p = os.path.join(d, rel)
        with open(p, 'rb') as f:
            data_ = f.read()
        return data_, hashlib.sha256(data_).hexdigest()

    rel_root = os.path.relpath(d, data)
    hdr_bytes, hdr_sha = sha_of('HEADER.json')
    idx_bytes, idx_sha = sha_of(idx_name)
    hdr = json.loads(hdr_bytes.decode('utf-8'))
    rows = [json.loads(l) for l in idx_bytes.decode('utf-8').splitlines() if l.strip()]
    amp = F.AMPS[method][ai]
    if method == 'N2':
        ok_h = hdr['cl286']['method'] == 'N2' and hdr['cl286']['a'] == ai and hdr['cl286']['amplitude'] == amp and \
            hdr['cl286']['seed'] == seed
    else:
        ok_h = hdr['method'] == method and hdr['a'] == ai and hdr['amplitude'] == amp and hdr['seed'] == seed
    if not ok_h:
        fail('header binding')
    by_w = {}
    for r in rows:
        if r['window_id'] in by_w:
            fail('index has the window twice: %s' % r['window_id'])
        by_w[r['window_id']] = r
    _, crows, widx = F.window_order(CACHE)
    plan = {}
    for wid in crows:
        meta, _ = CB.load_window(CACHE, dict(crows[wid], npz_file=None))
        k, Lw = F.window_counts(meta)
        if method == 'N2':
            plan[wid] = 1 + k + k * Lw
        elif k * Lw:
            plan[wid] = k * Lw
    if set(by_w) != set(plan):
        fail('index windows differ from the plan: missing %d extra %d' % (len(set(plan) - set(by_w)), len(set(by_w) - set(plan))))
    on_disk = set(os.listdir(os.path.join(d, 'w')))
    listed = set(os.path.basename(r['file']) for r in by_w.values())
    if on_disk != listed:
        fail('files in w/ differ from the index: unlisted %d missing %d' % (len(on_disk - listed), len(listed - on_disk)))
    total_bytes, n_rows = len(hdr_bytes) + len(idx_bytes), 0
    lines.append((os.path.join(rel_root, 'HEADER.json'), len(hdr_bytes), hdr_sha))
    lines.append((os.path.join(rel_root, idx_name), len(idx_bytes), idx_sha))
    for wid in sorted(by_w, key=lambda s: s.encode('utf-8')):
        r = by_w[wid]
        try:
            b, h = sha_of(r['file'])
        except OSError as e:
            fail('%s unreadable: %s' % (wid, e))
            continue
        if h != r['sha256']:
            fail('%s SHA differs from the committed index' % wid)
        with np.load(io.BytesIO(b), allow_pickle=False) as z:
            arr = {k: z[k] for k in z.files}
        side = json.loads(bytes(arr.pop('side_json')).decode('utf-8'))
        n = plan.get(wid)
        if method == 'N2':
            good = side['window_id'] == wid and int(side['n_actions']) == n == len(arr['probs']) and \
                arr['traj'].shape == (n, 6, 60, 5) and side['cl286']['a'] == ai and side['cl286']['amplitude'] == amp \
                and r['n_actions'] == n
        else:
            good = side['window_id'] == wid and side['n_rows'] == n == r['n_rows'] and arr['traj'].shape == (n, 6, 30, 2) \
                and arr['probs'].shape == (n, 6) and arr['top1'].shape == (n,) and side['a'] == ai and \
                side['amplitude'] == amp and side['method'] == method and side['seed'] == seed
        good = good and np.array_equal(np.argmax(arr['probs'], axis=-1).astype(np.int16), arr['top1'])
        if not good:
            fail('%s content does not match plan / index' % wid)
        n_rows += len(arr['probs'])
        total_bytes += len(b)
        lines.append((os.path.join(rel_root, r['file']), len(b), h))
    return {'share': '%s|%s|%d' % (seed, method, ai), 'files': len(lines), 'bytes': total_bytes, 'rows': n_rows,
            'windows': len(by_w), 'failures': len(fails), 'fail_samples': fails,
            'lines': [(p, nb, h, seed, method, ai, amp) for (p, nb, h) in lines]}


def cmd_seal(a):
    tasks = [(a.data, s, m, i) for s in SEEDS for m in ('N1', 'N1b', 'N2') for i in range(len(F.AMPS[m]))]
    t0, started = time.time(), now()
    res = []
    with mp.get_context('fork').Pool(a.workers) as pool:
        for r in pool.imap_unordered(seal_share, tasks, chunksize=1):
            res.append(r)
            log('seal %s: %d files, %d B, %d failures' % (r['share'], r['files'], r['bytes'], r['failures']))
    res.sort(key=lambda r: r['share'])
    allines = sorted((l for r in res for l in r['lines']), key=lambda l: l[0].encode('utf-8'))
    listp = os.path.join(a.out, 'PREDICTION_SHA256_CL286.txt')
    with open(listp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# CL286 positive predictions, one line per file: sha256  bytes  seed  method  a  amplitude  path '
                '(relative to %s)\n' % a.data)
        for p, nb, h, s, m, i, amp in allines:
            f.write('%s  %d  %s  %s  %d  %r  %s\n' % (h, nb, s, m, i, amp, p))
    exp_rows = {'N1': EXPECT['rows'], 'N1b': EXPECT['rows'], 'N2': EXPECT['actions']}
    rows_ok = all(r['rows'] == exp_rows[r['share'].split('|')[1]] for r in res)
    nfail = sum(r['failures'] for r in res)
    rec = {'gate': '8-seal', 'started': started, 'finished': now(), 'seconds': round(time.time() - t0, 1),
           'data': a.data, 'shares': {r['share']: {k: r[k] for k in ('files', 'bytes', 'rows', 'windows', 'failures')}
                                      for r in res},
           'files': len(allines), 'bytes': sum(l[1] for l in allines), 'list_file': listp,
           'list_sha256': sha256_file(listp), 'failures': nfail,
           'fail_samples': [x for r in res for x in r['fail_samples']][:MAX_FAIL], 'rows_ok': rows_ok,
           'n_shares': len(res), 'bindings': code_bindings(), 'truth_read': False,
           'passed': nfail == 0 and rows_ok and len(res) == 30}
    wjson(os.path.join(a.out, 'GATE_SEAL.json'), rec)
    log(json.dumps({'seal': rec['passed'], 'files': rec['files'], 'bytes': rec['bytes'], 'list_sha256': rec['list_sha256']}))
    return 0 if rec['passed'] else 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('r', 'v', 'rv', 'pos', 'seal'))
    ap.add_argument('--seed', choices=SEEDS)
    ap.add_argument('--method', choices=('N1', 'N1b', 'N2'))
    ap.add_argument('--a')
    ap.add_argument('--out', required=True)
    ap.add_argument('--vdata')
    ap.add_argument('--data')
    ap.add_argument('--windows')
    ap.add_argument('--workers', type=int, default=6)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    try:
        return {'r': cmd_r, 'v': cmd_v, 'rv': cmd_rv, 'pos': cmd_pos, 'seal': cmd_seal}[a.cmd](a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
