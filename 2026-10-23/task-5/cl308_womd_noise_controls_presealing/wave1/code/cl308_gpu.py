"""CL308 model stages (spec v0.2 sections 1, 4-6): gate R, gate V, the code pin, positive partitions, seed seal,
read-only consumer acceptance.  No truth anywhere in this file.

  cl308_gpu.py r      --seed S                 zero N1 rows of every window through the checkpoint, in memory
  cl308_gpu.py v      --seed S                 zero N2 ledger, input check before each forward, one temp shard
  cl308_gpu.py pin                             write CODE_PIN.json (after R/V PASS for both seeds)
  cl308_gpu.py pos    --seed S --method M --a I
  cl308_gpu.py seal   --seed S                 verify the ten partitions, write the immutable seed manifest
  cl308_gpu.py accept --seed S                 consumer read of the sealed package
Options: --stub (CPU stub adapter, rehearsal only, writes under work/rehearsal), --windows FILE, --trace FILE.
"""
import argparse
import collections
import inspect
import json
import math
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl308_common as C                                # noqa: E402
from cl308_common import np, Stop                         # noqa: E402
import cl308_forward as F                                 # noqa: E402
from tests import cl308_reference as R                    # noqa: E402

R_FAIL_M, R_INVESTIGATE_M = 1e-3, 1e-4
MAX_FAIL = 50
CTX = {'stub': False, 'root': C.WORK}


def gates_dir():
    return os.path.join(CTX['root'], 'gates')


def data_dir():
    return os.path.join(CTX['root'], 'data')


def require(*names):
    if os.environ.get('CL308_LOCAL_TEST') == '1':          # local synthetic harness only
        return
    for n in names:
        p = os.path.join(C.WORK, 'gates', 'GATE_%s.json' % n)
        if not os.path.exists(p) or not json.load(open(p, encoding='utf-8')).get('passed'):
            raise Stop('missing PASS receipt %s' % n)
    st = os.path.join(C.WORK, 'status')
    stops = [x for x in os.listdir(st) if x.startswith('STOP')] if os.path.isdir(st) else []
    if stops:
        raise Stop('existing STOP record(s): %s' % stops)


def wjson(name, rec):
    p = os.path.join(gates_dir(), name)
    C.write_json_new(p, dict(rec, written=C.now(), truth_read=False, stub=CTX['stub']))
    return p


# ------------------------------------------------------------------------------------------------ adapters
class Finite:
    """The formal adapter, with CL250's FiniteForward checks (forward_cl250_r3.py:51-59)."""

    def __init__(self, ad):
        self.ad, self.identity = ad, ad.identity

    @property
    def calls(self):
        return self.ad.calls

    def forward(self, *a):
        t, p = self.ad.forward(*a)
        if t.shape[1:] != (6, 60, 5) or p.shape[1:] != (6,):
            raise Stop('adapter output shapes %s %s' % (t.shape, p.shape))
        if not (np.isfinite(t).all() and np.isfinite(p).all()):
            raise Stop('nonfinite forward output')
        return t, p


class StubModel:
    """Rehearsal stand-in: deterministic function of the inputs, CPU only, never the checkpoint."""

    def __init__(self, seed):
        self.identity = {'stub': True, 'seed': seed}
        self.calls = 0

    def forward(self, obj_trajs, obj_trajs_mask, mp, mm, ti):
        self.calls += 1
        b = obj_trajs.shape[0]
        base = obj_trajs[:, 0, -1, 0:2].astype(np.float32)
        t = np.zeros((b, 6, 60, 5), dtype=np.float32)
        t[..., 0:2] = base[:, None, None, :] + np.arange(60, dtype=np.float32)[None, None, :, None] * 0.1
        s = obj_trajs[:, 1:, -1, 0].astype(np.float64).sum(axis=1)
        p = np.zeros((b, 6), dtype=np.float32)
        p[np.arange(b), (np.abs(s) * 1000).astype(np.int64) % 6] = 1.0
        return t, p


