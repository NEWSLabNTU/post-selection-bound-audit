"""CL308 label-free CPU stages (spec v0.2 sections 2 and 4).  No model, no truth.  Single worker, one thread.

  python -I -B cl308_cpu.py roster          authenticate cache + both formal ledgers, write the identity map
  python -I -B cl308_cpu.py ptu             gates P, T, U in one traversal (seed-independent inputs)
  python -I -B cl308_cpu.py k               gate K: echo stub through the production writer / reader, restarts
  python -I -B cl308_cpu.py pseudo          pseudo-truth array kernel on both seeds + hand fixtures
Each stage writes work/gates/GATE_<name>.json and requires the earlier PASS receipts.
"""
import argparse
import collections
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl308_common as C                                # noqa: E402  (guards run first)
from cl308_common import np, Stop                         # noqa: E402
import cl308_forward as F                                 # noqa: E402
from tests import cl308_reference as R                    # noqa: E402

GATES = os.path.join(C.WORK, 'gates')
MAX_FAIL = 50


def gate_path(name):
    return os.path.join(GATES, 'GATE_%s.json' % name)


def require(*names):
    if os.environ.get('CL308_LOCAL_TEST') == '1':          # local synthetic harness only
        return
    for n in names:
        p = gate_path(n)
        if not os.path.exists(p):
            raise Stop('missing PASS receipt %s' % n)
        if not json.load(open(p, encoding='utf-8')).get('passed'):
            raise Stop('receipt %s is not a PASS' % n)
    st = os.path.join(C.WORK, 'status')
    stops = [x for x in os.listdir(st) if x.startswith('STOP')] if os.path.isdir(st) else []
    if stops:
        raise Stop('existing STOP record(s): %s' % stops)


def bindings():
    return {'code_sha256': C.code_digests(), 'tools_sha256': C.tools_sha256(), 'cache_windows_sha256': C.WINDOWS_SHA,
            'formal_ledger_sha256': C.LEDGER_SHA, 'runtime': C.runtime_identity()}


