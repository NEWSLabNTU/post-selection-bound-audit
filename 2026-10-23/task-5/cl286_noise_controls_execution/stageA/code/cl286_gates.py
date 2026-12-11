"""CL286 label-free gates P, T, U, K and the pseudo-truth gate (spec v0.3 section 4).  No truth, no model.

  python -B cl286_gates.py ptu    --out GATE_DIR [--workers N] [--windows FILE]
  python -B cl286_gates.py k      --out GATE_DIR --kdata DIR [--workers N] [--windows FILE]
  python -B cl286_gates.py pseudo --out GATE_DIR [--workers N] [--windows FILE]

ptu: one traversal per window; for every window the production code (cl286_forward) builds the rows exactly as the
forward stage will (formal batch size, q order, adapter arguments), a probe stands in for the model, and
  P  zero amplitude, N1 and N1b, every draw: four fields byte-equal to the cache S0;
  T  every positive amplitude, every N1/N1b draw and every N2 action: rows and adapter arguments equal the independent
     reference (tests/cl286_reference.py) built from the object-id table with the actual float64 displacement;
     the production-held cache S0 digest equals the formal S0 tensor_sha256 of all three seeds before and after;
  U  the production displacement and object of every key equal the independently re-drawn registered vector.
k: per seed, per share, the production driver (run_noise / run_n2) with an echo stub writes, the production reader
   reads back, markers carried by the input rows are compared with an independent key list; counts vs section 5.
pseudo: per seed, every formal window scored by cl131.scoring.score_window against its own S0 Top-1 trajectory.
"""
import argparse
import collections
import json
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
from cl131.common import AGENT_FIELDS, sha256_file, read_jsonl, load_json  # noqa: E402
import cl286_forward as F                     # noqa: E402
import cl286_analysis as AN                   # noqa: E402
from tests import cl286_reference as R        # noqa: E402

P = '/home/thsxw/cl131'
CACHE = P + '/formal_s20261007/cache_v2'
SEEDS = ('20261006', '20261007', '20261008')
LEDGER = {'20261006': P + '/formal_s20261006/ledger', '20261007': P + '/formal_s20261007/ledger',
          '20261008': P + '/formal_s20261008/ledger'}
LEDGER_HEADER_SHA = {'20261006': '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491',
                     '20261007': '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
                     '20261008': '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42'}
CACHE_HEADER_SHA = 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'
SCORER = P + '/cl151_scoring/cl100_f3_scorer'
MAX_FAIL = 50


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


class Probe:
    """Stands in for the model: never computes anything, optional callback sees the adapter arguments."""
    identity = {'probe': 'cl286 gate stub, no model'}

    def __init__(self, cb=None):
        self.cb, self.calls = cb, 0

    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        if self.cb is not None:
            self.cb(self.calls, (obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index))
        self.calls += 1
        b = obj_trajs.shape[0]
        return np.zeros((b, 6, 60, 5), dtype=np.float32), np.full((b, 6), 1.0 / 6, dtype=np.float32)


def batch_size():
    sizes = {s: int(load_json(os.path.join(LEDGER[s], 'HEADER.json'))['batch_size']) for s in SEEDS}
    for s in SEEDS:
        if sha256_file(os.path.join(LEDGER[s], 'HEADER.json')) != LEDGER_HEADER_SHA[s]:
            raise SystemExit('formal ledger header SHA differs: %s' % s)
    return sizes


def formal_side(seed, lrow):
    """side_json and action keys of one formal shard (members read lazily; the shard SHA is checked by gate K)."""
    with np.load(os.path.join(LEDGER[seed], lrow['file']), allow_pickle=False) as z:
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
        keys = list(zip(z['a_type'].tolist(), z['o_slot'].tolist(), z['i_index'].tolist()))
    return side, keys


_CROWS = {}


def crows():
    if not _CROWS:
        _CROWS.update(CB.cache_index(CACHE)[1])
    return _CROWS


def nbits_diff(a, b):
    """Number of elements whose bytes differ (NaN-safe)."""
    u = {1: np.uint8, 2: np.uint16, 4: np.uint32, 8: np.uint64}[a.dtype.itemsize]
    return int(np.count_nonzero(np.ascontiguousarray(a).view(u) != np.ascontiguousarray(b).view(u)))


def bcast_equal(arg, ref, b):
    """Adapter map / mask argument: a stride-0 broadcast of one array equal to the cache bytes covers all b rows."""
    if arg.shape != (b,) + ref.shape or arg.dtype != ref.dtype:
        return False
    if arg.strides[0] == 0:
        return S.arrays_equal(arg[0], ref)
    return all(S.arrays_equal(arg[j], ref) for j in range(b))