def load_adapter(seed):
    if CTX['stub']:
        return StubModel(seed), {'stub': True}
    cfg = json.load(open(os.path.join(C.CODE, 'cl308_config.json'), encoding='utf-8'))
    b = cfg['binds'][seed]
    path, sha = C.TRAIN_CONFIG[seed]
    if b['path'] != path or b['sha256'] != sha or C.sha256_file(path) != sha:
        raise Stop('training config binding differs')
    for rel, digest in b['bound_source_sha256'].items():
        if C.sha256_file(os.path.join(C.UNITRAJ, rel)) != digest:
            raise Stop('UniTraj source SHA differs: %s' % rel)
    if C.tools_sha256() != C.TOOLS_SHA:
        raise Stop('CL131 tools SHA differs')
    if os.environ.get('CUBLAS_WORKSPACE_CONFIG') != ':4096:8':
        raise Stop('CUBLAS_WORKSPACE_CONFIG')
    torch = C.set_torch_threads()
    from cl131.model_adapter import load_checkpoint_model
    bound = dict(b['bound_source_sha256'], **b['bound_import_sha256'])
    bound.update(cfg['yaml_shas'])
    ck = C.CHECKPOINT[seed]
    ad = load_checkpoint_model(C.UNITRAJ, bound, ck['path'], ck['sha256'], cfg['device'], cfg['matmul_precision'])
    if ad.identity.get('epoch_completed') != 100 or ad.model.training:
        raise Stop('checkpoint epoch / eval mode')
    hdr = json.load(open(os.path.join(C.ledger_dir(seed), 'HEADER.json'), encoding='utf-8'))
    if hdr['checkpoint']['sha256'] != ck['sha256'] or hdr['matmul_precision'] != 'highest' or \
            hdr['deterministic'] is not True or hdr['batch_size'] != 128:
        raise Stop('formal header binding differs')
    env = {'CUDA_VISIBLE_DEVICES': os.environ.get('CUDA_VISIBLE_DEVICES'), 'gpu_name': torch.cuda.get_device_name(0),
           'device_uuid_formal': hdr.get('device'), 'torch_deterministic': torch.are_deterministic_algorithms_enabled(),
           'cudnn_deterministic': torch.backends.cudnn.deterministic, 'cudnn_benchmark': torch.backends.cudnn.benchmark,
           'float32_matmul_precision': torch.get_float32_matmul_precision(), 'no_grad_in_forward': True,
           'model_training': ad.model.training, 'identity': ad.identity}
    return Finite(ad), env


def gpu_mem():
    if CTX['stub']:
        return None
    import torch
    return {'max_allocated': int(torch.cuda.max_memory_allocated()), 'max_reserved': int(torch.cuda.max_memory_reserved())}


def formal_index(seed):
    return {r['scenario_id']: r for r in json.load(open(os.path.join(C.ledger_dir(seed), 'INDEX.json'), encoding='utf-8'))}


def window_list(ro, path):
    if not path:
        return ro.lexical
    keep = set(open(path, encoding='utf-8').read().split())
    return [x for x in ro.lexical if x in keep]


# ================================================================================================ gate R
def r_call_chain():
    def where(fn):
        lines, start = inspect.getsourcelines(fn)
        return {'file': os.path.basename(inspect.getsourcefile(fn)), 'lines': [start, start + len(lines) - 1],
                'sha256': C.sha256_file(inspect.getsourcefile(fn))}
    src = inspect.getsource(F.forward_noise_window)
    return {'forward_noise_window': where(F.forward_noise_window), 'build_noise_batch': where(F.build_noise_batch),
            'run_partition': where(F.run_partition), 'npz_bytes': where(F.npz_bytes), 'read_shard': where(F.read_shard),
            'lines_naming_method_in_forward_noise_window': [l.strip() for l in src.splitlines() if 'method' in l],
            'argument': 'At amplitude 0 forward_noise_window draws nothing (deltas None) and build_noise_batch returns '
                        'the unshifted repeat of S0 before any method branch; batching (q = 0, B, 2B, ...), the adapter '
                        'call, the xy30 crop, probs, top1, the writer and reader take no method argument. Gate P showed '
                        'every zero row of N1 and N1b byte-equal to the cached S0; gate K covered the writer/reader of '
                        'both. One zero pass therefore serves N1 and N1b.'}