def bits_equal(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.dtype != b.dtype or a.shape != b.shape:
        return False
    u = {1: np.uint8, 2: np.uint16, 4: np.uint32, 8: np.uint64}[a.dtype.itemsize]
    return bool(np.array_equal(np.ascontiguousarray(a).view(u), np.ascontiguousarray(b).view(u)))


def bcast_equal(arg, ref, b):
    if arg.shape != (b,) + ref.shape or arg.dtype != ref.dtype:
        return False
    if arg.strides[0] == 0:
        return bits_equal(arg[0], ref)
    return all(bits_equal(arg[j], ref) for j in range(b))


class Fails:
    def __init__(self):
        self.n, self.samples = collections.Counter(), []

    def __call__(self, gate, msg, **kw):
        self.n[gate] += 1
        if len(self.samples) < MAX_FAIL:
            self.samples.append(dict(kw, gate=gate, msg=msg))


class Probe:
    """Stands in for the model in P/T/U: computes nothing; the observe hooks see the adapter arguments."""
    identity = {'probe': 'cl308 gate stub, no model'}

    def __init__(self):
        self.calls = 0

    def forward(self, obj_trajs, obj_trajs_mask, mp, mm, ti):
        self.calls += 1
        b = obj_trajs.shape[0]
        return np.zeros((b, 6, 60, 5), dtype=np.float32), np.full((b, 6), 1.0 / 6, dtype=np.float32)


def write_gate(name, rec):
    rec = dict(rec, gate=name, written=C.now(), truth_read=False, model_called=False)
    p = gate_path(name)
    C.write_json_new(p, rec)
    C.log('%s passed=%s' % (name, rec.get('passed')))
    return 0 if rec.get('passed') else 2


# ================================================================================================ roster
def cmd_roster(a):
    t0, started = time.time(), C.now()
    fails = Fails()
    ro = C.Roster(verify_files=True)
    raw = open(os.path.join(C.CACHE, 'WINDOWS.jsonl'), 'rb').read()
    ref_w = R.ref_lexical(raw)
    lex_ok = ref_w == ro.w
    if not lex_ok:
        fails('ROSTER', 'independent lexical ordinals differ')
    order_cmp = ro.lexical_vs_stored()
    totals = ro.totals()
    exp_tot = {x: C.EXPECT[x] for x in ('windows', 'sum_kL', 'n2_actions', 'sum_k', 'sum_L', 'replaceable', 'L_ge_32', 'A', 'C')}
    for k_, v in exp_tot.items():
        if totals[k_] != v:
            fails('ROSTER', 'total %s = %d, expected %d' % (k_, totals[k_], v))
    per_seed = {}
    shards = {}
    for seed in C.SEEDS:
        d = C.ledger_dir(seed)
        for name, digest in C.LEDGER_SHA[seed].items():
            if C.sha256_file(os.path.join(d, name)) != digest:
                fails('ROSTER', '%s %s SHA differs' % (seed, name))
        hdr = json.load(open(os.path.join(d, 'HEADER.json'), encoding='utf-8'))
        want = {'seed': int(seed), 'batch_size': 128, 'store': 'xy30', 'matmul_precision': 'highest',
                'deterministic': True, 'cache_index_sha256': C.WINDOWS_SHA, 'tools_sha256': C.TOOLS_SHA}
        for k_, v in want.items():
            if hdr.get(k_) != v:
                fails('ROSTER', '%s header %s = %r' % (seed, k_, hdr.get(k_)))
        ck = hdr.get('checkpoint', {})
        if ck.get('path') != C.CHECKPOINT[seed]['path'] or ck.get('sha256') != C.CHECKPOINT[seed]['sha256'] or \
                ck.get('lineage_sha256') != C.CHECKPOINT[seed]['lineage_sha256'] or ck.get('epoch') != 100 or \
                ck.get('checkpoint_complete') != 100 or ck.get('state') != 'completed_finished' or \
                any(ck.get('console_counts', {}).values()):
            fails('ROSTER', '%s header checkpoint block' % seed)
        idx = json.load(open(os.path.join(d, 'INDEX.json'), encoding='utf-8'))
        ids = [r['scenario_id'] for r in idx]
        if len(set(ids)) != len(ids) or set(ids) != set(ro.rows):
            fails('ROSTER', '%s INDEX ids differ from the cache (both directions / duplicates)' % seed)
        idents = [json.loads(l) for l in open(os.path.join(d, 'ACTION_IDENTITIES.jsonl'), encoding='utf-8')]
        if [x['scenario_id'] for x in idents] != ids:
            fails('ROSTER', '%s ACTION_IDENTITIES order differs from INDEX' % seed)
        st = collections.Counter()
        shards[seed] = {}
        for r, ident in zip(idx, idents):
            sid = r['scenario_id']
            if sid not in ro.rows:
                continue
            m, k, L = ro.meta[sid], ro.k[sid], ro.L[sid]
            crow = ro.rows[sid]
            if r['superset_index'] != crow['superset_index'] or r['file'] != crow['npz_file'] or \
                    r['actions'] != 1 + 2 * k + k * L:
                fails('ROSTER', '%s INDEX row differs from cache' % seed, scenario_id=sid)
            acts = R.ref_actions(m['slot_ids'], m['cand_ids'])
            if ident['superset_index'] != crow['superset_index'] or ident['slot_ids'] != m['slot_ids'] or \
                    ident['candidate_ids'] != m['cand_ids'] or [tuple(x) for x in ident['action_ids']] != acts or \
                    ident['order_slots'] != list(range(1, k + 1)):
                fails('ROSTER', '%s ACTION_IDENTITIES row differs' % seed, scenario_id=sid)
            arr, digest, nbytes = F.read_shard(os.path.join(d, r['file']))
            if digest != r['sha256']:
                fails('ROSTER', '%s shard SHA differs from INDEX' % seed, scenario_id=sid)
            n = 1 + k + k * L
            keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
            ok = (keys == acts and arr['traj'].shape == (n, 6, 30, 2) and arr['traj'].dtype == np.float32 and
                  arr['probs'].shape == (n, 6) and arr['top1'].dtype == np.int16 and
                  arr['order_traj'].shape == (k, 6, 30, 2) and arr['full_s0'].shape == (6, 60, 5) and
                  int((arr['a_type'] == 0).sum()) == 1 and int(arr['a_type'][0]) == 0)
            ok = ok and all(np.isfinite(arr[x]).all() for x in ('traj', 'probs', 'order_traj', 'order_probs', 'full_s0'))
            ok = ok and bool(np.array_equal(arr['top1'], np.argmax(arr['probs'], axis=-1).astype(np.int16)))
            ok = ok and int(arr['top1'].min()) >= 0 and int(arr['top1'].max()) <= 5
            ok = ok and bits_equal(arr['traj'][0], np.ascontiguousarray(arr['full_s0'][:, :30, :2]))
            if not ok:
                fails('ROSTER', '%s formal shard content check' % seed, scenario_id=sid)
            st['windows'] += 1
            st['main_actions'] += n
            st['order_rows'] += k
            st['bytes'] += nbytes
            shards[seed][sid] = {'file': r['file'], 'sha256': r['sha256']}
        st['actions_incl_order'] = st['main_actions'] + st['order_rows']
        if st['actions_incl_order'] != C.EXPECT['actions_per_seed'] or st['main_actions'] != C.EXPECT['n2_actions']:
            fails('ROSTER', '%s action totals %r' % (seed, dict(st)))
        per_seed[seed] = dict(st)
    # identity map, lexical order
    imap = os.path.join(GATES, 'IDENTITY_MAP.jsonl')
    lines = []
    for sid in ro.lexical:
        m, r, k, L = ro.meta[sid], ro.rows[sid], ro.k[sid], ro.L[sid]
        lines.append(C.canonical({
            'scenario_id': sid, 'superset_index': r['superset_index'], 'w': ro.w[sid], 'slot_ids': m['slot_ids'],
            'cand_ids': m['cand_ids'], 'k': k, 'L': L, 'fold': C.fold_of(sid), 'meta_file': r['meta_file'],
            'meta_sha256': r['meta_sha256'], 'npz_file': r['npz_file'], 'npz_sha256': r['npz_sha256'],
            'formal_shards': {s: shards[s].get(sid) for s in C.SEEDS},
            'counts': {'N1': k * L, 'N1b': k * L, 'N2': 1 + k + k * L, 'order': k},
            'compact_eligible_ordinal': None, 'bootstrap_row': None}))
    imap_sha = C.write_new(imap, ('\n'.join(lines) + '\n').encode('utf-8'))
    rec = {'started': started, 'seconds': round(time.time() - t0, 1), 'totals': totals, 'expected_totals': exp_tot,
           'lexical_independent_equal': lex_ok, 'lexical_vs_stored_index': order_cmp,
           'native_exclusions': C.EXPECT['windows_before'] - C.EXPECT['windows'],
           'cache_npz_verified': ro.verified_npz, 'per_seed': per_seed, 'identity_map': imap,
           'identity_map_sha256': imap_sha, 'failures': dict(fails.n), 'fail_samples': fails.samples,
           'bindings': bindings(),
           'passed': not fails.n and ro.verified_npz and lex_ok}
    return write_gate('ROSTER', rec)


# ================================================================================================ P / T / U
def ptu_window(ro, sid, res, fail):
    w, k, L = ro.w[sid], ro.k[sid], ro.L[sid]
    meta, arrays = ro.load(sid)                                       # what production holds
    raw = open(os.path.join(C.CACHE, ro.rows[sid]['npz_file']), 'rb').read()   # independent read for the reference
    if C.sha256_bytes(raw) != ro.rows[sid]['npz_sha256']:
        raise Stop('%s: reference read SHA' % sid)
    ref = R.ref_load(raw)
    sl, cl = meta['slot_ids'], meta['cand_ids']
    table = R.id_table(ref, sl, cl)
    base = R.ref_unshifted(table, sl)
    src_digest = R.digest4(base)
    map_ref, mm_ref = ref['w_map_polylines'], ref['w_map_polylines_mask']
    if not all(bits_equal(base[f], ref['s0_' + f]) for f in R.FIELDS):
        fail('T', 'id-table S0 differs from the cache S0', scenario_id=sid)

    def held(tag):
        res['T_s0_digest_checks'] += 1
        if R.digest4({f: arrays['s0_' + f] for f in R.FIELDS}) != src_digest:
            fail('T', 'live S0 digest differs at %s' % tag, scenario_id=sid)

    def check_args(args, rows, b, gate, tag):
        if args[0] is not rows['obj_trajs'] and not bits_equal(args[0], rows['obj_trajs']):
            fail(gate, '%s obj_trajs argument is not the built rows' % tag, scenario_id=sid)
        if args[1] is not rows['obj_trajs_mask'] and not bits_equal(args[1], rows['obj_trajs_mask']):
            fail(gate, '%s mask argument is not the built rows' % tag, scenario_id=sid)
        if not bcast_equal(args[2], map_ref, b) or not bcast_equal(args[3], mm_ref, b):
            fail(gate, '%s map arguments differ from the cache' % tag, scenario_id=sid)
        if args[4].dtype != np.int64 or args[4].shape != (b,) or np.any(args[4] != 0):
            fail(gate, '%s ego index argument' % tag, scenario_id=sid)

    for method in ('N1', 'N1b'):
        if k * L == 0:
            res['%s_zero_windows' % method] += 1
            continue
        seen = []

        def obs_p(info, seen=seen):
            b = info['stop'] - info['start']
            seen.extend(range(info['start'], info['stop']))
            for f in R.FIELDS:
                if not bits_equal(info['rows'][f], np.broadcast_to(base[f], (b,) + base[f].shape)):
                    fail('P', '%s rows %d-%d field %s differ from cached S0' % (method, info['start'], info['stop'], f),
                         scenario_id=sid)
            check_args(info['args'], info['rows'], b, 'P', method)
            res['P_rows_' + method] += b
            res['P_batches'] += 1
        held('P %s entry' % method)
        F.forward_noise_window(Probe(), meta, arrays, w, method, None, 0.0, C.EXPECT['batch_size'], observe=obs_p)
        held('P %s exit' % method)
        if seen != list(range(k * L)):
            fail('P', '%s q coverage' % method, scenario_id=sid)
        n_ang = k * L * (k if method == 'N1b' else 1)
        for ai, amp in enumerate(R.REG_AMPS[method]):
            V = R.ref_vectors(method, ai, w, n_ang)
            res['U_vectors_%s_%d' % (method, ai)] += n_ang
            seen_q = []

            def obs_t(info, V=V, ai=ai, seen_q=seen_q, method=method):
                s, e = info['start'], info['stop']
                b = e - s
                seen_q.extend(range(s, e))
                if s == 0:
                    if info['deltas'] is None or not bits_equal(info['deltas'], V):
                        fail('U', '%s a=%d vector bits / multiplicity differ' % (method, ai), scenario_id=sid)
                E = R.ref_noise_rows(table, sl, method, k, L, s, e, V)
                for f in R.FIELDS:
                    if not bits_equal(info['rows'][f], E[f]):
                        fail('T', '%s a=%d rows %d-%d %s differ from the reference' % (method, ai, s, e, f),
                             scenario_id=sid)
                check_args(info['args'], info['rows'], b, 'T', '%s a=%d' % (method, ai))
                # chosen objects: which slots changed per row
                chg = np.zeros((b, R.N_SLOTS), dtype=bool)
                for f in ('obj_trajs', 'obj_trajs_pos'):
                    x = info['rows'][f].view(np.uint32)
                    y = np.broadcast_to(base[f], info['rows'][f].shape).view(np.uint32)
                    chg |= (x != y).reshape(b, R.N_SLOTS, -1).any(axis=2)
                q = np.arange(s, e)
                if method == 'N1':
                    want = np.zeros_like(chg)
                    want[np.arange(b), q // L + 1] = True
                else:
                    want = np.zeros_like(chg)
                    want[:, 1:k + 1] = True
                if not np.array_equal(chg, want):
                    fail('U', '%s a=%d chosen objects differ from the key order' % (method, ai), scenario_id=sid)
                res['T_rows_%s_%d' % (method, ai)] += b
                res['T_batches'] += 1
            held('%s a=%d entry' % (method, ai))
            out, side = F.forward_noise_window(Probe(), meta, arrays, w, method, ai, amp, C.EXPECT['batch_size'],
                                               observe=obs_t)
            held('%s a=%d exit' % (method, ai))
            if seen_q != list(range(k * L)) or side['n_angles'] != n_ang or side['n_rows'] != k * L:
                fail('U', '%s a=%d key sequence / counts' % (method, ai), scenario_id=sid)
            res['U_keys_%s_%d' % (method, ai)] += len(R.ref_keys(method, k, L))
    # N2
    acts = R.ref_actions(sl, cl)
    for ai, amp in enumerate(R.REG_AMPS['N2']):
        V = R.ref_vectors('N2', ai, w, k + L)
        keys = R.ref_keys('N2', k, L)
        vec = {(sl[o] if kind == 'slot' else cl[o]): V[j] for j, (kind, o) in enumerate(keys)}
        ref2 = R.N2Reference(table, sl, cl, vec)
        res['U_vectors_N2_%d' % ai] += k + L

        def obs_n2(info, ai=ai, V=V, keys=keys, ref2=ref2):
            s = info['start']
            chunk = info['chunk']
            b = len(chunk)
            if s == 0:
                objs = info['objects']
                ids = [x[0] for x in objs]
                want_ids = [(sl[o] if kind == 'slot' else cl[o]) for kind, o in keys]
                if ids != want_ids or len(objs) != k + L or any(x[3] is None for x in objs) or \
                        not bits_equal(np.array([x[3] for x in objs], dtype=np.float64).reshape(-1, 2), V):
                    fail('U', 'N2 a=%d objects / vectors differ' % ai, scenario_id=sid)
            if [tuple(x) for x in chunk] != acts[s:s + b]:
                fail('T', 'N2 a=%d action keys at %d differ' % (ai, s), scenario_id=sid)
            E, _ = ref2.rows(acts[s:s + b])
            for f in R.FIELDS:
                if not bits_equal(info['built'][f], E[f]):
                    fail('T', 'N2 a=%d actions %d.. field %s differ from the reference' % (ai, s, f), scenario_id=sid)
            check_args(info['args'], info['built'], b, 'T', 'N2 a=%d' % ai)
            res['T_rows_N2_%d' % ai] += b
            res['T_batches'] += 1
        held('N2 a=%d entry' % ai)
        out, side = F.n2_window(Probe(), meta, arrays, w, ai, amp, C.EXPECT['batch_size'], observe=obs_n2)
        held('N2 a=%d exit' % ai)
        okeys = list(zip(out['a_type'].tolist(), out['o_slot'].tolist(), out['i_index'].tolist()))
        if okeys != acts:
            fail('T', 'N2 a=%d stored keys differ' % ai, scenario_id=sid)
        res['U_keys_N2_%d' % ai] += len(keys)
    res['windows'] += 1


def cmd_ptu(a):
    require('ROSTER')
    t0, started = time.time(), C.now()
    ro = C.Roster()
    fails, res = Fails(), collections.Counter()
    wanted = ro.lexical if not a.windows else [x for x in ro.lexical if x in set(open(a.windows).read().split())]
    for n, sid in enumerate(wanted, 1):
        C.check_yield()
        ptu_window(ro, sid, res, fails)
        if n % 250 == 0:
            C.log('PTU %d/%d windows, %.0f s, fails %s' % (n, len(wanted), time.time() - t0, dict(fails.n)))
    full = not a.windows
    kl, n2 = C.EXPECT['sum_kL'], C.EXPECT['n2_actions']
    exp = {'P_rows_N1': kl, 'P_rows_N1b': kl}
    exp.update({'T_rows_%s_%d' % (m, i): kl for m in ('N1', 'N1b') for i in range(4)})
    exp.update({'T_rows_N2_%d' % i: n2 for i in range(2)})
    exp.update({'U_vectors_N1_%d' % i: kl for i in range(4)})
    exp.update({'U_vectors_N1b_%d' % i: 14 * kl for i in range(4)})
    exp.update({'U_vectors_N2_%d' % i: C.EXPECT['sum_k'] + C.EXPECT['sum_L'] for i in range(2)})
    exp['windows'] = C.EXPECT['windows']
    got = {k_: res.get(k_, 0) for k_ in exp}
    cover = all(got[k_] == v for k_, v in exp.items()) if full else None
    common = {'started': started, 'seconds': round(time.time() - t0, 1), 'windows': len(wanted), 'subset': a.windows,
              'counts': dict(res), 'expected': exp if full else 'subset', 'bindings': bindings(),
              'seed_independence': 'inputs, draws and keys carry no model seed; one traversal covers both seed slots'}
    rc = 0
    for g in ('P', 'T', 'U'):
        rec = dict(common, failures=fails.n.get(g, 0), fail_samples=[x for x in fails.samples if x['gate'] == g],
                   passed=fails.n.get(g, 0) == 0 and (cover if full else False))
        rc = max(rc, write_gate(g if full else g + '_SUBSET', rec))
    return rc


# ================================================================================================ K
def marker(seed, method, ai):
    return float(C.SEEDS.index(seed) * 100 + C.EXP[method] * 10 + ai + 1)


class Echo:
    """Returns the tags it reads from its own input rows; nothing from batch positions or keys."""
    identity = {'probe': 'cl308 gate K echo stub, no model'}

    def __init__(self, n2):
        self.n2, self.calls = n2, 0

    def forward(self, obj_trajs, obj_trajs_mask, mp, mm, ti):
        self.calls += 1
        b = obj_trajs.shape[0]
        t = np.zeros((b, 6, 60, 5), dtype=np.float32)
        p = np.zeros((b, 6), dtype=np.float32)
        if self.n2:
            t[:, 0, 0:15, 0] = obj_trajs[:, :, 0, 0]
            t[:, 0, 0, 1] = obj_trajs[:, 0, 0, 1]
            mode = np.sum(obj_trajs[:, :, 0, 0].astype(np.float64), axis=1).astype(np.int64) % 6
        else:
            t[:, 0, 0, 0:2] = obj_trajs[:, 0, 0, 0:2]
            t[:, 0, 1, 0:2] = obj_trajs[:, 0, 0, 2:4]
            mode = (obj_trajs[:, 0, 0, 1].astype(np.int64) + obj_trajs[:, 0, 0, 3].astype(np.int64)) % 6
        p[np.arange(b), mode] = 1.0
        return t, p


def k_partition(ro, ref_w, seed, method, ai, kroot, res, fail, restart_test=False):
    out_dir = C.partition_dir(seed, method, ai, root=kroot)
    code = marker(seed, method, ai)
    key = '%s|%s|%d' % (seed, method, ai)
    plan = {}
    for sid in ro.lexical:
        k, L = ro.k[sid], ro.L[sid]
        plan[sid] = (1 + k + k * L) if method == 'N2' else k * L
    verified = set()

    def check_shard(rec, odir):
        sid = rec['scenario_id']
        if rec['n_rows'] == 0:
            return
        arr, digest, _ = F.read_shard(os.path.join(odir, rec['file']), rec['sha256'])
        meta = ro.meta[sid]
        sl, cl = meta['slot_ids'], meta['cand_ids']
        k, L = R.ref_counts(sl, cl)
        wv = ref_w[sid]
        if sorted(arr) != sorted(C.NPZ_FIELDS[method]):
            fail('K', 'fields %s' % sorted(arr), scenario_id=sid, part=key)
            return
        if method != 'N2':
            n = k * L
            if arr['traj'].shape != (n, 6, 30, 2) or arr['probs'].shape != (n, 6) or arr['top1'].dtype != np.int16:
                fail('K', 'shapes', scenario_id=sid, part=key)
                return
            q = np.arange(n)
            exp = np.stack([np.full(n, code), np.full(n, wv), q // 4096, q % 4096], axis=1).astype(np.float32)
            got = np.concatenate([arr['traj'][:, 0, 0, 0:2], arr['traj'][:, 0, 1, 0:2]], axis=1)
            bad = int(np.any(got != exp, axis=1).sum())
            badt = int((arr['top1'].astype(np.int64) != (wv + q % 4096) % 6).sum())
            if bad or badt:
                fail('K', '%d wrong tags, %d wrong top1' % (bad, badt), scenario_id=sid, part=key)
            res['K_rows|' + key] += n
            m = R.ref_prefix_mask(method, k, L)
            if m is not None:
                res['K_aligned_rows|' + key] += int(m.sum())
                res['K_aligned_windows|' + key] += 1
                if int(m.sum()) != 448:
                    fail('K', 'aligned prefix count %d' % int(m.sum()), scenario_id=sid, part=key)
            if method == 'N1':                     # (o, r) recovery from q
                o, r = q // L + 1, q % L
                if not (np.array_equal(np.bincount(o, minlength=k + 1)[1:], np.full(k, L)) and r.max() == L - 1):
                    fail('K', 'N1 (o, r) recovery', scenario_id=sid, part=key)
        else:
            acts = R.ref_actions(sl, cl)
            keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
            if keys != acts:
                fail('K', 'N2 keys differ from the independent roster', scenario_id=sid, part=key)
                return
            pos = {x: p_ for p_, x in enumerate(sl) if x is not None}
            exp = np.zeros((len(acts), 15), dtype=np.float32)
            for j, (t_, o, i) in enumerate(acts):
                for p_, x in enumerate(R.ref_post_ids(sl, cl, t_, o, i)):
                    exp[j, p_] = 0.0 if x is None else (code if p_ == 0 else
                                                       (pos[x] if x in pos else 1000 + cl.index(x)))
                res['K_kind_%d|%s' % (t_, key)] += 1
            got = arr['traj'][:, 0, 0:15, 0]
            bad = int(np.any(got != exp, axis=1).sum())
            badw = int((arr['traj'][:, 0, 0, 1] != wv).sum())
            badt = int((arr['top1'].astype(np.int64) != np.sum(exp.astype(np.float64), axis=1).astype(np.int64) % 6).sum())
            if bad or badw or badt:
                fail('K', '%d wrong slot tags, %d wrong window tag, %d wrong top1' % (bad, badw, badt),
                     scenario_id=sid, part=key)
            res['K_rows|' + key] += len(acts)
        verified.add(sid)
        if not restart_test:
            os.remove(os.path.join(odir, rec['file']))              # own test shard, verified; budget one at a time

    if method != 'N2':
        def mutate(info):
            rows = {f: np.array(info['rows'][f], copy=True) for f in R.FIELDS}
            q = np.arange(info['start'], info['stop'])
            rows['obj_trajs'][:, 0, 0, 0] = code
            rows['obj_trajs'][:, 0, 0, 1] = info['w']
            rows['obj_trajs'][:, 0, 0, 2] = q // 4096
            rows['obj_trajs'][:, 0, 0, 3] = q % 4096
            return rows
        kw = {'mutate': mutate}
    else:
        def mutate_src(meta, s0p, candp):
            s0m = {f: np.array(s0p[f], copy=True) for f in R.FIELDS}
            cm = {f: np.array(candp[f], copy=True) for f in R.FIELDS}
            nv = sum(1 for x in meta['slot_ids'] if x is not None)
            s0m['obj_trajs'][0, 0, 0] = code
            s0m['obj_trajs'][0, 0, 1] = ro.w[meta['scenario_id']]
            for p_ in range(1, nv):
                s0m['obj_trajs'][p_, 0, 0] = p_
            for i in range(len(meta['cand_ids'])):
                cm['obj_trajs'][i, 0, 0] = 1000 + i
            return s0m, cm
        kw = {'mutate_src': mutate_src}
    producer = {'role': 'gate K test partition (echo stub)', 'code_sha256': C.code_digests()}
    adapter = Echo(method == 'N2')
    if restart_test:
        # interruption after 3 committed shards, a torn index tail and an orphan shard, then resume
        st1 = F.run_partition(ro, seed, method, ai, adapter, out_dir, producer, after_commit=check_shard,
                              stop_after=3, **kw)
        ip = os.path.join(out_dir, 'INDEX.jsonl')
        rows, _ = C.read_lines(ip)
        st_orphan = F.run_partition(ro, seed, method, ai, adapter, out_dir, producer, stop_after=1, **kw)
        rows2, _ = C.read_lines(ip)
        last = rows2[-1]
        data = open(ip, 'rb').read()
        cut = data.rfind(b'\n', 0, len(data) - 1) + 1
        with open(ip, 'r+b') as f:                                  # drop the last index line -> orphan shard
            f.truncate(cut)
        with open(ip, 'ab') as f:
            f.write(b'{"scenario_id": "torn')                      # torn tail without newline
        res['K_restart_orphan_file|' + key] = int(last.get('file') is not None and
                                                  os.path.exists(os.path.join(out_dir, last['file'])))
        st2 = F.run_partition(ro, seed, method, ai, adapter, out_dir, producer, after_commit=check_shard, **kw)
        res['K_restart_resumed|' + key] = st2['resumed']
        res['K_restart_orphans_adopted|' + key] = st2['orphans_adopted']
        res['K_restart_torn_bytes|' + key] = st2['torn_index_bytes']
        if st2['orphans_adopted'] != (1 if last.get('file') else 0) or st2['torn_index_bytes'] == 0 or \
                st1.get('stopped_early') is not True or sum(1 for r in rows if r['file']) != 3:
            fail('K', 'restart reconciliation %r %r' % (st1, st2), part=key)
        # verify the first committed shards too (they were kept for the restart test), then delete all
        for r in rows:
            if r['n_rows'] and r['scenario_id'] not in verified:
                check_shard(r, out_dir)
        for r in C.read_lines(ip)[0]:
            if r.get('file') and os.path.exists(os.path.join(out_dir, r['file'])):
                os.remove(os.path.join(out_dir, r['file']))
        stats = st2
    else:
        stats = F.run_partition(ro, seed, method, ai, adapter, out_dir, producer, after_commit=check_shard, **kw)
    idx, torn = C.read_lines(os.path.join(out_dir, 'INDEX.jsonl'))
    listed = [r['scenario_id'] for r in idx]
    if listed != ro.lexical or torn:
        fail('K', 'index windows differ from the plan (missing / extra / repeated / order)', part=key)
    for r in idx:
        sid = r['scenario_id']
        if r['n_rows'] != plan[sid] or r['w'] != ref_w[sid] or (r['n_rows'] == 0) != (r['file'] is None):
            fail('K', 'index record counts / w / zero-count entry', scenario_id=sid, part=key)
        if r['n_rows'] and sid not in verified:
            fail('K', 'committed shard never verified', scenario_id=sid, part=key)
    res['K_zero_count_entries|' + key] = sum(1 for r in idx if r['n_rows'] == 0)
    res['K_windows|' + key] = len(idx)
    left = [x for x in os.listdir(os.path.join(out_dir, 'w'))]
    if left:
        fail('K', '%d test shards left' % len(left), part=key)
    return stats


def cmd_k(a):
    require('ROSTER', 'P', 'T', 'U')
    t0, started = time.time(), C.now()
    ro = C.Roster()
    ref_w = R.ref_lexical(open(os.path.join(C.CACHE, 'WINDOWS.jsonl'), 'rb').read())
    kroot = os.path.join(C.WORK, 'ktest')
    if os.path.exists(kroot) and os.listdir(kroot):
        raise Stop('K test directory is not empty')
    os.makedirs(kroot, exist_ok=True)
    fails, res = Fails(), collections.Counter()
    stats = {}
    for seed in C.SEEDS:
        for method, ai in C.PARTITIONS:
            C.check_yield()
            restart = (seed == C.SEEDS[0] and ai == 0)               # N1 a0, N1b a0, N2 a0 of the first seed
            tp = time.time()
            stats['%s|%s|%d' % (seed, method, ai)] = dict(
                k_partition(ro, ref_w, seed, method, ai, kroot, res, fails, restart_test=restart),
                seconds=round(time.time() - tp, 1), restart_test=restart)
            C.log('K %s %s %d done, fails %s' % (seed, method, ai, dict(fails.n)))
    tot = ro.totals()
    exp_rows = {'N1': C.EXPECT['sum_kL'], 'N1b': C.EXPECT['sum_kL'], 'N2': C.EXPECT['n2_actions']}
    rows_ok = all(res.get('K_rows|%s|%s|%d' % (s, m, i)) == exp_rows[m] for s in C.SEEDS for m, i in C.PARTITIONS)
    al_ok = all(res.get('K_aligned_rows|%s|%s|%d' % (s, m, i)) == C.EXPECT['aligned_rows'] for s in C.SEEDS for m, i in C.PARTITIONS
                if m != 'N2')
    zero_ok = all(res.get('K_zero_count_entries|%s|%s|%d' % (s, m, i)) == (C.EXPECT['zero_draw_windows'] if m != 'N2' else 0)
                  for s in C.SEEDS for m, i in C.PARTITIONS)
    kinds_ok = all(res.get('K_kind_0|%s|N2|%d' % (s, i)) == C.EXPECT['windows'] and res.get('K_kind_1|%s|N2|%d' % (s, i)) == C.EXPECT['sum_k']
                   and res.get('K_kind_2|%s|N2|%d' % (s, i)) == C.EXPECT['sum_kL'] for s in C.SEEDS for i in range(2))
    rec = {'started': started, 'seconds': round(time.time() - t0, 1), 'counts': dict(res), 'partition_stats': stats,
           'roster_totals': tot, 'rows_ok': rows_ok, 'aligned_ok': al_ok, 'zero_count_ok': zero_ok,
           'n2_kinds_ok': kinds_ok, 'failures': fails.n.get('K', 0), 'fail_samples': fails.samples,
           'ktest_dir': kroot, 'bindings': bindings(),
           'passed': fails.n.get('K', 0) == 0 and rows_ok and al_ok and zero_ok and kinds_ok}
    return write_gate('K', rec)


# ================================================================================================ pseudo-truth
def cmd_pseudo(a):
    require('ROSTER')
    import cl308_kernel as KN
    t0, started = time.time(), C.now()
    ro = C.Roster()
    ES = KN.load_scorer()
    fails = Fails()
    per = {}
    for seed in C.SEEDS:
        idx = {r['scenario_id']: r for r in json.load(open(os.path.join(C.ledger_dir(seed), 'INDEX.json'),
                                                            encoding='utf-8'))}
        st = collections.Counter()
        max_d = -np.inf
        for n, sid in enumerate(ro.lexical, 1):
            C.check_yield()
            r = idx[sid]
            arr, _, _ = F.read_shard(os.path.join(C.ledger_dir(seed), r['file']), r['sha256'])
            arrays = {x: arr[x] for x in ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')}
            meta = ro.meta[sid]
            res = KN.pseudo_truth_window(ES, arrays, meta)
            st['windows'] += 1
            st['actions'] += res['actions']
            st['scorable'] += int(res['scorable'])
            if not res['ok']:
                fails('PSEUDO', res['msg'], seed=seed, scenario_id=sid)
            if res['max_D_mm'] is not None:
                max_d = max(max_d, res['max_D_mm'])
            if n % 500 == 0:
                C.log('pseudo %s %d/%d, %.0f s' % (seed, n, len(ro.lexical), time.time() - t0))
        st_d = dict(st)
        st_d['max_D_mm'] = float(max_d)
        per[seed] = st_d
    fx = KN.run_fixtures(ES)
    real_ok = not fails.n and all(per[s]['windows'] == C.EXPECT['windows'] and per[s]['actions'] == C.EXPECT['n2_actions'] and
                                  per[s]['scorable'] == C.EXPECT['windows'] for s in C.SEEDS)
    rec = {'started': started, 'seconds': round(time.time() - t0, 1), 'per_seed': per, 'failures': dict(fails.n),
           'fail_samples': fails.samples, 'fixtures': fx, 'real_passed': real_ok, 'fixtures_passed': fx['passed'],
           'kernel': KN.kernel_identity(), 'h5_opened': False, 'truth_provider': None,
           'status': 'array arithmetic PASS / production equivalence pending' if real_ok and fx['passed'] else 'FAIL',
           'bindings': bindings(), 'passed': real_ok and fx['passed']}
    return write_gate('PSEUDOTRUTH', rec)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('roster', 'ptu', 'k', 'pseudo'))
    ap.add_argument('--windows')
    a = ap.parse_args(argv)
    os.makedirs(GATES, exist_ok=True)
    C.log('start %s pid %d threads %s' % (a.cmd, os.getpid(), C.thread_state()))
    try:
        return {'roster': cmd_roster, 'ptu': cmd_ptu, 'k': cmd_k, 'pseudo': cmd_pseudo}[a.cmd](a)
    except Stop as e:
        C.log('STOP: %s' % e)
        traceback.print_exc()
        return 4
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