# ================================================================================================ P / T / U
def ptu_window(task):
    wid, w, B, store, lrows = task
    res = collections.Counter()
    fails = []

    def fail(gate, msg):
        res['fail_' + gate] += 1
        if len(fails) < MAX_FAIL:
            fails.append({'gate': gate, 'window_id': wid, 'msg': msg})

    meta, arrays = CB.load_window(CACHE, crows()[wid])               # what production holds
    _, ref_np = CB.load_window(CACHE, crows()[wid])                  # second, independent read for the reference
    slot_ids, cand_ids = meta['slot_ids'], meta['cand_ids']
    table = R.id_table(ref_np, slot_ids, cand_ids)
    k = sum(1 for x in slot_ids if x is not None) - 1
    Lw = len(cand_ids)
    map_ref, mm_ref = ref_np['w_map_polylines'], ref_np['w_map_polylines_mask']
    s0_ref = {f: ref_np['s0_' + f] for f in AGENT_FIELDS}
    formal = {s: formal_side(s, lrows[s]) for s in SEEDS}
    racts = R.ref_actions(slot_ids, cand_ids)
    for s in SEEDS:
        side, keys = formal[s]
        if keys != racts or side['window_id'] != wid:
            fail('T', 'formal %s action keys differ from the reference enumeration' % s)
    s0_formal = {s: formal[s][0]['tensor_sha256'][0] for s in SEEDS}
    if len(set(s0_formal.values())) != 1:
        fail('T', 'formal S0 digests differ between seeds')
    unshifted = R.ref_row(table, slot_ids, {})
    if S.tensor_digest(unshifted) != s0_formal[SEEDS[0]]:
        fail('T', 'reference S0 rebuilt from the id table differs from the formal S0 digest')

    def held_digest_ok(tag):
        dg = S.tensor_digest({f: arrays['s0_' + f] for f in AGENT_FIELDS})
        res['T_s0_digest_checks'] += 1
        if any(dg != s0_formal[s] for s in SEEDS):
            fail('T', 'production-held cache S0 digest differs from formal S0 at %s' % tag)

    # ---------------------------------------------------------------- N1 / N1b
    for method in ('N1', 'N1b'):
        if k * Lw == 0:
            continue
        # P: zero amplitude, every draw
        def obs_p(info):
            b = len(info['plan'])
            for j in range(b):
                res['P_rows_' + method] += 1
                for f in AGENT_FIELDS:
                    if not S.arrays_equal(info['rows'][f][j], s0_ref[f]):
                        fail('P', '%s q=%d %s differs from cache S0' % (method, info['plan'][j][0], f))
        held_digest_ok('P %s start' % method)
        F.forward_noise_window(Probe(), meta, arrays, w, method, None, 0.0, B, observe=obs_p)
        held_digest_ok('P %s end' % method)
        for a in range(len(R.REG_AMPS[method])):
            rk = R.ref_keys(method, a, w, slot_ids, cand_ids)
            per_q = k if method == 'N1b' else 1
            seen_q = []

            def obs_tu(info, rk=rk, per_q=per_q, seen_q=seen_q, method=method, a=a):
                b = len(info['plan'])
                if info['args'][4].dtype != np.int64 or info['args'][4].shape != (b,) or np.any(info['args'][4] != 0):
                    fail('T', '%s a=%d track index argument' % (method, a))
                if not bcast_equal(info['args'][2], map_ref, b) or not bcast_equal(info['args'][3], mm_ref, b):
                    fail('T', '%s a=%d map arguments differ from the cache' % (method, a))
                res['T_map_batches'] += 1
                for j, (q, moves) in enumerate(info['plan']):
                    seen_q.append(q)
                    if q != info['start'] + j:
                        fail('T', '%s a=%d row %d of batch %d carries q=%d' % (method, a, j, info['start'], q))
                    ref = rk[q * per_q:(q + 1) * per_q]
                    # U: object and float64 vector of every key
                    if len(moves) != per_q:
                        fail('U', '%s a=%d q=%d: %d moves' % (method, a, q, len(moves)))
                        continue
                    for (slot, d), (key, oid, rd) in zip(moves, ref):
                        res['U_vectors_%s_%d' % (method, a)] += 1
                        if key[0] != q or slot != key[1] or slot_ids[slot] != oid:
                            fail('U', '%s a=%d q=%d: object slot %d / key %r' % (method, a, q, slot, key))
                        if d is None or np.asarray(d, dtype=np.float64).tobytes() != rd.tobytes():
                            fail('U', '%s a=%d q=%d slot %d: vector bits differ' % (method, a, q, slot))
                    # T: rows against the reference (reference objects, actual production vectors)
                    shifts = {oid: d for (slot, d), (_, oid, _) in zip(moves, ref)}
                    exp = R.ref_row(table, slot_ids, shifts)
                    nchg = sum(nbits_diff(exp[f], unshifted[f]) for f in AGENT_FIELDS)
                    if nchg > R.designated_count(table, slot_ids, shifts):
                        fail('T', 'reference changed more positions than designated')
                    res['T_rows_%s_%d' % (method, a)] += 1
                    for f in AGENT_FIELDS:
                        if not S.arrays_equal(info['rows'][f][j], exp[f]):
                            fail('T', '%s a=%d q=%d %s differs from the reference' % (method, a, q, f))
                    if not S.arrays_equal(info['args'][0][j], exp['obj_trajs']) or \
                            not S.arrays_equal(info['args'][1][j], exp['obj_trajs_mask']):
                        fail('T', '%s a=%d q=%d adapter agent arguments differ' % (method, a, q))

            held_digest_ok('%s a=%d start' % (method, a))
            out, side = F.forward_noise_window(Probe(), meta, arrays, w, method, a, R.REG_AMPS[method][a], B, observe=obs_tu)
            held_digest_ok('%s a=%d end' % (method, a))
            if seen_q != list(range(k * Lw)) or side['n_rows'] != k * Lw or side['n_angles'] != k * Lw * per_q:
                fail('U', '%s a=%d: key sequence / counts differ (%d rows)' % (method, a, len(seen_q)))
            res['U_keys_%s_%d' % (method, a)] += len(rk)
    # ---------------------------------------------------------------- N2
    for a in range(len(R.REG_AMPS['N2'])):
        rk = R.ref_keys('N2', a, w, slot_ids, cand_ids)
        got = {}

        def obs_n2(info, got=got):
            got['objects'] = info['objects']

        shtab = {}
        digests = []

        def cb(call, args, a=a, shtab=shtab, digests=digests):
            if not shtab:                       # every object shifted once per window (reference code), actual vectors
                vec = {oid: d for oid, _, _, d in got['objects']}
                for x in table:
                    shtab[x] = R.shifted(table[x], vec[x]) if vec.get(x) is not None else table[x]
            b = args[0].shape[0]
            if args[4].dtype != np.int64 or args[4].shape != (b,) or np.any(args[4] != 0):
                fail('T', 'N2 a=%d track index argument' % a)
            if not bcast_equal(args[2], map_ref, b) or not bcast_equal(args[3], mm_ref, b):
                fail('T', 'N2 a=%d map arguments differ from the cache' % a)
            res['T_map_batches'] += 1
            for j in range(b):
                kind, o, i = racts[call * B + j]
                ids = R.ref_post_ids(slot_ids, cand_ids, kind, o, i)
                exp = R.ref_row(shtab, ids, {})
                digests.append(S.tensor_digest(exp))
                res['T_rows_N2_%d' % a] += 1
                if not S.arrays_equal(args[0][j], exp['obj_trajs']) or not S.arrays_equal(args[1][j], exp['obj_trajs_mask']):
                    fail('T', 'N2 a=%d action %r adapter agent arguments differ' % (a, (kind, o, i)))
                if a == 0:
                    plain = S.tensor_digest(R.ref_row(table, ids, {}))
                    res['T_formal_action_digests'] += 1
                    if any(plain != formal[s][0]['tensor_sha256'][call * B + j] for s in SEEDS):
                        fail('T', 'reference unperturbed action %r differs from the formal digest' % ((kind, o, i),))

        held_digest_ok('N2 a=%d start' % a)
        out, side = F.n2_window(Probe(cb), meta, arrays, w, a, R.REG_AMPS['N2'][a], B, store, observe=obs_n2)
        held_digest_ok('N2 a=%d end' % a)
        keys = list(zip(out['a_type'].tolist(), out['o_slot'].tolist(), out['i_index'].tolist()))
        if keys != racts:
            fail('T', 'N2 a=%d stored action keys differ from the reference enumeration' % a)
        if digests != side['tensor_sha256']:
            nd = sum(1 for x, y in zip(digests, side['tensor_sha256']) if x != y) + abs(len(digests) - len(side['tensor_sha256']))
            fail('T', 'N2 a=%d: %d built action tensors (four fields) differ from the reference' % (a, nd))
        objs = got.get('objects', [])
        ids = [x[0] for x in objs]
        if len(set(ids)) != len(ids) or len(objs) != len(rk) or side['cl286']['n_angles'] != k + Lw:
            fail('U', 'N2 a=%d: %d objects, %d reference keys' % (a, len(objs), len(rk)))
        for (oid, _, _, d), (key, roid, rd) in zip(objs, rk):
            res['U_vectors_N2_%d' % a] += 1
            if oid != roid or d is None or np.asarray(d, dtype=np.float64).tobytes() != rd.tobytes():
                fail('U', 'N2 a=%d object %r / %r vector differs' % (a, oid, roid))
        res['U_keys_N2_%d' % a] += len(rk)
    res['windows'] += 1
    res['windows_L_ge_1'] += int(Lw >= 1)
    return dict(res), fails