def cmd_r(a):
    seed = a.seed
    if not CTX['stub']:
        require('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')
    t0, started = time.time(), C.now()
    ro = C.Roster()
    ad, env = load_adapter(seed)
    fidx = formal_index(seed)
    B = C.EXPECT['batch_size']
    st = collections.Counter()
    mx = {'traj_m': 0.0, 'probs': 0.0}
    arg = {'traj_m': None, 'probs': None}
    hist = collections.Counter()
    t1d = {}
    per_window_max = {}
    fails = []
    edges = (0.0, 1e-6, 1e-5, 1e-4, 1e-3)
    for n, sid in enumerate(window_list(ro, a.windows), 1):
        C.check_yield()
        k, L = ro.k[sid], ro.L[sid]
        if k * L == 0:
            st['windows_zero_draws'] += 1
            continue
        formal, _, _ = F.read_shard(os.path.join(C.ledger_dir(seed), fidx[sid]['file']), fidx[sid]['sha256'])
        if int(formal['a_type'][0]) != 0:
            raise Stop('%s formal S0 row' % sid)
        ref = formal['traj'][0].astype(np.float64)                 # (6, 30, 2)
        ref_p = formal['probs'][0].astype(np.float64)
        ref_m = int(formal['top1'][0])
        ref_top = ref[ref_m]
        meta, arrays = ro.load(sid)
        wmax = {'d': 0.0, 'q': None, 't1d_mm': 0.0}

        def observe_out(start, t, p, sid=sid, wmax=wmax):
            xy = t[:, :, :30, :2].astype(np.float64)
            d = np.abs(xy - ref[None]).reshape(t.shape[0], -1).max(axis=1)
            dp = np.abs(p.astype(np.float64) - ref_p[None]).max(axis=1)
            st['batches'] += 1
            st['rows_observed'] += t.shape[0]
            st['batch_size_%d' % t.shape[0]] += 1
            for x in d:
                hist[next((('<=%g' % e) for e in edges if x <= e), '>1e-3')] += 1
            j = int(np.argmax(d))
            if d[j] > mx['traj_m']:
                mx['traj_m'], arg['traj_m'] = float(d[j]), {'scenario_id': sid, 'q': start + j, 'batch_start': start,
                                                            'batch_rows': int(t.shape[0])}
            if d[j] > wmax['d']:
                wmax['d'], wmax['q'] = float(d[j]), start + j
            j = int(np.argmax(dp))
            if dp[j] > mx['probs']:
                mx['probs'], arg['probs'] = float(dp[j]), {'scenario_id': sid, 'q': start + j}
            m = np.argmax(p, axis=-1)
            top = xy[np.arange(t.shape[0]), m]                       # (b, 30, 2)
            dist = np.sqrt(((top - ref_top[None]) ** 2).sum(axis=-1)).mean(axis=1) * 1000.0
            wmax['t1d_mm'] = max(wmax['t1d_mm'], float(dist.max()))

        out, side = F.forward_noise_window(ad, meta, arrays, ro.w[sid], 'N1', None, 0.0, B, observe_out=observe_out)
        nrow = k * L
        if out['traj'].shape != (nrow, 6, 30, 2) or side['n_rows'] != nrow:
            raise Stop('%s stored row shape' % sid)
        bad = int(np.count_nonzero(out['top1'] != ref_m))
        st['top1_diff'] += bad
        if bad and len(fails) < MAX_FAIL:
            fails.append({'scenario_id': sid, 'top1_diff_rows': bad})
        if not np.isfinite(out['traj']).all() or not np.isfinite(out['probs']).all():
            raise Stop('%s nonfinite' % sid)
        st['rows'] += nrow
        st['windows'] += 1
        st['batches_expected'] += math.ceil(nrow / B)
        t1d[sid] = wmax['t1d_mm']
        per_window_max[sid] = (wmax['d'], wmax['q'])
        if n % 250 == 0:
            C.log('R %s %d windows, %d rows, max %.3e m, %.0f s' % (seed, n, st['rows'], mx['traj_m'], time.time() - t0))
    full = not a.windows
    vals = np.array(list(t1d.values())) if t1d else np.zeros(0)
    t1d_rec = {'scene_equal_mean_mm': float(vals.mean()) if len(vals) else None,
               'max_mm': float(vals.max()) if len(vals) else None, 'windows': int(len(vals)),
               'windows_gt_0_01_mm': int((vals > 0.01).sum()), 'windows_gt_0_1_mm': int((vals > 0.1).sum()),
               'windows_gt_0': int((vals > 0).sum()),
               'definition': 'per window: max over zero-amplitude rows of the 30-frame mean distance between the '
                             'row\'s Top-1 xy and the formal S0 Top-1 xy (mm); scene-equal mean over windows with rows'}
    inv = None
    if mx['traj_m'] > R_INVESTIGATE_M:
        top = sorted(per_window_max.items(), key=lambda kv: -kv[1][0])[:3]
        inv = investigate(ro, seed, ad, fidx, [x[0] for x in top])
    cover_ok = st['rows'] == st['rows_observed'] and st['batches'] == st['batches_expected'] and \
        (not full or (st['windows'] == C.EXPECT['replaceable'] and st['rows'] == C.EXPECT['sum_kL'] and st['batches'] == C.EXPECT['A']))
    num_ok = mx['traj_m'] <= R_FAIL_M and st['top1_diff'] == 0
    t1d_stop = t1d_rec['scene_equal_mean_mm'] is not None and t1d_rec['scene_equal_mean_mm'] >= 0.1
    rec = {'gate': 'R', 'seed': seed, 'started': started, 'seconds': round(time.time() - t0, 1), 'batch_size': B,
           'counts': dict(st), 'max_abs_traj_xy30_m': mx['traj_m'], 'argmax_traj': arg['traj_m'],
           'max_abs_probs': mx['probs'], 'argmax_probs': arg['probs'], 'top1_diff': st['top1_diff'],
           'row_diff_hist': dict(hist), 'needs_investigation_gt_1e-4_m': mx['traj_m'] > R_INVESTIGATE_M,
           'investigation': inv, 'T1D': t1d_rec, 't1d_stop_line_mm': 0.1, 't1d_stop': t1d_stop,
           'numeric_ok': num_ok, 'coverage_ok': cover_ok, 'fail_samples': fails, 'adapter_env': env,
           'adapter_calls': ad.calls, 'gpu_mem': gpu_mem(), 'call_chain': r_call_chain(), 'windows_file': a.windows,
           'bindings': {'code_sha256': C.code_digests(), 'runtime': C.runtime_identity()}, 'written_bytes': 0,
           'passed': bool(num_ok and cover_ok and not t1d_stop and
                          (mx['traj_m'] <= R_INVESTIGATE_M or (inv is not None and inv.get('explained'))))}
    wjson('GATE_R_%s.json' % seed if full else 'GATE_R_%s_SUBSET.json' % seed, rec)
    C.log(json.dumps({'R': seed, 'passed': rec['passed'], 'max_m': mx['traj_m'], 'top1_diff': st['top1_diff'],
                      'T1D_mean_mm': t1d_rec['scene_equal_mean_mm']}))
    return 0 if rec['passed'] else 2


