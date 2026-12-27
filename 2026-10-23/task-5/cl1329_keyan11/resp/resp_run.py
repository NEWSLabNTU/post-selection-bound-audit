"""Model response table, AutoBot and Wayformer reader layers (research 11, 2026-12-25; 241 only).

Order: coordinator 2026-12-25 part 2 (four cells: NDPNet, AutoBot, Wayformer, DenseTNT; "不等主线总表读完就接着跑另三格");
science: main board note c1c9e9c7... sections 2-5.  The computation is response_core.py (beside this file,
digest-checked, the same file the NDPNet table used); this layer reads one model's three WOMD evaluation ledgers and
passes, per window, the ledger's own action keys mapped to (kind, slot, candidate), the Top-1 trajectories over the 30
scored frames (float64) and the whole stored output bytes.

AutoBot (CL436 formal read; ledger dirs, header/index/identities digests from its FORMAL_CONFIG.json 1eca6e2d):
  per seed <dir>/INDEX.json rows (scenario_id, superset_index, file, sha256, actions), read in superset_index order as
  the CL436 reader does (womdr/inputs.py Ledger); <dir>/ACTION_IDENTITIES.jsonl gives slot_ids, candidate_ids and the
  action list per window (n = occupied slots - 1, L = number of candidates); each shard w/<key>.npz (sha256 checked)
  holds traj (A, 6, 30, 2) float32, probs (A, 6), top1 (A,) int16, a_type/o_slot/i_index (cl131 codes 0 S0, 1 D, 2 R).
  Top-1 = traj[a, top1[a]]; top1 must equal argmax(probs) (first maximum; cl131/model_adapter.py top1()).
  Order controls (order_traj ...) are not actions of the note and are not passed.
  Whole stored output = traj[a] and probs[a] bytes.
Wayformer (WF first read; ledger = F.json[seed]['path'] + '/ledger', F.json of WF-O-CL1307-a01.entry, digest F_PIN):
  INDEX.json (digest from F.json) windows in ledger order, HEADER.json (digest from INDEX); per window
  <window_id>.npz (sha256 from INDEX) with trajectory (A, 6, 60, 5) float32, probability (A, 6), top1 (A,) int16;
  actions [{kind S0/D/R, slot, candidate}] in ledger order.  Top-1 = trajectory[a, top1[a], :30, :2] (readers39
  native.py decode: q = trajectory[:, :, :30, :2], win = probability.argmax(1) == top1, J = j[ix, win]).
  Whole stored output = trajectory[a] and probability[a] bytes.
No label: an audit hook refuses any open under the label roots except the model's three ledger directories (and, for
Wayformer, its F.json), any path with a truth word, 'restricted', 'C_TRAIN' or 'densetnt', and the NDPNet T1 roots;
three refusal probes run before the first ledger byte.  Writes only into <out>: windows_<seed>.tsv (stays on the
host), dup_groups.json, summary.json.
Version r2 (2026-12-25): r1 (69d2f231..., kept in old/) took the AutoBot row count from INDEX 'actions'; on 241 the first
window's stored rows differ from that field (STOP 'AutoBot traj shape', ssh #11528), while ACTION_IDENTITIES (digest
pinned) lists exactly the stored actions (compared action by action below).  r2 takes the row count from
ACTION_IDENTITIES, counts INDEX 'actions' minus rows per window into the ledger record (no stop), and puts the shapes
into the stop message.  Wayformer path unchanged.
usage: python -I -B resp_run.py <AutoBot|Wayformer> <out dir, empty> <response_core sha256>"""
import hashlib
import io
import json
import os
import sys
import time

LABEL_ROOTS = ('/mnt/evo/thsxw/womd_eval', '/home/thsxw/cl436_womd_reader')
WORDS = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth')
SAMPLE_EVERY = 100
SEEDS = (20261006, 20261007, 20261008)

AUTOBOT = {
    20261006: dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006',
                   header='54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
                   index='a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                   identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'),
    20261007: dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007',
                   header='d1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307',
                   index='e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                   identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'),
    20261008: dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008',
                   header='f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c',
                   index='377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
                   identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5')}
WF_F = '/home/thsxw/WF-O-CL1307-a01.entry/F.json'
WF_F_PIN = '02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e'
WF_LEDGERS = {20261006: '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger',
              20261007: '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger',
              20261008: '/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger'}