def run_pool(fn, tasks, workers, log):
    out, fails, t0 = collections.Counter(), [], time.time()
    with mp.get_context('fork').Pool(workers, maxtasksperchild=50) as pool:
        for n, (r, f) in enumerate(pool.imap_unordered(fn, tasks, chunksize=1), 1):
            out.update(r)
            fails.extend(f[:max(0, MAX_FAIL - len(fails))])
            if n % 200 == 0:
                log('%d/%d windows, %.0f s' % (n, len(tasks), time.time() - t0))
    return out, fails, time.time() - t0


def wanted_windows(path):
    _, _, widx = F.window_order(CACHE)
    wids = sorted(widx, key=lambda s: s.encode('utf-8'))
    if path:
        keep = set(l.strip() for l in open(path, encoding='utf-8') if l.strip())
        wids = [x for x in wids if x in keep]
    return wids, widx


def bindings():
    return {'cache_header_sha256': sha256_file(os.path.join(CACHE, 'HEADER.json')),
            'formal_ledger_header_sha256': {s: sha256_file(os.path.join(LEDGER[s], 'HEADER.json')) for s in SEEDS},
            'code_sha256': {n: sha256_file(os.path.join(HERE, n)) for n in
                            ('cl286_forward.py', 'cl286_gates.py', 'cl286_analysis.py', 'cl286_constructed.py',
                             'tests/cl286_reference.py') if os.path.exists(os.path.join(HERE, n))},
            'tools_sha256': F.tools_sha256()}