def investigate(ro, seed, ad, fidx, wids):
    """Localize R differences by batch shape: (E1) the formal first batch rebuilt from the cache through the formal
    builder; (E2) S0 repeated at the formal first-batch size; (E3) S0 repeated at the R batch size of the worst row."""
    from cl131 import ledger as L, semantics as S
    B = C.EXPECT['batch_size']
    out = []
    for sid in wids:
        formal, _, _ = F.read_shard(os.path.join(C.ledger_dir(seed), fidx[sid]['file']), fidx[sid]['sha256'])
        meta, arrays = ro.load(sid)
        s0 = {f: arrays['s0_' + f] for f in C.AGENT_FIELDS}
        cand = {f: arrays['cand_' + f] for f in C.AGENT_FIELDS}
        acts = L.actions_for(meta)[:B]
        built = S.build_actions(s0, cand, acts)
        mp, mm = F.map_args(arrays, len(acts))
        t1, p1 = ad.forward(built['obj_trajs'], built['obj_trajs_mask'], mp, mm, np.zeros(len(acts), dtype=np.int64))
        e1 = R.same_bits(t1[0, :, :30, :2], formal['traj'][0]) and R.same_bits(p1[0], formal['probs'][0])

        def rep(b):
            rows = {f: np.repeat(s0[f][None], b, axis=0) for f in C.AGENT_FIELDS}
            mp_, mm_ = F.map_args(arrays, b)
            return ad.forward(rows['obj_trajs'], rows['obj_trajs_mask'], mp_, mm_, np.zeros(b, dtype=np.int64))
        t2, p2 = rep(len(acts))
        e2 = R.same_bits(t2[0, :, :30, :2], formal['traj'][0]) and R.same_bits(p2[0], formal['probs'][0])
        n = ro.k[sid] * ro.L[sid]
        sizes = sorted({min(B, n - s) for s in range(0, n, B)})
        e3 = {}
        for b in sizes:
            t3, _ = rep(b)
            e3[b] = float(np.abs(t3[0, :, :30, :2].astype(np.float64) - formal['traj'][0].astype(np.float64)).max())
        t2b, _ = rep(len(acts))
        out.append({'scenario_id': sid, 'formal_first_batch_rows': len(acts), 'r_batch_sizes': sizes,
                    'E1_formal_batch_rebuilt_bitwise_equal': bool(e1), 'E2_s0_repeat_formal_size_bitwise_equal': bool(e2),
                    'E2_repeat_deterministic': R.same_bits(t2, t2b), 'E3_max_abs_m_by_batch_size': e3})
    explained = all(x['E1_formal_batch_rebuilt_bitwise_equal'] and x['E2_repeat_deterministic'] for x in out)
    return {'windows': out, 'explained': explained,
            'reading': 'explained = the formal batch is reproduced bitwise from the cache and repeated forwards are '
                       'deterministic; E2/E3 show whether the remaining difference follows the batch shape'}


