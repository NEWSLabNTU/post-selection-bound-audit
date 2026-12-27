"""PC stand-in of the 118 folder for run_cause07.py.  CPU, invented inputs and weights, no server, no research data.
usage: toy_site.py ROOT make            build prod_r1 (job, inputs, stored ledger of 2,915 invented windows)
       toy_site.py ROOT STEP CASE       copy the package to ROOT/CASE/prod_r1/diag_64k7_s07_a01 (first step) and run STEP there
Real code in the loop: run_cause07, cause07, the 07 ledger program, compare_ledgers, the 06 tools, entry_tp, mtr_adapter_tp.Adapter, editor,
trial_eval.mtr_predictions, motion_utils.batch_nms, and from MTR.py (9860bcbb) the three decoder methods named in REAL.
Invented: layers and weights, attention and nearest-neighbour kernels, inputs, card reading, model identity, and the rounding fault itself."""
import ast
import hashlib
import io
import json
import shutil
import sys
import types
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
EX = HERE.parents[1]
PC = EX / 'cl1330_nuplan_pc_20261222'
OLD = EX / 'eval_4090_production_20261212' / 'tools'
TREE = EX / 'label_free_throughput_20261206' / 'nuplan' / 'rehearsal_4' / 'tree'
MTR = T5 / 'cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr'
REAL = ('apply_dynamic_map_collection', 'apply_transformer_decoder', 'generate_final_prediction')
D = 16
FLAGS = {'deterministic_algorithms': False, 'cudnn_deterministic': False, 'cudnn_benchmark': False, 'matmul_precision': 'highest', 'device_name': 'NVIDIA GeForce RTX 4090', 'mode': 'real'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def source(name, want):
    b = (MTR / name).read_bytes().replace(b'\r\n', b'\n')
    assert sha(b) == want, name
    return b.decode('utf-8')


def real_methods():
    tree = ast.parse(source('MTR.py', '9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b'))
    cls = next(c for c in tree.body if isinstance(c, ast.ClassDef) and any(isinstance(f, ast.FunctionDef) and f.name == REAL[1] for f in c.body))
    nms = types.ModuleType('toy_motion_utils')
    exec(compile(source('motion_utils.py', 'ffbe20ea9751ad09902b8073314dd8f669255d87625f7bd00f9dfd8cf6bd6a3d'), 'motion_utils.py', 'exec'), nms.__dict__)
    space = dict(torch=torch, F=F, motion_utils=nms)
    for f in cls.body:
        if isinstance(f, ast.FunctionDef) and f.name in REAL:
            exec(compile(ast.Module([f], []), 'MTR.py', 'exec'), space)
    return {k: space[k] for k in REAL}, nms


def fake_ops():
    """The site's kernels stand-ins: same sums as the 06 replacement functions, other loop order."""
    names = ['unitraj', 'unitraj.models', 'unitraj.models.mtr', 'unitraj.models.mtr.ops', 'unitraj.models.mtr.ops.knn', 'unitraj.models.mtr.ops.attention']
    for n in names + ['unitraj.models.mtr.ops.knn.knn_utils', 'unitraj.models.mtr.ops.attention.attention_utils', 'unitraj.models.mtr.ops.attention.attention_utils_v2']:
        sys.modules[n] = types.ModuleType(n)
    knn = sys.modules['unitraj.models.mtr.ops.knn.knn_utils']

    def knn_batch(xyz, q, *rest):
        assert xyz.dtype == q.dtype == torch.float32, 'the kernel takes single precision only'
        return torch.cdist(q, xyz).argmin(-1)
    knn.knn_batch_mlogk = knn_batch

    def weight(qcnt, kcnt, pair_batch, pair, query, key):
        assert query.dtype == torch.float32, 'the kernel takes single precision only'
        start = kcnt.long().cumsum(0) - kcnt.long()
        rows = start[pair_batch.long()][:, None] + pair.long().clamp(min=0)
        return torch.einsum('qhd,qkhd->qkh', query, key[rows]) * (pair >= 0)[..., None]

    def value(qcnt, kcnt, pair_batch, pair, w, v):
        assert v.dtype == torch.float32, 'the kernel takes single precision only'
        start = kcnt.long().cumsum(0) - kcnt.long()
        rows = start[pair_batch.long()][:, None] + pair.long().clamp(min=0)
        return torch.einsum('qkh,qkhd->qhd', w * (pair >= 0)[..., None], v[rows])
    for n in ('attention_utils', 'attention_utils_v2'):
        m = sys.modules['unitraj.models.mtr.ops.attention.' + n]
        m.attention_weight_computation, m.attention_value_computation = weight, value


class Reg(torch.nn.Module):
    def __init__(self, dec, layer):
        super().__init__()
        self.dec, self.layer, self.line = [dec], layer, torch.nn.Linear(D, 300)

    def forward(self, x):
        dec = self.dec[0]
        y = self.line(x).view(-1, 64, 60, 5) * 0.05
        y = torch.cat([y[..., :2] + dec.intention_points[1].to(y.dtype)[None, :, None], y[..., 2:]], -1)
        # the invented rounding fault: batches only, single precision only; the cases change where it shows
        site_kernel = sys.modules['unitraj.models.mtr.ops.attention.attention_utils'].attention_weight_computation.__name__ == 'weight'
        eps = dec.fault if y.shape[0] > 1 and (y.dtype == torch.float32 or dec.case == 'leak') else 0.0
        if y.dtype == torch.float32 and not site_kernel and (dec.case == 'kernel' or (dec.case == 'partial' and eps < 0.001)):
            eps = 0.0                                                  # the fault sits in the site's attention kernel, for all or for ten of the windows
        if dec.case == 'residual' and y.dtype == torch.float64 and y.shape[0] > 1 and dec.fault:
            eps = 0.00005                                              # double precision keeps 0.05 mm
        if eps:
            y[:, 13, 4, 0] += eps
            if eps > 0.001 and self.layer == 2:
                y[:, 13, :, 0] += 60.0                                                                          # moves the next layer's map selection of query 13
        return y.flatten(1).view(len(x), 300)


class Decoder(torch.nn.Module):
    stop_at = 0
    num_future_frames, num_decoder_layers, num_motion_modes, use_place_holder = 60, 6, 6, False

    def __init__(self, case):
        super().__init__()
        self.case, self.fault, self.forward_ret_dict = case, 0.0, {}
        self.model_cfg = types.SimpleNamespace(CENTER_OFFSET_OF_MAP=[30.0, 0], NUM_WAYPOINT_MAP_POLYLINES=4, NUM_BASE_MAP_POLYLINES=4, NMS_DIST_THRESH=2.5)
        g = torch.stack(torch.meshgrid(torch.arange(8.0), torch.arange(8.0), indexing='ij'), -1).view(-1, 2)
        self.intention_points = {1: g * torch.tensor([9.0, 7.0]) - 20}
        self.obj_decoder_layers = self.map_decoder_layers = self.map_query_content_mlps = [None] * 6
        self.map_query_embed_mlps = None
        self.query_feature_fusion_layers = torch.nn.ModuleList(torch.nn.Sequential(torch.nn.Linear(3 * D, D), torch.nn.Tanh()) for _ in range(6))
        self.motion_cls_heads = torch.nn.ModuleList(torch.nn.Linear(D, 1) for _ in range(6))
        self.motion_reg_heads = torch.nn.ModuleList(Reg(self, j) for j in range(6))
        self.motion_vel_heads = torch.nn.ModuleList(torch.nn.Linear(D, 120) for _ in range(6))
        self.embed = torch.nn.Linear(2, D)
        self.obj_in, self.map_in = torch.nn.Linear(38, D), torch.nn.Linear(3, D)

    def get_motion_query(self, kinds):
        p = torch.stack([self.intention_points[int(k)] for k in kinds]).permute(1, 0, 2)
        return self.embed(p / 50), p

    def apply_cross_attention(self, kv_feature, kv_mask, kv_pos, query_content, query_embed, attention_layer, dynamic_query_center, layer_idx, use_local_attn=False,
                              query_index_pair=None, query_content_pre_mlp=None, query_embed_pre_mlp=None):
        nq, b, d = query_content.shape
        if not use_local_attn:
            return (query_embed + (kv_feature * kv_mask[..., None]).mean(1)[None])
        ops = sys.modules['unitraj.models.mtr.ops.attention.attention_utils' + ('_v2' if layer_idx % 2 else '')]
        q = (query_content + query_embed).permute(1, 0, 2).reshape(b * nq, 1, d)
        kv = kv_feature.reshape(-1, 1, d)
        cnt, pair = torch.full((b,), kv_feature.shape[1]), query_index_pair.view(b * nq, -1)
        where = torch.arange(b).repeat_interleave(nq)
        w = ops.attention_weight_computation(torch.full((b,), nq), cnt, where, pair, q, kv).masked_fill((pair < 0)[..., None], -1e9).softmax(1)
        return ops.attention_value_computation(torch.full((b,), nq), cnt, where, pair, w, kv).view(b, nq, d).permute(1, 0, 2)

    def forward(self, batch):
        x = batch['input_dict']
        self.count = getattr(self, 'count', 0) + 1
        if self.case == 'oom' and self.stop_at == self.count:
            raise torch.cuda.OutOfMemoryError('toy card is full')
        self.fault = float(x['obj_trajs'][0, 0, -1, 37])
        feats = self.obj_in(x['obj_trajs'][:, :, -1] * 0.01)
        centre = x['map_polylines_center']
        sys.modules['unitraj.models.mtr.ops.knn.knn_utils'].knn_batch_mlogk(centre[0], centre[0])
        pred = self.apply_transformer_decoder(feats[:, 0], x['center_objects_type'], feats, x['obj_trajs_mask'].any(-1), x['obj_trajs_last_pos'],
                                              self.map_in(centre * 0.02), x['map_polylines_mask'].any(-1), centre)
        self.forward_ret_dict['pred_list'] = pred
        s, t = self.generate_final_prediction(pred, batch)
        return dict(batch, pred_scores=s, pred_trajs=t)


class Model(torch.nn.Module):
    def __init__(self, case):
        super().__init__()
        self.context_encoder, self.motion_decoder = torch.nn.Identity(), Decoder(case)


def adapter(E, K, case):
    methods, nms = real_methods()
    for k, f in methods.items():
        setattr(Decoder, k, f)
    fake_ops()
    torch.manual_seed(99 if case == 'weights' else 7)
    model = Model(case)
    import mtr_adapter_tp
    sys.path.insert(0, str(TREE / 'cl722_mtr_trial_dispatch'))
    from trial_eval import mtr_predictions
    identity = dict(K.MODEL, mode='real', device='cuda:0', torch='toy', matmul_precision='highest', prediction_entry='x', entry_sha256='x', mtr_source_sha256='x', nms_source_sha256='x',
                    checkpoint_global_step=1, container={'strict_load': {'missing': [], 'unexpected': []}}, config_sha256='x', intention_points_sha256='x', float32_matmul_precision='highest',
                    precision='32', entry_code_sha256={}, required_process_env={}, checkpoint_hash_seconds=0.5, checkpoint='x')
    if case == 'identity':
        identity['config_sha256'] = 'y'
    return mtr_adapter_tp.Adapter(model, nms, mtr_predictions, identity, 'cpu')


def load(root, folder):
    for p in (TREE / 'label_free_entry/throughput', root / 'prod_r1/tools', folder):
        sys.path.insert(0, str(p))
    torch.set_num_threads(1)


def window(i, eps):
    """n_actions 1, 3, 32, 63 or 156 (first batch 128)."""
    nv, nc = ((32, 4), (32, 1), (3, 0), (32, 0))[i % 4] if i < 11 or i % 5 else (1, 0)
    r = np.random.default_rng(i)
    a = {}
    for prefix, count in (('s0_', 32), ('cand_', nc)):
        x = r.normal(size=(count, 21, 38)).astype(np.float32) * 10
        m = np.ones((count, 21), dtype=bool)
        if prefix == 's0_':
            x[nv:], m[nv:] = 0, False
            x[0, -1, 37] = eps
        a.update({prefix + 'obj_trajs': x, prefix + 'obj_trajs_mask': m, prefix + 'obj_trajs_pos': x[..., :3].copy(), prefix + 'obj_trajs_last_pos': x[:, -1, :3].copy()})
    a.update(w_map_polylines=np.zeros((12, 20, 29), dtype=np.float32), w_map_polylines_mask=np.ones((12, 20), dtype=bool), w_map_polylines_center=(r.uniform(-30, 80, (12, 3))).astype(np.float32),
             w_track_index_to_predict=np.array(0, dtype=np.int64), w_center_objects_world=np.zeros(10, dtype=np.float32), w_map_center=np.zeros(3, dtype=np.float32))
    ids = ['toy%d-%d' % (i, s) for s in range(nv)]
    return a, nv, nc, dict(window_id='toy-window-%04d' % i, target_id=ids[0], slot_ids=ids + [None] * (32 - nv), cand_ids=['toy%d-c%d' % (i, c) for c in range(nc)], center_objects_type=1, dataset_name='nuplan')


def make(root):
    P = root / 'prod_r1'
    (P / 'tools').mkdir(parents=True)
    for f in ('ledger_4090_r2.py', 'compare_ledgers.py'):
        shutil.copy(OLD / f, P / 'tools' / f)
    shutil.copy(PC / 'resource07/ledger_4090_s07_pc.py', P / 'tools')
    load(root, PC / 'k7_cause_impl_pc01')
    import cause07 as K
    import entry_tp as E
    import ledger_4090_s07_pc as L
    ad = adapter(E, K, 'plain')
    out, inputs = root / 'ledger', root / 'inputs'
    (out / 'w').mkdir(parents=True)
    fixed = {k * 2915 // 60 for k in range(60)}
    rows, wins = [], []
    base = None
    for i in range(2915):
        eps = 0.002 if i == 0 else 0.0003 if i < 11 else 0.0
        a, nv, nc, meta = window(i, eps)
        meta['frame'] = E.FRAME
        if i in fixed or i < 11:
            d = inputs / meta['window_id']
            d.mkdir(parents=True)
            np.savez(d / 'history.npz', **a)
            h = sha((d / 'history.npz').read_bytes())
            m = json.dumps({'version': 'mtr-history-membership-1', 'producer': 'toy', 'windows': [{'file': 'history.npz', 'sha256': h, 'meta': meta}]}).encode()
            (d / 'INPUT.json').write_bytes(m)
            data, side = L.originals_window(E, ad, meta, a)
            data = {k: v[[0, 1, 1]] for k, v in data.items()}                                                   # on the site first and last in batch are equal (LOC_K7_02)
            base = base or {k: v.copy() for k, v in data.items()}
        else:
            h, m = sha(b'h%d' % i), b'none'
            n = min(128, 1 + (nv - 1) * (1 + nc))
            data = {k: np.repeat(v[:1], 3, 0) for k, v in base.items()}
            side = dict(meta, n_actions=3, packings=['alone', 'first of %d' % n, 'last of %d' % n], tensor_sha256=[sha(b't%d' % i)] * 3)
        side.update(input_sha256=h, seed=20261007, packing='formal', batch_size=128, strict=False, checkpoint_sha256=K.MODEL['checkpoint_sha256'])
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=np.uint8), **data)
        name = 'w/' + E.shard_key(meta['window_id']) + '.npz'
        (out / name).write_bytes(buf.getvalue())
        rows.append({'window_id': meta['window_id'], 'file': name, 'sha256': sha(buf.getvalue()), 'n_actions': 3})
        wins.append(dict(index=i, window_id=meta['window_id'], input_sha256=sha(m), history_sha256=h, n_slots=nv, n_candidates=nc, all_equal=True))
    lst = ''.join(json.dumps(w) + '\n' for w in wins).encode()
    (root / 'WINDOWS.jsonl').write_bytes(lst)
    job = json.loads((PC / 's07/prod_r1/jobs/checks_gpu1_s07/gpu1_originals_s07.json').read_bytes())
    job.update(out=str(out), inputs_root=str(inputs), windows_jsonl=str(root / 'WINDOWS.jsonl'), windows_jsonl_sha256=sha(lst), r4_dir=str(TREE / 'label_free_entry/throughput'), tools_dir=str(P / 'tools'))
    J = P / 'jobs/checks_gpu1_s07'
    J.mkdir(parents=True)
    raw = json.dumps(job).encode()
    (J / 'gpu1_originals_s07.json').write_bytes(raw)
    lines = ''.join(json.dumps(r, sort_keys=True, separators=(',', ':')) + '\n' for r in rows).encode()
    (out / 'LEDGER.jsonl').write_bytes(lines)
    ident = {k: v for k, v in ad.identity.items() if k != 'checkpoint_hash_seconds'}
    head = json.dumps(dict(window_order=[r['window_id'] for r in rows], ledger_jsonl_sha256=sha(lines), job_sha256=sha(raw), model=ident, flags=FLAGS)).encode()
    (out / 'HEADER.json').write_bytes(head)
    (root / 'TOY.json').write_text(json.dumps(dict(job=sha(raw), header=sha(head), ledger=sha(lines))))
    print('MADE', len(rows), 'windows,', len(list(inputs.iterdir())), 'with inputs')