def cmd_ptu(a, log):
    if sha256_file(os.path.join(CACHE, 'HEADER.json')) != CACHE_HEADER_SHA:
        raise SystemExit('cache header SHA differs')
    Bs = batch_size()
    if len(set(Bs.values())) != 1:
        raise SystemExit('the three formal batch sizes differ; per-seed T would be needed: %r' % Bs)
    B = Bs[SEEDS[0]]
    stores = {load_json(os.path.join(LEDGER[s], 'HEADER.json'))['store'] for s in SEEDS}
    if len(stores) != 1:
        raise SystemExit('formal stores differ: %r' % stores)
    store = stores.pop()
    wids, widx = wanted_windows(a.windows)
    lrows = {s: L._ledger_rows(LEDGER[s]) for s in SEEDS}
    tasks = [(wid, widx[wid], B, store, {s: lrows[s][wid] for s in SEEDS}) for wid in wids]
    t_start = now()
    res, fails, secs = run_pool(ptu_window, tasks, a.workers, log)
    common = {'started': t_start, 'finished': now(), 'seconds': round(secs, 1), 'batch_size': B, 'windows': len(wids),
              'workers': a.workers, 'bindings': bindings(), 'truth_read': False, 'model_called': False}
    exp_rows = {'N1': 1647996, 'N1b': 1647996}
    full = a.windows is None
    out = {}
    pr = {m: res.get('P_rows_' + m, 0) for m in ('N1', 'N1b')}
    out['P'] = dict(common, gate='P', rows=pr, failures=res.get('fail_P', 0), fail_samples=[f for f in fails if f['gate'] == 'P'],
                    expected_rows=exp_rows if full else 'subset run',
                    passed=res.get('fail_P', 0) == 0 and (not full or pr == exp_rows))
    tr = {k: v for k, v in res.items() if k.startswith('T_')}
    exp_t = dict({'T_rows_%s_%d' % (m, i): 1647996 for m in ('N1', 'N1b') for i in range(4)},
                 **{'T_rows_N2_%d' % i: 1688922 for i in range(2)}, T_formal_action_digests=1688922)
    out['T'] = dict(common, gate='T', counts=tr, failures=res.get('fail_T', 0), fail_samples=[f for f in fails if f['gate'] == 'T'],
                    expected=exp_t if full else 'subset run',
                    passed=res.get('fail_T', 0) == 0 and (not full or all(tr.get(k) == v for k, v in exp_t.items())))
    ur = {k: v for k, v in res.items() if k.startswith('U_')}
    exp_u = dict({'U_vectors_N1_%d' % i: 1647996 for i in range(4)}, **{'U_vectors_N1b_%d' % i: 1647996 * 14 for i in range(4)},
                 **{'U_vectors_N2_%d' % i: 38011 + 117714 for i in range(2)})
    out['U'] = dict(common, gate='U', counts=ur, failures=res.get('fail_U', 0), fail_samples=[f for f in fails if f['gate'] == 'U'],
                    expected=exp_u if full else 'subset run',
                    passed=res.get('fail_U', 0) == 0 and (not full or all(ur.get(k) == v for k, v in exp_u.items())))
    for g in ('P', 'T', 'U'):
        with open(os.path.join(a.out, 'GATE_%s.json' % g), 'w', encoding='utf-8') as f:
            json.dump(out[g], f, indent=1, sort_keys=True)
    log(json.dumps({g: out[g]['passed'] for g in out}))
    return 0 if all(out[g]['passed'] for g in out) else 2