# ================================================================================================ gate V
def cmd_v(a):
    seed = a.seed
    if not CTX['stub']:
        require('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')
    t0, started = time.time(), C.now()
    ro = C.Roster()
    ad, env = load_adapter(seed)
    fidx = formal_index(seed)
    B = C.EXPECT['batch_size']
    vdir = os.path.join(CTX['root'], 'vtmp', seed)
    os.makedirs(os.path.join(vdir, 'w'), exist_ok=True)
    if os.listdir(os.path.join(vdir, 'w')):
        raise Stop('V temp directory not empty')
    recp = os.path.join(gates_dir(), 'V_%s.jsonl' % seed)
    if os.path.exists(recp):
        raise Stop('V record exists')
    st = collections.Counter()
    fails = []
    for n, sid in enumerate(window_list(ro, a.windows), 1):
        C.check_yield()
        meta, arrays = ro.load(sid)
        raw = open(os.path.join(C.CACHE, ro.rows[sid]['npz_file']), 'rb').read()
        ref = R.ref_load(raw)
        sl, cl = meta['slot_ids'], meta['cand_ids']
        table = R.id_table(ref, sl, cl)
        ref2 = R.N2Reference(table, sl, cl, None)
        racts = R.ref_actions(sl, cl)
        map_ref, mm_ref = ref['w_map_polylines'], ref['w_map_polylines_mask']
        checked = {'batches': 0, 'rows': 0}

        def observe(info, ref2=ref2, racts=racts, checked=checked, map_ref=map_ref, mm_ref=mm_ref):
            s, chunk, b = info['start'], info['chunk'], len(info['chunk'])
            if [tuple(x) for x in chunk] != racts[s:s + b]:
                raise Stop('V %s: action ids at %d differ' % (info['scenario_id'], s))
            E, _ = ref2.rows(racts[s:s + b])
            for f in R.FIELDS:
                if not R.same_bits(info['built'][f], E[f]):
                    raise Stop('V %s: %s differs before forward at %d' % (info['scenario_id'], f, s))
            args = info['args']
            if not (R.same_bits(args[0], E['obj_trajs']) and R.same_bits(args[1], E['obj_trajs_mask'])):
                raise Stop('V %s: agent arguments differ before forward' % info['scenario_id'])
            if args[2].shape != (b,) + map_ref.shape or args[3].shape != (b,) + mm_ref.shape or \
                    not R.same_bits(args[2][0], map_ref) or not R.same_bits(args[3][0], mm_ref) or \
                    args[2].strides[0] != 0 or args[3].strides[0] != 0:
                raise Stop('V %s: map arguments differ before forward' % info['scenario_id'])
            if args[4].dtype != np.int64 or args[4].shape != (b,) or np.any(args[4] != 0):
                raise Stop('V %s: ego index argument' % info['scenario_id'])
            if any(x[3] is not None for x in info['objects']):
                raise Stop('V %s: a vector was drawn at amplitude 0' % info['scenario_id'])
            checked['batches'] += 1
            checked['rows'] += b

        out, side = F.n2_window(ad, meta, arrays, ro.w[sid], None, 0.0, B, observe=observe)
        data = F.npz_bytes(out, C.NPZ_FIELDS['N2'])
        path = os.path.join(vdir, F.shard_name(ro, sid))
        C.disk_guard(len(data) + (1 << 20))
        mine_sha = C.write_new(path, data)
        mine, back_sha, nbytes = F.read_shard(path, mine_sha)
        formal, formal_sha, _ = F.read_shard(os.path.join(C.ledger_dir(seed), fidx[sid]['file']), fidx[sid]['sha256'])
        fkeys = list(zip(formal['a_type'].tolist(), formal['o_slot'].tolist(), formal['i_index'].tolist()))
        mkeys = list(zip(mine['a_type'].tolist(), mine['o_slot'].tolist(), mine['i_index'].tolist()))
        diff = [x for x in C.NPZ_FIELDS['N2'] if not R.same_bits(mine[x], formal[x])]
        ident_ok = fkeys == mkeys == racts and len(set(mkeys)) == len(mkeys)
        eq = not diff and ident_ok and checked['rows'] == len(racts) and sorted(mine) == sorted(C.NPZ_FIELDS['N2'])
        rec = {'scenario_id': sid, 'shard_sha256': mine_sha, 'formal_shard_sha256': formal_sha, 'bytes': nbytes,
               'actions': len(racts), 'batches': checked['batches'], 'input_checked_rows': checked['rows'],
               'field_diff': diff, 'keys_aligned': ident_ok, 'equal': bool(eq), 'time': C.now()}
        if not eq:
            rec['retained'] = path
            C.append_line(recp, rec)
            raise Stop('V %s: shard differs (%s); diagnostic shard retained' % (sid, diff))
        os.remove(path)
        rec['deleted'] = not os.path.exists(path)
        C.append_line(recp, rec)
        st['shards'] += 1
        st['actions'] += len(racts)
        st['batches'] += checked['batches']
        st['equal'] += 1
        st['bytes_written_then_deleted'] += nbytes
        st['max_shard_bytes'] = max(st['max_shard_bytes'], nbytes)
        if n % 500 == 0:
            C.log('V %s %d shards, %d actions, %.0f s' % (seed, n, st['actions'], time.time() - t0))
    full = not a.windows
    left = os.listdir(os.path.join(vdir, 'w'))
    cover = st['shards'] == C.EXPECT['windows'] and st['actions'] == C.EXPECT['n2_actions'] and st['batches'] == C.EXPECT['C'] if full else None
    rec = {'gate': 'V', 'seed': seed, 'started': started, 'seconds': round(time.time() - t0, 1), 'counts': dict(st),
           'record_file': recp, 'record_sha256': C.sha256_file(recp), 'files_left': len(left), 'adapter_env': env,
           'adapter_calls': ad.calls, 'gpu_mem': gpu_mem(), 'windows_file': a.windows,
           'compared_fields': list(C.NPZ_FIELDS['N2']), 'input_fields_checked_before_each_forward':
           list(R.FIELDS) + ['map_polylines', 'map_polylines_mask', 'ego index'],
           'bindings': {'code_sha256': C.code_digests(), 'runtime': C.runtime_identity()},
           'passed': bool(st['equal'] == st['shards'] and not left and (cover if full else False))}
    wjson('GATE_V_%s.json' % seed if full else 'GATE_V_%s_SUBSET.json' % seed, rec)
    C.log(json.dumps({'V': seed, 'passed': rec['passed'], 'shards': st['shards']}))
    return 0 if rec['passed'] else 2


