"""Local synthetic harness for CL308 (Windows, no server data).  Builds a fake WOMD-shaped cache with a few windows
and two 'formal' ledgers produced by the stub model through cl131.ledger.run_window, then runs every stage.
usage: python run_local.py OUTDIR
"""
import hashlib
import io
import json
import os
import shutil
import sys

OUT = os.path.abspath(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
CODE_SRC = os.path.join(HERE, '..', 'code')
TOOLS = r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\tools'
if os.path.exists(OUT):
    shutil.rmtree(OUT)
T = os.path.join(OUT, 'T')
os.makedirs(os.path.join(T, 'work', 'gates'))
os.makedirs(os.path.join(T, 'work', 'status'))
shutil.copytree(CODE_SRC, os.path.join(T, 'code'))
CACHE = os.path.join(OUT, 'cache')
LED = os.path.join(OUT, 'phase_b_r3')
os.makedirs(os.path.join(CACHE, 'w'))
os.environ.update(CL308_LOCAL_TEST='1', CL308_T=T, CL308_TOOLS_PARENT=TOOLS, CL308_CACHE=CACHE, CL308_LEDGER_ROOT=LED,
                  OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
sys.path.insert(0, os.path.join(T, 'code'))
import numpy as np  # noqa: E402

rng = np.random.default_rng(5)
# windows: (k, L) incl. L=0, L>32 (tail batches), k<14 with L=0
spec = [(14, 3), (14, 40), (5, 0), (14, 1), (14, 33), (1, 0), (14, 10)]
rows = []
metas = {}
arrays_by = {}
for n, (k, L) in enumerate(spec):
    sid = 'scn%02d%s' % (n, 'ab'[n % 2])
    slot_ids = ['ego%d' % n] + ['t%d_%d' % (n, j) for j in range(1, k + 1)] + [None] * (14 - k)
    cand_ids = ['c%d_%d' % (n, j) for j in range(L)]

    def obj(m):
        x = rng.normal(0, 20, (m, 21, 39)).astype(np.float32)
        mk = rng.random((m, 21)) > 0.2
        mk[:, -1] = True
        x[~mk] = 0.0
        x[:, 0, 5] = -0.0
        pos = rng.normal(0, 20, (m, 21, 3)).astype(np.float32)
        pos[~mk] = 0.0
        lp = rng.normal(0, 20, (m, 3)).astype(np.float32)
        return x, mk, pos, lp
    s = obj(15)
    for f in s:
        f[k + 1:] = 0
    c = obj(L)
    arr = {'s0_obj_trajs': s[0], 's0_obj_trajs_mask': s[1], 's0_obj_trajs_pos': s[2], 's0_obj_trajs_last_pos': s[3],
           'cand_obj_trajs': c[0], 'cand_obj_trajs_mask': c[1], 'cand_obj_trajs_pos': c[2],
           'cand_obj_trajs_last_pos': c[3],
           'w_map_polylines': rng.normal(0, 1, (16, 20, 29)).astype(np.float32),
           'w_map_polylines_mask': rng.random((16, 20)) > 0.5,
           'w_map_polylines_center': np.zeros((16, 3), np.float32), 'w_track_index_to_predict': np.array(0),
           'w_center_objects_world': np.zeros(10, np.float32), 'w_map_center': np.zeros(3, np.float32),
           'w_center_objects_type': np.array(1)}
    stem = 'w/' + hashlib.sha256(sid.encode()).hexdigest()
    buf = io.BytesIO()
    np.savez(buf, **arr)
    open(os.path.join(CACHE, stem + '.npz'), 'wb').write(buf.getvalue())
    meta = dict(window_id=sid, scenario_id=sid, superset_index=100 + 3 * n, slot_ids=slot_ids, cand_ids=cand_ids,
                n_occ=k, N_w=k + L, L_w=L, status='cached', t1={'a': True}, future_zero=True)
    json.dump(meta, open(os.path.join(CACHE, stem + '.json'), 'w'))
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    rows.append(dict(window_id=sid, scenario_id=sid, superset_index=meta['superset_index'], status='cached',
                     meta_file=stem + '.json', npz_file=stem + '.npz', meta_sha256=sha(os.path.join(CACHE, stem + '.json')),
                     npz_sha256=sha(os.path.join(CACHE, stem + '.npz')), native=1, deletion=k, replacement=14 * L, order=k))
    metas[sid], arrays_by[sid] = meta, arr
with open(os.path.join(CACHE, 'WINDOWS.jsonl'), 'w') as f:
    for r in rows:
        f.write(json.dumps(r) + '\n')

import cl308_common as C  # noqa: E402
C.WINDOWS_SHA = hashlib.sha256(open(os.path.join(CACHE, 'WINDOWS.jsonl'), 'rb').read()).hexdigest()
C.EXPECT['windows'] = len(rows)
C.HOME_FLOOR = 0
C.EXPECT['windows_before'] = len(rows)
kL = sum(k * L for k, L in spec)
C.EXPECT.update(windows=len(spec), sum_kL=kL, n2_actions=sum(1 + k + k * L for k, L in spec), sum_k=sum(k for k, _ in spec),
                sum_L=sum(L for _, L in spec), replaceable=sum(1 for _, L in spec if L), zero_draw_windows=sum(1 for k, L in spec if k * L == 0),
                L_ge_32=sum(1 for _, L in spec if L >= 32), aligned_rows=sum(448 for _, L in spec if L >= 32),
                A=sum(-(-k * L // 128) for k, L in spec), C=sum(-(-(1 + k + k * L) // 128) for k, L in spec))
C.EXPECT['actions_per_seed'] = C.EXPECT['n2_actions'] + C.EXPECT['sum_k']
C.SCORER = r'D:\Codex\2026-10-23\task-5\cl100_f3_scorer'
from cl131 import ledger as L  # noqa: E402
from cl131.common import canonical_json  # noqa: E402
import cl308_gpu as G  # noqa: E402

# formal ledgers via the stub model + cl131 run_window (like CL250 B2, xy30 + order + full_s0)
for seed in C.SEEDS:
    d = os.path.join(LED, 'ledger_%s' % seed)
    os.makedirs(os.path.join(d, 'w'))
    model = G.StubModel(seed)
    idx, idents = [], []
    for r in sorted(rows, key=lambda r: r['superset_index']):
        sid = r['scenario_id']
        meta, arr = metas[sid], arrays_by[sid]
        out, side = L.run_window(model, meta, arr, 128, 'xy30')
        k = meta['n_occ']
        t, p = model.forward(*([np.repeat(arr['s0_obj_trajs'][None], 1, 0), None, None, None, None]))
        out['order_traj'] = np.zeros((k, 6, 30, 2), np.float32)
        out['order_probs'] = np.full((k, 6), 1 / 6, np.float32)
        out['order_top1'] = np.zeros(k, np.int16)
        full = np.zeros((6, 60, 5), np.float32)
        full[:, :30, :2] = out['traj'][0]
        out['full_s0'] = full
        buf = io.BytesIO()
        np.savez(buf, **out)
        open(os.path.join(d, r['npz_file']), 'wb').write(buf.getvalue())
        idx.append(dict(scenario_id=sid, superset_index=r['superset_index'], file=r['npz_file'],
                        sha256=hashlib.sha256(buf.getvalue()).hexdigest(), actions=len(out['traj']) + k))
        idents.append(canonical_json(dict(scenario_id=sid, superset_index=r['superset_index'], slot_ids=meta['slot_ids'],
                                          candidate_ids=meta['cand_ids'], action_ids=L.actions_for(meta),
                                          order_slots=list(range(1, k + 1)))) + '\n')
    hdr = dict(seed=int(seed), store='xy30', gpu=0, device='stub', checkpoint=dict(C.CHECKPOINT[seed], epoch=100,
               checkpoint_complete=100, state='completed_finished', console_counts={}), batch_size=128,
               cache_index_sha256=C.WINDOWS_SHA, tools_sha256=C.TOOLS_SHA, matmul_precision='highest', deterministic=True)
    for name, obj in (('HEADER.json', canonical_json(hdr) + '\n'), ('INDEX.json', canonical_json(idx) + '\n'),
                      ('ACTION_IDENTITIES.jsonl', ''.join(idents))):
        open(os.path.join(d, name), 'w', newline='\n').write(obj)
    C.LEDGER_SHA[seed] = {n: hashlib.sha256(open(os.path.join(d, n), 'rb').read()).hexdigest()
                          for n in ('HEADER.json', 'INDEX.json', 'ACTION_IDENTITIES.jsonl')}

import cl308_cpu as CP  # noqa: E402
import cl308_trace as TR  # noqa: E402
TRACER = TR.start()


def show(name):
    p = os.path.join(T, 'work', 'gates', name)
    r = json.load(open(p))
    print('==', name, 'passed', r.get('passed'), 'failures', r.get('failures'), 'seconds', r.get('seconds'))
    for x in (r.get('fail_samples') or [])[:6]:
        print('   ', x)
    return r


if os.environ.get('NEG') == '1':
    import cl308_forward as F
    import shutil as _sh
    CP.main(['roster'])
    orig_shift, orig_draw, orig_npz = F._shift_block, F.draw_vectors, F.npz_bytes
    def reset(n):
        g = os.path.join(T, 'work', 'gates')
        for x in ('GATE_P.json', 'GATE_T.json', 'GATE_U.json', 'GATE_K.json'):
            if os.path.exists(os.path.join(g, x)):
                os.rename(os.path.join(g, x), os.path.join(g, x + '.' + n))
        if os.path.exists(os.path.join(T, 'work', 'ktest')):
            _sh.rmtree(os.path.join(T, 'work', 'ktest'))
    def neg(name, stage):
        rc = CP.main([stage])
        fl = {}
        for g in (('P', 'T', 'U') if stage == 'ptu' else ('K',)):
            r = json.load(open(os.path.join(T, 'work', 'gates', 'GATE_%s.json' % g)))
            fl[g] = (r['passed'], r['failures'])
        print('NEG', name, 'rc', rc, fl)
        reset(name)
    F._shift_block = lambda b, v, d: (b.astype(np.float64) + d[..., None, :]).astype(b.dtype)
    neg('shift_ignores_mask', 'ptu'); F._shift_block = orig_shift
    def bad_draw(exp, a, w, n, amp):
        d = orig_draw(exp, a, w, n, amp); return d[:, ::-1].copy()
    F.draw_vectors = bad_draw
    neg('swapped_cos_sin', 'ptu'); F.draw_vectors = orig_draw
    def bad_npz(arrays, fields):
        a2 = dict(arrays)
        if len(a2['traj']) > 2:
            a2['traj'] = a2['traj'][[1, 0] + list(range(2, len(a2['traj'])))]
        return orig_npz(a2, fields)
    F.npz_bytes = bad_npz
    neg('transposed_rows_in_writer', 'k'); F.npz_bytes = orig_npz
    sys.exit(0)
print('roster rc', CP.main(['roster']))
show('GATE_ROSTER.json')
print('ptu rc', CP.main(['ptu']))
for g in 'PTU':
    r = show('GATE_%s.json' % g)
print('   counts', {k: v for k, v in r['counts'].items() if 'N1_0' in k or 'N2_0' in k or k == 'windows'})
print('k rc', CP.main(['k']))
r = show('GATE_K.json')
print('   ', {k: v for k, v in r['counts'].items() if 'restart' in k})
print('pseudo rc', CP.main(['pseudo']))
r = show('GATE_PSEUDOTRUTH.json')
print('   fixtures', [(c['name'], c['passed']) for c in r['fixtures']['checks'] if not c['passed']], r['per_seed'])
for seed in C.SEEDS:
    print('r rc', G.main(['r', '--seed', seed, '--stub']))
    rr = json.load(open(os.path.join(T, 'work', 'rehearsal', 'gates', 'GATE_R_%s.json' % seed)))
    print('== R', seed, rr['passed'], rr['max_abs_traj_xy30_m'], rr['top1_diff'], rr['counts'], rr['T1D'])
    print('v rc', G.main(['v', '--seed', seed, '--stub']))
    vv = json.load(open(os.path.join(T, 'work', 'rehearsal', 'gates', 'GATE_V_%s.json' % seed)))
    print('== V', seed, vv['passed'], vv['counts'])
    for m, i in C.PARTITIONS:
        rc = G.main(['pos', '--seed', seed, '--method', m, '--a', str(i), '--stub'])
        assert rc == 0, (seed, m, i, rc)
    print('seal rc', G.main(['seal', '--seed', seed, '--stub']))
    ss = json.load(open(os.path.join(T, 'work', 'rehearsal', 'gates', 'SEED_SEAL_%s.json' % seed)))
    print('== SEAL', seed, ss['passed'], ss['files'], ss['fail_samples'][:4])
    print('accept rc', G.main(['accept', '--seed', seed, '--stub']))
    aa = json.load(open(os.path.join(T, 'work', 'rehearsal', 'gates', 'ACCEPT_%s.json' % seed)))
    print('== ACCEPT', seed, aa['passed'], aa['fail_samples'][:4], aa['partitions'].get('N1|0'), aa['partitions'].get('N2|0'))

# non-stub seal / accept / pin paths on the rehearsal products, the R investigation, then line coverage
g, rg = os.path.join(T, 'work', 'gates'), os.path.join(T, 'work', 'rehearsal', 'gates')
for seed in C.SEEDS:
    for n in ('GATE_R_%s.json' % seed, 'GATE_V_%s.json' % seed):
        shutil.copy(os.path.join(rg, n), os.path.join(g, n))
shutil.copytree(os.path.join(T, 'work', 'rehearsal', 'data'), os.path.join(T, 'work', 'data'))
print('pin rc', G.main(['pin']), 'pincheck rc', G.main(['pincheck']))
pin = json.load(open(os.path.join(g, 'CODE_PIN.json')))
import cl308_forward as F
for seed in C.SEEDS:            # rewrite headers / launches to carry the pin, as a real positive launch would
    for m, i in C.PARTITIONS:
        d = C.partition_dir(seed, m, i)
        h = json.load(open(os.path.join(d, 'HEADER.json')))
        h['producer'] = {'pin_sha256': 'x', 'producer_files': pin['producer_files'], 'tools_sha256': pin['tools_sha256']}
        NL = chr(10)
        open(os.path.join(d, 'HEADER.json'), 'w', newline=NL).write(json.dumps(h, indent=1, sort_keys=True) + NL)
        ls = [json.loads(x) for x in open(os.path.join(d, 'LAUNCHES.jsonl'))]
        for x in ls:
            x['pin'] = {'producer_files': pin['producer_files']}
        open(os.path.join(d, 'LAUNCHES.jsonl'), 'w', newline=NL).write(''.join(json.dumps(x) + NL for x in ls))
    print('real seal rc', G.main(['seal', '--seed', seed]), 'real accept rc', G.main(['accept', '--seed', seed]))
    print('   ', json.load(open(os.path.join(g, 'SEED_SEAL_%s.json' % seed)))['passed'],
          json.load(open(os.path.join(g, 'ACCEPT_%s.json' % seed)))['passed'])
G.CTX['stub'] = True
ro = C.Roster()
inv = G.investigate(ro, C.SEEDS[0], G.StubModel(C.SEEDS[0]), G.formal_index(C.SEEDS[0]), ro.lexical[:2])
print('investigate', inv['explained'], inv['windows'][0])
TRACER.dump(os.path.join(HERE, 'coverage_local.json'))
cov = json.load(open(os.path.join(HERE, 'coverage_local.json')))
for f, v in cov.items():
    print('COV', f, 'exec', len(v['executed']), 'of', v['n_exec'], 'not', v['not_executed'])