# ================================================================================================ K
def marker_code(seed, method, a):
    return float(SEEDS.index(seed) * 100 + F.EXP[method] * 10 + a)


class Echo:
    """Returns the markers it reads from its own input rows; nothing derived from batch positions or keys."""
    identity = {'probe': 'cl286 gate K echo stub, no model'}

    def __init__(self, n2):
        self.n2 = n2

    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        b = obj_trajs.shape[0]
        t = np.zeros((b, 6, 60, 5), dtype=np.float32)
        p = np.zeros((b, 6), dtype=np.float32)
        if self.n2:
            t[:, 0, 0:15, 0] = obj_trajs[:, :, 0, 0]           # slot markers (ego slot: the share code)
            t[:, 0, 0, 1] = obj_trajs[:, 0, 0, 1]              # window index
            mode = np.sum(obj_trajs[:, :, 0, 0].astype(np.float64), axis=1).astype(np.int64) % 6
        else:
            t[:, 0, 0, 0:2] = obj_trajs[:, 0, 0, 0:2]
            t[:, 0, 1, 0:2] = obj_trajs[:, 0, 0, 2:4]
            mode = (obj_trajs[:, 0, 0, 1].astype(np.int64) + obj_trajs[:, 0, 0, 3].astype(np.int64)) % 6
        p[np.arange(b), mode] = 1.0
        return t, p