# ================================================================================================ pin
PRODUCER_FILES = ('cl308_common.py', 'cl308_forward.py', 'cl308_gpu.py', 'cl308_cpu.py', 'cl308_kernel.py',
                  'cl308_consumer.py', 'cl308_config.json', 'sandbox.sh', 'tests/cl308_reference.py')


def cmd_pin(a):
    require('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_20261006', 'R_20261007', 'V_20261006', 'V_20261007')
    import numpy
    digests = C.code_digests()
    rec = {'pin': 'CL308 common producer pin (wave 1; seed 20261008 to reuse unchanged)', 'pinned': C.now(),
           'producer_files': {f: digests[f] for f in PRODUCER_FILES}, 'all_code_sha256': digests,
           'tools_sha256': C.tools_sha256(), 'numpy': numpy.__version__, 'python': sys.version.split()[0],
           'config': json.load(open(os.path.join(C.CODE, 'cl308_config.json'), encoding='utf-8')),
           'stream_map': {'root': C.ROOT_SEED, 'exp': C.EXP, 'amplitudes_m': C.AMPS, 'w': 'lexical UTF-8 ordinal'},
           'schema': {m: list(C.NPZ_FIELDS[m]) for m in C.NPZ_FIELDS}, 'producer_version': F.VERSION,
           'batch_size': C.EXPECT['batch_size'], 'gate_receipts': {
               n: C.sha256_file(os.path.join(C.WORK, 'gates', 'GATE_%s.json' % n)) for n in
               ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_20261006', 'R_20261007', 'V_20261006', 'V_20261007')}}
    try:
        import torch
        rec.update(torch=torch.__version__, cuda=torch.version.cuda)
    except ImportError:
        pass
    p = os.path.join(C.WORK, 'gates', 'CODE_PIN.json')
    C.write_json_new(p, rec)
    C.log('pin written %s' % C.sha256_file(p))
    return 0


def check_pin():
    if CTX['stub']:
        return {'stub': True}
    p = os.path.join(C.WORK, 'gates', 'CODE_PIN.json')
    if not os.path.exists(p):
        raise Stop('no CODE_PIN.json')
    pin = json.load(open(p, encoding='utf-8'))
    now_d = C.code_digests()
    bad = [f for f, d in pin['producer_files'].items() if now_d.get(f) != d]
    if bad or C.tools_sha256() != pin['tools_sha256']:
        raise Stop('deployed bytes differ from the pin: %s' % bad)
    return {'pin_sha256': C.sha256_file(p), 'producer_files': pin['producer_files'], 'tools_sha256': pin['tools_sha256']}


def cmd_pincheck(a):
    rec = check_pin()
    C.log('pin check passed: %s' % rec.get('pin_sha256'))
    return 0


# ================================================================================================ positives
def cmd_pos(a):
    seed, method, ai = a.seed, a.method, int(a.a)
    if not CTX['stub']:
        require('R_%s' % seed, 'V_%s' % seed)
    launch = {'time': C.now(), 'pid': os.getpid(), 'pin': check_pin(), 'code_sha256_at_launch': C.code_digests(),
              'runtime_at_launch': C.runtime_identity(), 'threads': C.thread_state()}
    ro = C.Roster()
    ad, env = load_adapter(seed)
    launch['adapter_env'] = env
    out_dir = C.partition_dir(seed, method, ai, root=data_dir())
    os.makedirs(out_dir, exist_ok=True)
    lp = os.path.join(out_dir, 'LAUNCHES.jsonl')
    C.append_line(lp, launch)
    t0 = time.time()
    producer = {'pin_sha256': launch['pin'].get('pin_sha256'), 'producer_files': launch['pin'].get('producer_files'),
                'tools_sha256': launch['pin'].get('tools_sha256')}
    stats = F.run_partition(ro, seed, method, ai, ad, out_dir, producer,
                            windows=window_list(ro, a.windows) if a.windows else None)
    rec = {'seed': seed, 'method': method, 'a': ai, 'amplitude': C.AMPS[method][ai], 'finished': C.now(),
           'seconds': round(time.time() - t0, 1), 'stats': stats, 'adapter_calls': ad.calls, 'gpu_mem': gpu_mem(),
           'launch_record_sha256': C.sha256_file(lp), 'windows_file': a.windows}
    C.append_line(os.path.join(out_dir, 'RUNS.jsonl'), rec)
    C.log(json.dumps({'pos': [seed, method, ai], 'stats': stats, 'seconds': rec['seconds']}))
    return 0


# ================================================================================================ seal
def verify_partition(ro, seed, method, ai, root, pin):
    d = C.partition_dir(seed, method, ai, root=root)
    fails = []

    def fail(msg):
        if len(fails) < MAX_FAIL:
            fails.append({'partition': [seed, method, ai], 'msg': msg})

    hdr_b = open(os.path.join(d, 'HEADER.json'), 'rb').read()
    hdr = json.loads(hdr_b.decode('utf-8'))
    amp = C.AMPS[method][ai]
    if (hdr['seed'], hdr['method'], hdr['a'], hdr['amplitude'], hdr['exp']) != (seed, method, ai, amp, C.EXP[method]):
        fail('header identity')
    if pin is not None and (hdr['producer'].get('producer_files') != pin.get('producer_files') or
                            hdr['producer'].get('tools_sha256') != pin.get('tools_sha256')):
        fail('header producer differs from the pin')
    idx, torn = C.read_lines(os.path.join(d, 'INDEX.jsonl'))
    if torn:
        fail('torn index tail')
    launches, _ = C.read_lines(os.path.join(d, 'LAUNCHES.jsonl'))
    if not launches:
        fail('no launch receipt')
    for L_ in launches:
        if pin is not None and L_['pin'].get('producer_files') != pin.get('producer_files'):
            fail('launch digests differ from the pin')
    by = {}
    for r in idx:
        if r['scenario_id'] in by:
            fail('window listed twice %s' % r['scenario_id'])
        by[r['scenario_id']] = r
    if [r['scenario_id'] for r in idx] != ro.lexical:
        fail('index order / coverage differs from the lexical roster')
    listed = set(os.path.basename(r['file']) for r in idx if r['file'])
    on_disk = set(os.listdir(os.path.join(d, 'w')))
    if listed != on_disk:
        fail('w/ differs from index: unlisted %d missing %d' % (len(on_disk - listed), len(listed - on_disk)))
    lines = []
    for name in ('HEADER.json', 'INDEX.jsonl', 'LAUNCHES.jsonl', 'RUNS.jsonl'):
        p = os.path.join(d, name)
        b = open(p, 'rb').read()
        lines.append({'path': os.path.relpath(p, root), 'bytes': len(b), 'sha256': C.sha256_bytes(b), 'kind': name})
    st = collections.Counter()
    for sid in ro.lexical:
        r = by.get(sid)
        if r is None:
            continue
        k, L = ro.k[sid], ro.L[sid]
        n = (1 + k + k * L) if method == 'N2' else k * L
        if r['n_rows'] != n or r['w'] != ro.w[sid] or r['cache_npz_sha256'] != ro.rows[sid]['npz_sha256']:
            fail('%s index record' % sid)
        if n == 0:
            if r['file'] is not None:
                fail('%s zero-count window has a file' % sid)
            st['zero_count'] += 1
            continue
        arr, digest, nbytes = F.read_shard(os.path.join(d, r['file']))
        if digest != r['sha256'] or nbytes != r['bytes']:
            fail('%s SHA / bytes differ from the index' % sid)
        ok = sorted(arr) == sorted(C.NPZ_FIELDS[method]) and arr['traj'].shape == (n, 6, 30, 2) and \
            arr['traj'].dtype == np.float32 and arr['probs'].shape == (n, 6) and arr['probs'].dtype == np.float32 and \
            arr['top1'].shape == (n,) and arr['top1'].dtype == np.int16
        ok = ok and bool(np.isfinite(arr['traj']).all() and np.isfinite(arr['probs']).all())
        ok = ok and bool(np.array_equal(arr['top1'], np.argmax(arr['probs'], axis=-1).astype(np.int16)))
        if method == 'N2':
            acts = R.ref_actions(ro.meta[sid]['slot_ids'], ro.meta[sid]['cand_ids'])
            ok = ok and arr['a_type'].dtype == np.int8 and arr['o_slot'].dtype == np.int16 and \
                arr['i_index'].dtype == np.int32 and \
                list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist())) == acts
        if not ok:
            fail('%s content' % sid)
        st['files'] += 1
        st['rows'] += n
        st['bytes'] += nbytes
        lines.append({'path': os.path.relpath(os.path.join(d, r['file']), root), 'bytes': nbytes, 'sha256': digest,
                      'kind': 'shard', 'scenario_id': sid, 'w': r['w'], 'q': [0, n], 'rows': n,
                      'cache_npz_sha256': r['cache_npz_sha256']})
    exp_rows = C.EXPECT['n2_actions'] if method == 'N2' else C.EXPECT['sum_kL']
    if st['rows'] != exp_rows or st['zero_count'] != (0 if method == 'N2' else C.EXPECT['zero_draw_windows']):
        fail('row / zero-count totals %r' % dict(st))
    return {'partition': '%s|%s|%d' % (seed, method, ai), 'counts': dict(st), 'failures': len(fails),
            'fail_samples': fails, 'lines': [dict(x, seed=seed, method=method, a=ai, amplitude_m=amp) for x in lines]}