def step(root, stage, case):
    """Attempt number as run.sh gives it: the first one without a start file."""
    folder = 'plain' if case == 'again' else case             # 'again' is a second start of the plain case
    P = root / folder / 'prod_r1'
    here = P / 'diag_64k7_s07_a01'
    if not here.exists():
        shutil.copytree(root / 'prod_r1', P)
        here.mkdir()
        shutil.copy(PC / 'k7_cause_impl_pc01/cause07.py', here)
        shutil.copy(HERE.parent / 'tools/run_cause07.py', here)
        for f in ('diag_float64_r3.py', 'diag_map_selection_r2.py', 'judge_float64_r2.py'):
            shutil.copy(OLD / f, here)
    load(root / folder, here)
    import run_cause07 as R
    toy = json.loads((root / 'TOY.json').read_text())
    attempt = 1 + len(list(here.glob(stage + '.*.start')))
    if case == 'header':
        toy['header'] = '0' * 64
    R.HEADER_SHA, R.LEDGER_SHA = toy['header'], toy['ledger']
    R.STACK = [sys.version.split()[0], torch.__version__, torch.version.cuda, torch.backends.cudnn.version()]
    R.WAIT_S, R.WAIT_TRIES = 0, 3
    fraction = []
    for n, f in dict(set_per_process_memory_fraction=fraction.append, get_device_properties=lambda i: types.SimpleNamespace(total_memory=24564 * 2 ** 20), reset_peak_memory_stats=lambda: None,
                     max_memory_allocated=lambda: 0, max_memory_reserved=lambda: 0).items():
        setattr(torch.cuda, n, f)
    inner = R.modules

    def modules():
        M = inner()
        M.K.JOB = toy['job']
        reads = []

        def card(job, need_mib):
            reads.append(1)
            if case == 'clock' and len(reads) == 1:
                raise R.subprocess.TimeoutExpired('nvidia-smi', 30)
            if case == 'unread':
                return False, 'unavailable GPU reading'
            free = 14335 if case == 'memory' or (case == 'wait' and len(reads) < 3) else 14336
            return free >= need_mib, dict(uuid=M.K.GPU, free_mib=free, incremental_mib=need_mib)
        M.L.card_free = card

        def build(E, job):
            stopped = case == 'oom' and attempt == 1                # main stops in its second pass, control in its only one
            a = adapter(E, M.K, 'weights' if stopped and stage == 'main' else case)      # other weights: the left-over pass must not be read later
            if stopped:
                a.model.motion_decoder.case, a.model.motion_decoder.stop_at = case, dict(main=200, control=40)[stage]
            return a, dict(FLAGS, cudnn_deterministic=True) if case == 'flags' else dict(FLAGS)
        M.L.build_adapter = build
        shard, load_job = M.C.shard, M.L.load_job
        if case in ('lostshard', 'badshard') or (case == 'oom' and stage == 'report' and attempt == 1):       # one shard of the lab drive cannot be read, or differs
            def broken(d, r):
                n = broken.n = getattr(broken, 'n', 0) + 1
                return shard(d, r if n != 5 else dict(r, sha256='0' * 64) if case == 'badshard' else dict(r, file=r['file'].replace('w/', 'gone/')))
            M.C.shard = broken
        if case == 'lostinput':
            M.L.load_job = lambda *a: dict(load_job(*a), inputs_root=str(root / 'gone'))
        if case == 'nohook':
            M.K.formula32 = lambda *a: None                     # the control forgets to put the replacement functions in
        if case == 'order':
            base = R.recorder

            def recorder(S, K):
                cls = base(S, K)

                class Reversed(cls):
                    def __call__(self, **kw):
                        if len(self.used) == 3:
                            kw['pred_waypoints'] = kw['pred_waypoints'].flip(1)
                        return super().__call__(**kw)
                return Reversed
            R.recorder = recorder
        return M
    R.modules = modules
    rc = R.main([stage, str(attempt)])
    if fraction:
        print('memory share', round(fraction[0] * 24564))
    print('STEP', case, stage, 'attempt', attempt, 'rc', rc)
    return rc


if __name__ == '__main__':
    ROOT = Path(sys.argv[1]).resolve()
    if sys.argv[2] == 'make':
        ROOT.mkdir(parents=True, exist_ok=False)
        make(ROOT)
    else:
        sys.exit(step(ROOT, sys.argv[2], sys.argv[3]))