NDP_T1 = '/home/thsxw/cl1330_ndp_t1_'


class Stop(Exception):
    pass


def need(x, what):
    if not x:
        raise Stop(what)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def read_checked(path, want, what):
    with open(path, 'rb') as f:
        b = f.read()
    need(sha_bytes(b) == want, 'digest ' + what)
    return b


def autobot_seed(np, cfg, seed):
    """Yields (window_id, n, L, keys, top1 float64 (A, 30, 2), full bytes list) in superset_index order."""
    d = cfg['dir']
    header = json.loads(read_checked(os.path.join(d, 'HEADER.json'), cfg['header'], 'AutoBot header'))
    need(int(header['seed']) == seed and header['store'] == 'xy30', 'AutoBot header seed/store')
    rows = json.loads(read_checked(os.path.join(d, 'INDEX.json'), cfg['index'], 'AutoBot index'))
    raw = read_checked(os.path.join(d, 'ACTION_IDENTITIES.jsonl'), cfg['identities'], 'AutoBot identities')
    ident = {}
    for line in raw.decode('utf-8').splitlines():
        if line.strip():
            x = json.loads(line)
            need(x['scenario_id'] not in ident, 'AutoBot identity repeated')
            ident[x['scenario_id']] = x
    rows = sorted(rows, key=lambda r: int(r['superset_index']))
    need(len(rows) == len(ident) == len({r['scenario_id'] for r in rows}), 'AutoBot window count')
    info = dict(dir=d, windows=len(rows), cache_index_sha256=header['cache_index_sha256'],
                checkpoint_sha256=header['checkpoint']['sha256'], index_actions=sum(int(r['actions']) for r in rows),
                actions=sum(len(ident[r['scenario_id']]['action_ids']) for r in rows), index_minus_rows={})
    yield info
    diff = info['index_minus_rows']
    kmap = {0: 'S0', 1: 'D', 2: 'R'}
    for r in rows:
        x = ident[r['scenario_id']]
        need(int(x['superset_index']) == int(r['superset_index']), 'AutoBot superset index')
        p = os.path.normpath(os.path.join(d, r['file']))
        need(p.startswith(d + os.sep) and '..' not in r['file'], 'AutoBot shard path')
        b = read_checked(p, r['sha256'], 'AutoBot shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as z:
            a = {k: z[k] for k in ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')}
        A = len(x['action_ids'])
        dk = str(int(r['actions']) - A)
        diff[dk] = diff.get(dk, 0) + 1
        need(a['traj'].shape == (A, 6, 30, 2) and a['traj'].dtype == np.float32,
             'AutoBot traj shape %s %s rows %d index %d' % (a['traj'].shape, a['traj'].dtype, A, int(r['actions'])))
        need(a['probs'].shape == (A, 6) and a['top1'].shape == (A,), 'AutoBot probs/top1 shape')
        need(np.isfinite(a['traj']).all() and np.isfinite(a['probs']).all(), 'AutoBot finite')
        need(np.array_equal(a['top1'].astype(np.int64), np.argmax(a['probs'], axis=1)), 'AutoBot top1 is not the first maximum')
        acts = [tuple(int(v) for v in t) for t in zip(a['a_type'], a['o_slot'], a['i_index'])]
        need(acts == [tuple(v) for v in x['action_ids']], 'AutoBot actions differ from ACTION_IDENTITIES')
        n = sum(1 for s in x['slot_ids'] if s is not None) - 1
        L = len(x['candidate_ids'])
        keys = [(kmap[k], o, i) for k, o, i in acts]
        top1 = a['traj'][np.arange(A), a['top1'].astype(np.int64)].astype(np.float64)
        full = [a['traj'][j].tobytes() + a['probs'][j].tobytes() for j in range(A)]
        yield r['scenario_id'], n, L, keys, top1, full


def wayformer_seed(np, F, seed):
    d = WF_LEDGERS[seed]
    f = F[str(seed)]
    need(os.path.join(f['path'], 'ledger') == d, 'Wayformer ledger path differs from F.json')
    index = json.loads(read_checked(os.path.join(d, 'INDEX.json'), f['header']['ledger/INDEX.json'], 'WF index'))
    header = json.loads(read_checked(os.path.join(d, 'HEADER.json'), index['header_sha256'], 'WF header'))
    need(index['header_sha256'] == f['header']['ledger/HEADER.json'], 'WF header digest differs from F.json')
    need(header['schema'] == 'cl787-ledger-v1' and header['store'] == 'full' and header['K'] == 31
         and header['slots'] == 32, 'WF header schema')
    rows = index['windows']
    need(len(rows) == len({r['window_id'] for r in rows}), 'WF window repeated')
    info = dict(dir=d, windows=len(rows), checkpoint_sha256=f['model']['checkpoint_sha256'],
                actions=sum(len(r['actions']) for r in rows))
    yield info
    for r in rows:
        wid = r['window_id']
        need(len(wid) == 64 and all(c in '0123456789abcdef' for c in wid), 'WF window id')
        b = read_checked(os.path.join(d, wid + '.npz'), r['shard_sha256'], 'WF shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as z:
            t, p, top = z['trajectory'], z['probability'], z['top1']
        A = len(r['actions'])
        need(t.shape == (A, 6, 60, 5) and t.dtype == np.float32, 'WF trajectory shape')
        need(p.shape == (A, 6) and p.dtype == np.float32 and top.shape == (A,) and top.dtype == np.int16, 'WF shapes')
        need(np.isfinite(t).all() and np.isfinite(p).all(), 'WF finite')
        need(np.array_equal(top.astype(np.int64), np.argmax(p, axis=1)), 'WF top1 is not the first maximum')
        keys = []
        for x in r['actions']:
            k = x['kind']
            need(k in ('S0', 'D', 'R'), 'WF action kind')
            keys.append((k, int(x['slot']), int(x['candidate'])))
        n = sum(1 for s in r['slot_ids'] if s is not None) - 1
        L = len(r['candidate_ids'])
        top1 = t[np.arange(A), top.astype(np.int64), :30, :2].astype(np.float64)
        full = [t[j].tobytes() + p[j].tobytes() for j in range(A)]
        yield wid, n, L, keys, top1, full


def guard_install(out, here, allowed_dirs, allowed_files):
    opened = []
    quiet = (out + '/', here + '/', sys.prefix + '/', sys.base_prefix + '/')

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if ap.startswith(out + '/'):
            return
        low = ap.lower()
        inside = ap in allowed_files or any(ap.startswith(x + '/') for x in allowed_dirs)
        if (any(w in low for w in WORDS) or 'restricted' in ap or 'C_TRAIN' in ap or 'densetnt' in low
                or ap.startswith(NDP_T1) or (ap.startswith(LABEL_ROOTS) and not inside)):
            raise PermissionError('guard refused an open')
        if not ap.startswith(quiet):
            opened.append(ap)

    sys.addaudithook(hook)
    return opened


def main(model, out, core_sha):
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'response_core.py'), 'rb') as f:
        core_raw = f.read()
    if sha_bytes(core_raw) != core_sha:
        print('STOP core digest')
        return 5
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha_bytes(f.read())
    sys.path.insert(0, here)
    import response_core as rc
    res = rc.selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    if model not in ('AutoBot', 'Wayformer'):
        print('STOP model')
        return 2
    if os.listdir(out):
        print('STOP out not empty')
        return 5
    if model == 'AutoBot':
        dirs = tuple(AUTOBOT[s]['dir'] for s in SEEDS)
        files_ok = ()
    else:
        dirs = tuple(WF_LEDGERS[s] for s in SEEDS)
        files_ok = (WF_F,)
    opened = guard_install(out, here, dirs, files_ok)
    probes = ('/mnt/evo/thsxw/womd_eval/formal_v1/cache/__probe_does_not_exist__',
              '/mnt/evo/thsxw/womd_eval/__label_probe_does_not_exist__',
              dirs[0] + '/truth__probe_does_not_exist__')
    for probe in probes:
        try:
            open(probe, 'rb')
            print('STOP probe accepted', probe)
            return 6
        except PermissionError:
            print('PROBE refused', probe)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    import numpy as np
    import resource
    print('CODE response_core', core_sha, 'resp_run', me, 'numpy', np.__version__, 'model', model, flush=True)
    F = None
    if model == 'Wayformer':
        F = json.loads(read_checked(WF_F, WF_F_PIN, 'WF F.json'))
    seeds, dups, files, order = {}, {}, {}, None
    t0 = time.perf_counter()
    for seed in SEEDS:
        t = time.perf_counter()
        gen = autobot_seed(np, AUTOBOT[seed], seed) if model == 'AutoBot' else wayformer_seed(np, F, seed)
        info = next(gen)
        files[str(seed)] = info
        print('LEDGER', seed, json.dumps(info, sort_keys=True), flush=True)
        S = rc.Seed()
        sampled = sample_equal = 0
        dups[str(seed)] = {}
        ids = []
        with open(os.path.join(out, 'windows_%d.tsv' % seed), 'x', encoding='utf-8') as tsv:
            tsv.write('\t'.join(('window_id', 'n', 'L', 'deletions', 'replacements', 'eq_s0', 'eq_d', 'full_s0',
                                 'full_d', 'effective', 'slot_distinct_min', 'slot_distinct_max', 'invisible',
                                 'max_d_mm', 'max_r_mm', 'max_all_mm', 'dup_groups', 'partition', 'dup_sig')) + '\n')
            for z, (wid, n, L, keys, top1, full) in enumerate(gen):
                ids.append(wid)
                rec, dD, dR, dup = rc.window(keys, top1, full, n, L)
                if z % SAMPLE_EVERY == 0:
                    pos = {k: x for x, k in enumerate(keys)}
                    order_k = [('D', i, -1) for i in range(1, n + 1)] + [('R', i, j) for i in range(1, n + 1)
                                                                         for j in range(L)]
                    s0 = top1[pos[('S0', -1, -1)]]
                    ind = rc.independent_displacement([top1[pos[k]].tolist() for k in order_k], s0.tolist())
                    sampled += 1
                    sample_equal += ind == dD + dR
                S.add(wid, rec, dD, dR)
                if dup:
                    dups[str(seed)][wid] = dup
                ps = rec['per_slot']
                tsv.write('\t'.join(str(v) for v in (
                    wid, n, L, rec['deletions'], rec['replacements'], rec['eq_s0'], rec['eq_d'], rec['full_s0'],
                    rec['full_d'], rec['effective'], min(ps) if ps else None, max(ps) if ps else None,
                    rec['invisible'], repr(rec['max_d']), repr(rec['max_r']), repr(rec['max_all']), rec['dup_groups'],
                    rec['partition'], rec['dup_sig'])) + '\n')
        if order is None:
            order = ids
        elif ids != order:
            print('STOP window order differs between seeds')
            return 4
        seeds[str(seed)] = S
        summ = S.summary()
        summ.update(independent_displacement=dict(windows=sampled, equal=sample_equal))
        print('SEED', seed, json.dumps(summ, sort_keys=True))
        print('SEED', seed, 'seconds', round(time.perf_counter() - t, 1), 'rss_KiB',
              resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
        seeds[str(seed)].summary_cache = summ
        if sample_equal != sampled:
            print('STOP independent displacement differs')
            return 4
    cx = rc.cross(seeds)
    print('CROSS', json.dumps(cx, sort_keys=True))
    with open(os.path.join(out, 'dup_groups.json'), 'x', encoding='utf-8') as f:
        f.write(json.dumps(dups, sort_keys=True))
    total = dict(model=model, core=core_sha, reader=me, version=rc.VERSION, numpy=np.__version__,
                 ledgers=files, seeds={k: v.summary_cache for k, v in seeds.items()}, cross=cx,
                 seconds=round(time.perf_counter() - t0, 1))
    with open(os.path.join(out, 'summary.json'), 'x', encoding='utf-8') as f:
        f.write(json.dumps(total, sort_keys=True, indent=1))
    print('OPENED_COUNT', len(set(opened)))
    print('OPENED_OUTSIDE_LEDGERS', json.dumps(sorted(p for p in set(opened)
                                                      if not any(p.startswith(x + '/') for x in dirs))))
    for name in sorted(os.listdir(out)):
        with open(os.path.join(out, name), 'rb') as f:
            b = f.read()
        print('FILE', name, len(b), sha_bytes(b))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]))
    except Stop as e:
        print('STOP', str(e)[:200])
        sys.exit(4)
    except Exception as e:
        import traceback
        print('ERROR', type(e).__name__, str(e)[:200])
        print(' | '.join(traceback.format_exc().splitlines()[-4:])[:800])
        sys.exit(1)