def cmd_seal(a):
    seed = a.seed
    t0, started = time.time(), C.now()
    pin = None
    if not CTX['stub']:
        require('R_%s' % seed, 'V_%s' % seed)
        pin = json.load(open(os.path.join(C.WORK, 'gates', 'CODE_PIN.json'), encoding='utf-8'))
        check_pin()
    ro = C.Roster()
    res = []
    for m, i in C.PARTITIONS:
        C.check_yield()
        res.append(verify_partition(ro, seed, m, i, data_dir(), pin))
        C.log('seal %s %s %d: %r failures %d' % (seed, m, i, res[-1]['counts'], res[-1]['failures']))
    nfail = sum(r['failures'] for r in res)
    lines = sorted((l for r in res for l in r['lines']), key=lambda l: l['path'].encode('utf-8'))
    man = os.path.join(gates_dir(), 'SEED_MANIFEST_%s.jsonl' % seed)
    man_sha = None
    if nfail == 0:
        man_sha = C.write_new(man, ('\n'.join(C.canonical(l) for l in lines) + '\n').encode('utf-8'))
    receipts = {}
    for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_%s' % seed, 'V_%s' % seed):
        p = os.path.join(C.WORK, 'gates', 'GATE_%s.json' % n)
        receipts[n] = C.sha256_file(p) if os.path.exists(p) else None
    rec = {'seed': seed, 'started': started, 'seconds': round(time.time() - t0, 1), 'partitions':
           {r['partition']: {'counts': r['counts'], 'failures': r['failures']} for r in res},
           'fail_samples': [x for r in res for x in r['fail_samples']][:MAX_FAIL], 'files': len(lines),
           'bytes': sum(l['bytes'] for l in lines), 'manifest': man, 'manifest_sha256': man_sha,
           'code_pin_sha256': C.sha256_file(os.path.join(C.WORK, 'gates', 'CODE_PIN.json')) if pin else None,
           'gate_receipts_sha256': receipts, 'checkpoint': C.CHECKPOINT[seed], 'formal_ledger': C.LEDGER_SHA[seed],
           'cache_windows_sha256': C.WINDOWS_SHA,
           'identity_map_sha256': C.sha256_file(os.path.join(C.WORK, 'gates', 'IDENTITY_MAP.jsonl'))
           if os.path.exists(os.path.join(C.WORK, 'gates', 'IDENTITY_MAP.jsonl')) else None,
           'passed': nfail == 0 and len(res) == 10}
    wjson('SEED_SEAL_%s.json' % seed, rec)
    C.log(json.dumps({'seal': seed, 'passed': rec['passed'], 'files': rec['files'], 'manifest_sha256': man_sha}))
    return 0 if rec['passed'] else 2