def k_share(task):
    seed, method, a, kdir, wids, B = task
    res, fails = collections.Counter(), []

    def fail(msg, wid=None):
        res['fail_K'] += 1
        if len(fails) < MAX_FAIL:
            fails.append({'gate': 'K', 'seed': seed, 'method': method, 'a': a, 'window_id': wid, 'msg': msg})

    _, crows, widx = F.window_order(CACHE)
    code = marker_code(seed, method, a)
    out_dir = os.path.join(kdir, seed, method, str(a))
    metas = {}
    for wid in wids:
        metas[wid], _ = CB.load_window(CACHE, dict(crows[wid], npz_file=None))
    seen = collections.Counter()
    if method in ('N1', 'N1b'):
        def mutate(info):
            rows = {f: np.array(info['rows'][f], copy=True) for f in AGENT_FIELDS}
            for j, (q, _) in enumerate(info['plan']):
                rows['obj_trajs'][j, 0, 0, 0:4] = (code, info['w'], q // 4096, q % 4096)
            return rows

        def after(row, side):
            wid = row['window_id']
            arr, sd = F.read_noise_shard(out_dir, row)
            meta = metas[wid]
            k = sum(1 for x in meta['slot_ids'] if x is not None) - 1
            Lw = len(meta['cand_ids'])
            n = k * Lw
            seen[wid] += 1
            res['K_windows'] += 1
            if arr['traj'].shape != (n, 6, 30, 2) or arr['probs'].shape != (n, 6) or arr['top1'].dtype != np.int16:
                fail('stored shapes %r' % (arr['traj'].shape,), wid)
                return
            if sd['n_rows'] != n or sd['n_angles'] != (n * k if method == 'N1b' else n) or row['n_rows'] != n:
                fail('stored counts differ', wid)
            exp = np.zeros((n, 4), dtype=np.float32)          # independent list: (code, w, q // 4096, q % 4096)
            exp[:, 0], exp[:, 1] = code, widx[wid]
            q = np.arange(n)
            exp[:, 2], exp[:, 3] = q // 4096, q % 4096
            got = np.concatenate([arr['traj'][:, 0, 0, 0:2], arr['traj'][:, 0, 1, 0:2]], axis=1)
            bad = int(np.sum(np.any(got != exp, axis=1)))
            mode = (exp[:, 1].astype(np.int64) + exp[:, 3].astype(np.int64)) % 6
            bad_top = int(np.sum(arr['top1'].astype(np.int64) != mode))
            res['K_rows'] += n
            if bad or bad_top:
                fail('%d rows with a wrong marker, %d wrong top1' % (bad, bad_top), wid)
            m = AN.aligned_mask(method, k, Lw)            # the frozen analysis mask, checked against its definition
            if (m is None) != (Lw < 32):
                fail('aligned mask defined on the wrong windows', wid)
            elif m is not None:
                q = np.arange(n)
                ind = (q % Lw < 32) if method == 'N1' else (q < k * 32)
                if not np.array_equal(m, ind) or int(m.sum()) != k * 32:
                    fail('aligned mask differs from its definition', wid)
                res['K_aligned_rows'] += int(m.sum())
                res['K_aligned_windows'] += 1
            if method == 'N1':
                per_o = collections.Counter(int(x) // Lw + 1 for x in range(n))
                if sorted(per_o) != list(range(1, k + 1)) or set(per_o.values()) != {Lw}:
                    fail('N1 draws per slot differ from L', wid)
            os.remove(os.path.join(out_dir, row['file']))     # own test shard; never mixed with real outputs

        t0 = time.time()
        st = F.run_noise(CACHE, LEDGER[seed], out_dir, Echo(False), seed, method, a, B, windows=wids, mutate=mutate,
                         after_commit=after, header_extra={'cl286_gate': 'K test shards'})
        res['K_seconds_x10'] += int(10 * (time.time() - t0))
        planned = [wid for wid in wids if (sum(1 for x in metas[wid]['slot_ids'] if x is not None) - 1) * len(metas[wid]['cand_ids'])]
        idx = read_jsonl(os.path.join(out_dir, 'INDEX.jsonl'))
    else:
        def mutate_src(meta, s0p, candp):
            s0m = {f: np.array(s0p[f], copy=True) for f in AGENT_FIELDS}
            cm = {f: np.array(candp[f], copy=True) for f in AGENT_FIELDS}
            nv = sum(1 for x in meta['slot_ids'] if x is not None)
            s0m['obj_trajs'][0, 0, 0:2] = (code, widx[meta['window_id']])     # (slot, frame, feature)
            for p_ in range(1, nv):
                s0m['obj_trajs'][p_, 0, 0] = p_
            for i in range(len(meta['cand_ids'])):
                cm['obj_trajs'][i, 0, 0] = 1000 + i
            return s0m, cm

        def after(row, side):
            wid = row['window_id']
            arr, sd = L.load_shard(out_dir, row)
            meta = metas[wid]
            slot_ids, cand_ids = meta['slot_ids'], meta['cand_ids']
            acts = R.ref_actions(slot_ids, cand_ids)
            seen[wid] += 1
            res['K_windows'] += 1
            keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
            k = sum(1 for x in slot_ids if x is not None) - 1
            Lw = len(cand_ids)
            if keys != acts or len(acts) != 1 + k + k * Lw or row['n_actions'] != len(acts) or sd['n_actions'] != len(acts):
                fail('stored action keys / counts differ', wid)
            if sd['cl286']['n_angles'] != k + Lw:
                fail('stored angle count differs', wid)
            pos = {x: p_ for p_, x in enumerate(slot_ids) if x is not None}
            exp = np.zeros((len(acts), 15), dtype=np.float32)
            for j, (kind, o, i) in enumerate(acts):
                ids = R.ref_post_ids(slot_ids, cand_ids, kind, o, i)
                for p_, x in enumerate(ids):
                    exp[j, p_] = 0.0 if x is None else (code if p_ == 0 and x == slot_ids[0] else
                                                       (pos[x] if x in pos else 1000 + cand_ids.index(x)))
            got = arr['traj'][:, 0, 0:15, 0]
            bad = int(np.sum(np.any(got != exp, axis=1)))
            bad_w = int(np.sum(arr['traj'][:, 0, 0, 1] != widx[wid]))
            mode = np.sum(exp.astype(np.float64), axis=1).astype(np.int64) % 6
            bad_top = int(np.sum(arr['top1'].astype(np.int64) != mode))
            res['K_rows'] += len(acts)
            if bad or bad_w or bad_top:
                fail('%d rows with a wrong marker, %d wrong window, %d wrong top1' % (bad, bad_w, bad_top), wid)
            os.remove(os.path.join(out_dir, row['file']))

        t0 = time.time()
        st = F.run_n2(CACHE, LEDGER[seed], out_dir, Echo(True), seed, a, windows=wids, mutate_src=mutate_src,
                      after_commit=after, header_extra={'cl286_gate': 'K test shards'})
        res['K_seconds_x10'] += int(10 * (time.time() - t0))
        planned = list(wids)
        idx = read_jsonl(os.path.join(out_dir, 'LEDGER.jsonl'))
    if [r['window_id'] for r in idx] != planned or any(seen[w_] != 1 for w_ in planned) or set(seen) != set(planned):
        fail('index window list differs from the plan (missing / extra / repeated / order)')
    res['K_written'] += st['written']
    return {'%s|%s|%d' % (seed, method, a): dict(res)}, fails


def k_counts(task):
    """Per seed and window: formal shard keys (SHA-verified) vs enumerate_actions, the reference enumeration and the
    formal index n_actions; returns per-window identities for the cross-seed comparison."""
    seed, wids = task
    lrows = L._ledger_rows(LEDGER[seed])
    _, crows = CB.cache_index(CACHE)
    res, fails, ident = collections.Counter(), [], {}
    for wid in wids:
        meta, _ = CB.load_window(CACHE, dict(crows[wid], npz_file=None))
        arr, side = L.load_shard(LEDGER[seed], lrows[wid])
        keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
        acts = S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        racts = R.ref_actions(meta['slot_ids'], meta['cand_ids'])
        k = sum(1 for x in meta['slot_ids'] if x is not None) - 1
        Lw = len(meta['cand_ids'])
        n = 1 + k + k * Lw
        if not (keys == [tuple(x) for x in acts] == racts and len(keys) == n == lrows[wid]['n_actions'] == side['n_actions']):
            res['fail_K'] += 1
            if len(fails) < MAX_FAIL:
                fails.append({'gate': 'K', 'seed': seed, 'window_id': wid, 'msg': 'formal counts / keys differ'})
        res['windows'] += 1
        res['actions'] += n
        res['sum_k'] += k
        res['sum_kL'] += k * Lw
        res['sum_L'] += Lw
        res['replaceable'] += int(Lw >= 1)
        res['L_ge_32'] += int(Lw >= 32)
        res['aligned_rows_per_method'] += k * 32 if Lw >= 32 else 0
        ident[wid] = (tuple(side['slot_ids']), tuple(side['cand_ids']), len(keys))
    return {seed: dict(res)}, fails, ident


def cmd_k(a, log):
    Bs = batch_size()
    wids, widx = wanted_windows(a.windows)
    if os.path.exists(a.kdata) and os.listdir(a.kdata):
        raise SystemExit('K test directory is not empty: %s' % a.kdata)
    os.makedirs(a.kdata, exist_ok=True)
    t_start = now()
    tasks = [(s, m, i, a.kdata, wids, Bs[s]) for s in SEEDS for m in ('N1', 'N1b', 'N2')
             for i in range(len(F.AMPS[m]))]
    shares, fails, t0 = {}, [], time.time()
    with mp.get_context('fork').Pool(a.workers) as pool:
        for r, f in pool.imap_unordered(k_share, tasks, chunksize=1):
            shares.update(r)
            fails.extend(f)
            log('K share done: %s' % list(r))
        chunks = [wids[i::a.workers] for i in range(a.workers)]
        counts, idents = collections.defaultdict(collections.Counter), collections.defaultdict(dict)
        for s in SEEDS:
            for r, f, ident in pool.imap_unordered(k_counts, [(s, c) for c in chunks]):
                for kk, v in r.items():
                    counts[kk].update(v)
                idents[s].update(ident)
                fails.extend(f)
    cross_ok = all(idents[s] == idents[SEEDS[0]] for s in SEEDS)
    full = a.windows is None
    expect = {'windows': 2915, 'actions': 1688922, 'sum_k': 38011, 'sum_kL': 1647996, 'sum_L': 117714,
              'replaceable': 2455, 'L_ge_32': 1445, 'aligned_rows_per_method': 647360}
    count_ok = all(dict(counts[s]).get(kk) == v for s in SEEDS for kk, v in expect.items()) if full else None
    nfail = sum(v.get('fail_K', 0) for v in shares.values()) + sum(v.get('fail_K', 0) for v in counts.values())
    rows_ok = None
    if full:
        rows_ok = all(shares['%s|%s|%d' % (s, m, i)].get('K_rows') == (1647996 if m != 'N2' else 1688922)
                      for s in SEEDS for m in ('N1', 'N1b', 'N2') for i in range(len(F.AMPS[m])))
        rows_ok = rows_ok and all(shares['%s|%s|%d' % (s, m, i)].get('K_aligned_rows') == 647360
                                  for s in SEEDS for m in ('N1', 'N1b') for i in range(4))
    out = {'gate': 'K', 'started': t_start, 'finished': now(), 'seconds': round(time.time() - t0, 1), 'windows': len(wids),
           'batch_size': Bs, 'shares': shares, 'formal_counts': {s: dict(counts[s]) for s in SEEDS},
           'expected_formal_counts': expect, 'cross_seed_identities_equal': cross_ok, 'failures': nfail,
           'fail_samples': fails[:MAX_FAIL], 'kdata': a.kdata, 'bindings': bindings(), 'truth_read': False,
           'model_called': False,
           'passed': nfail == 0 and cross_ok and (not full or (count_ok and rows_ok))}
    with open(os.path.join(a.out, 'GATE_K.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    log(json.dumps({'K': out['passed']}))
    return 0 if out['passed'] else 2


# ================================================================================================ pseudo-truth
def pseudo_window(task):
    seed, wids = task
    from cl131 import scoring as SC
    ES = SC.load_ego_scorer(SCORER)
    lrows = L._ledger_rows(LEDGER[seed])
    res, fails = collections.Counter(), []
    for wid in wids:
        arr, side = L.load_shard(LEDGER[seed], lrows[wid])
        k = arr['a_type']
        s0 = np.flatnonzero(k == 0)
        if len(s0) != 1:
            res['fail_pseudo'] += 1
            fails.append({'seed': seed, 'window_id': wid, 'msg': 'S0 rows %d' % len(s0)})
            continue
        s0 = int(s0[0])
        m0 = int(arr['top1'][s0])
        gt = np.array(arr['traj'][s0, m0, :30, :2], copy=True)          # pseudo truth: S0's own Top-1, scoring frames
        mask = np.ones(30, dtype=bool)
        truth = SC.DictTruth('synthetic', {wid: (gt, mask)})
        rows, wrow = SC.score_window(ES, arr, side, *truth.get(wid))
        res['windows'] += 1
        res['actions'] += len(arr['probs'])
        ok = bool(wrow.get('scorable')) and rows is not None and wrow['J_S0_mm'] == 0.0
        nonpos = rows is not None and all(r['D_mm'] <= 0 for r in rows)
        if not ok or not nonpos or wrow.get('H_w_mm') != 0.0:
            res['fail_pseudo'] += 1
            if len(fails) < MAX_FAIL:
                fails.append({'seed': seed, 'window_id': wid, 'msg': 'scorable %s J0 %r all D <= 0 %s H %r'
                              % (wrow.get('scorable'), wrow.get('J_S0_mm'), nonpos, wrow.get('H_w_mm'))})
        res['max_D_mm_x1e9'] = max(res['max_D_mm_x1e9'], int(round(1e9 * max(r['D_mm'] for r in rows))) if rows else 0)
    return {seed: dict(res)}, fails


def cmd_pseudo(a, log):
    batch_size()
    wids, _ = wanted_windows(a.windows)
    t_start, t0 = now(), time.time()
    chunks = [wids[i::a.workers] for i in range(a.workers)]
    per_seed, fails = collections.defaultdict(collections.Counter), []
    with mp.get_context('fork').Pool(a.workers) as pool:
        for r, f in pool.imap_unordered(pseudo_window, [(s, c) for s in SEEDS for c in chunks]):
            for s, v in r.items():
                per_seed[s].update(v)
            fails.extend(f)
    real_ok = all(per_seed[s].get('fail_pseudo', 0) == 0 for s in SEEDS)
    if a.windows is None:
        real_ok = real_ok and all(per_seed[s].get('windows') == 2915 and per_seed[s].get('actions') == 1688922 for s in SEEDS)
    import cl286_constructed as CC
    con = CC.run_all(SCORER, a.cl152, a.stat_inference, a.city_csv, a.cl168)
    out = {'gate': 'PSEUDOTRUTH', 'started': t_start, 'finished': now(), 'seconds': round(time.time() - t0, 1),
           'real_pseudo_truth': {s: dict(per_seed[s]) for s in SEEDS}, 'real_failures': fails[:MAX_FAIL],
           'real_passed': real_ok, 'constructed': con, 'constructed_passed': con['passed'], 'bindings': bindings(),
           'truth_read': False, 'h5_opened': False, 'passed': real_ok and con['passed']}
    with open(os.path.join(a.out, 'GATE_PSEUDOTRUTH.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    log(json.dumps({'PSEUDOTRUTH': out['passed'], 'real': real_ok, 'constructed': con['passed']}))
    return 0 if out['passed'] else 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('ptu', 'k', 'pseudo'))
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=8)
    ap.add_argument('--windows')
    ap.add_argument('--kdata')
    ap.add_argument('--cl152')
    ap.add_argument('--stat-inference')
    ap.add_argument('--city-csv')
    ap.add_argument('--cl168')
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    log = lambda s: print('[%s] %s' % (now(), s), flush=True)
    try:
        return {'ptu': cmd_ptu, 'k': cmd_k, 'pseudo': cmd_pseudo}[a.cmd](a, log)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