def cmd_accept(a):
    import cl308_consumer as CN
    seed = a.seed
    rec = CN.accept(seed, gates_dir(), data_dir())
    rec['stub'] = CTX['stub']
    wjson('ACCEPT_%s.json' % seed, rec)
    C.log(json.dumps({'accept': seed, 'passed': rec['passed']}))
    return 0 if rec['passed'] else 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('r', 'v', 'pin', 'pincheck', 'pos', 'seal', 'accept'))
    ap.add_argument('--seed', choices=C.SEEDS)
    ap.add_argument('--method', choices=('N1', 'N1b', 'N2'))
    ap.add_argument('--a')
    ap.add_argument('--windows')
    ap.add_argument('--stub', action='store_true')
    ap.add_argument('--trace')
    a = ap.parse_args(argv)
    CTX['stub'] = bool(a.stub)
    CTX['root'] = os.path.join(C.WORK, 'rehearsal') if a.stub else C.WORK
    os.makedirs(gates_dir(), exist_ok=True)
    C.log('start %s %s pid %d threads %s stub %s' % (a.cmd, a.seed, os.getpid(), C.thread_state(), a.stub))
    tracer = None
    if a.trace:
        import cl308_trace as TR
        tracer = TR.start()
    try:
        return {'r': cmd_r, 'v': cmd_v, 'pin': cmd_pin, 'pincheck': cmd_pincheck, 'pos': cmd_pos, 'seal': cmd_seal,
                'accept': cmd_accept}[a.cmd](a)
    except Stop as e:
        C.log('STOP: %s' % e)
        traceback.print_exc()
        return 4
    except Exception:
        traceback.print_exc()
        return 3
    finally:
        if tracer is not None:
            tracer.dump(a.trace)


if __name__ == '__main__':
    sys.exit(main())
