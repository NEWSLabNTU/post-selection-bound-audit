set -eu
cd /home/thsxw/mtr_formal_241/throughput06_20261206
set -o noclobber
cat > code/derived/womd_throughput_gpu0.py <<'CL829_GPU0_PAYLOAD_0_EOF'
"""CL829 WOMD label-free ledger throughput entry, derived from C04 entry.py and C05 mtr_adapter.py.

Modes
  real          GPU. Seed-06 model rebuilt through the training route: the driver's bound run config, the run's
                own run_record values, the bound UniTraj tree (bind_route verifies all bound source digests),
                train_entry.resolve_model_config, mtr_runtime build_model (attention v2), strict state_dict load,
                the training's determinism mode and float32 matmul precision. Checkpoint: the native run's
                run_end_record (finished, 40 of 40), lineage main chain 1..40 (same rule as
                run_three_seeds_nas.complete_chain), NAS replica + tensor-digest receipts present for every chain
                row, epoch-40 file SHA equal to its lineage row, per-tensor digests recomputed and equal to the
                receipt. Then S4(b) future-field check, warmup, and five timed segments.
  synthetic     CPU dry check. C05 SyntheticMTR stand-in with the bound motion_utils; same input loading,
                editing, noise construction, output writing and budget logic on the real built inputs.
  format-check  CPU dry check. Route model build + strict load of one completed checkpoint of the running
                attempt (lineage prefix, no terminal record required), tensor digests vs its receipt. No forward.

Segments (fixed order): formal (consecutive 128-action groups within each window, real tail), certificate
(one action per input), noise n1, n1b, n2. Per window, inside the segment wall clock: read + digest +
validate the input shard, edit, forward, write the output shard. No new batch after --stop-new-at seconds
from process start; an interrupted window is not saved and its forwarded rows are reported separately.
Writes only into --out (must not exist). Inputs carry no future fields; the decoder gets synthetic
placeholders (C05); no label, score table or converted scene is read.
"""
import time

T0 = time.monotonic()
import argparse  # noqa: E402
import hashlib  # noqa: E402
import importlib  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
from datetime import datetime, timezone  # noqa: E402
from pathlib import Path  # noqa: E402

T0_UTC = datetime.now(timezone.utc).isoformat()
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WORK = CODE / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
for _p in (CODE / 'cl722_mtr_trial_dispatch', WORK, CODE / 'cl131_post_seed2_tools/tools'):
    sys.path.insert(0, str(_p))

import numpy as np  # noqa: E402
import torch  # noqa: E402

import editor  # noqa: E402  (C04 editor, unchanged copy)
import entry  # noqa: E402  (C04 entry, unchanged copy)
import mtr_adapter  # noqa: E402  (C05 adapter, unchanged copy)
from trial_eval import mtr_predictions  # noqa: E402
from cl131.common import (AGENT_FIELDS, A_DEL, A_REP, A_S0, atomic_write_bytes, atomic_write_json,  # noqa: E402
                          canonical_json, sha256_file, sha256_json, shard_key)

SEED = 20261006
RUN_IDENTITY = 'cl829-mtr-womd-s20261006-a0016'
REGISTERED_IDENTITY = 'cl829-mtr-womd-s20261006'
REAL_EPOCH = 40
REAL_BUDGET = 2700.0
REAL_STOP_NEW = 2400.0
SEGMENT_ORDER = ('formal', 'certificate', 'n1', 'n1b', 'n2')
REAL_SEGMENTS = {'formal': 480.0, 'certificate': 480.0, 'n1': 160.0, 'n1b': 160.0, 'n2': 160.0}
# cl275 noise registration (C06) as carried by signature v2 section 8.6.3 (C02): translate one object by adding one
# vector to obj_trajs[..., 0:2] and obj_trajs_pos[..., 0:2] on its valid frames and to obj_trajs_last_pos[0:2];
# stream Generator(PCG64(SeedSequence([20261117, exp, amp_idx, window_idx]))), angles 2*pi*random() in order.
NOISE_SEED = 20261117
NOISE_EXP = {'n1': 1, 'n2': 2, 'n1b': 3}
N1_AMPLITUDES = (0.1, 0.3, 1.0, 3.0)
N2_EPSILONS = (0.01, 0.1)
K = 31
FUTURE_KEYS = ('center_gt_trajs', 'center_gt_trajs_mask', 'center_gt_final_valid_idx',
               'obj_trajs_future_state', 'obj_trajs_future_mask')
MODEL_VALUE_KEYS = ('unitraj_root', 'bound_source_sha256', 'upstream_config_yaml', 'method_yaml', 'entry_code_sha256',
                    'seed', 'run_identity', 'deterministic', 'benchmark', 'float32_matmul_precision', 'precision',
                    'required_process_env')


class Refused(RuntimeError):
    pass


def now():
    return time.monotonic() - T0


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def bitwise_equal(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()


class Budget:
    def __init__(self, total, stop_new_at):
        self.total, self.stop_new_at = total, stop_new_at
        self.stopped_at = None

    def stop(self):
        if now() >= self.stop_new_at:
            if self.stopped_at is None:
                self.stopped_at = now()
            return True
        return False


# ---------------------------------------------------------------- run config, checkpoint, model

def load_run_config(path, sha):
    raw = Path(path).read_bytes()
    if sha_bytes(raw) != sha:
        raise Refused('run config SHA differs: %s' % path)
    document = json.loads(raw)
    fields = document['fields']
    if not all(isinstance(v, dict) and set(v) == {'value'} for v in fields.values()):
        raise Refused('run config fields are not all {"value": ...}')
    values = {k: v['value'] for k, v in fields.items()}
    values['mtr'] = document['mtr']
    if values['run_identity'] != RUN_IDENTITY or values['seed'] != SEED or document['mtr']['registered_identity'] != REGISTERED_IDENTITY:
        raise Refused('run config is not the seed-06 a0016 attempt')
    return document, values, raw


def import_entry_package(entry_dir, values):
    entry_dir = Path(entry_dir)
    observed = {}
    for name, digest in sorted(values['entry_code_sha256'].items()):
        got = sha256_file(str(entry_dir / name))
        if got != digest:
            raise Refused('training entry module %s differs from the run config binding' % name)
        observed[name] = got
    sys.path.insert(0, str(entry_dir))
    modules = {name: importlib.import_module(name) for name in ('train_entry', 'mtr_runtime', 'lineage_check', 'entry_determinism')}
    for name, module in modules.items():
        if Path(module.__file__).resolve() != (entry_dir / (name + '.py')).resolve():
            raise Refused('%s was imported from %s, not the bound entry directory' % (name, module.__file__))
    return modules, observed


def native_run(values):
    output = Path(values['output_dir'])
    runs = sorted((output / 'runs').iterdir())
    if len(runs) != 1:
        raise Refused('expected the single native run of this attempt')
    return output, runs[0]


def resolve_checkpoint(mods, document, values, epoch, require_terminal):
    """Same chain rule as run_three_seeds_nas.complete_chain; the selected row is the requested epoch."""
    lc = mods['lineage_check']
    output, run_dir = native_run(values)
    record = {'output_dir': str(output), 'run_dir': str(run_dir)}
    end = None
    if require_terminal:
        end_raw = (run_dir / 'run_end_record.json').read_bytes()
        end = json.loads(end_raw)
        if not (end['terminal_state'] == 'finished' and end['target_epochs'] == 40 and end['completed_epochs'] == 40
                and end['run_identity'] == values['run_identity']):
            raise Refused('native terminal is not the complete released seed')
        record.update(run_end_record_sha256=sha_bytes(end_raw), terminal_state=end['terminal_state'],
                      completed_epochs=end['completed_epochs'], last_complete_checkpoint=end['last_complete_checkpoint'])
    parents = values['parent_roots'] if isinstance(values['parent_roots'], list) else []
    lineage = output / 'RUN_LINEAGE.jsonl'
    lineage_sha = sha256_file(str(lineage))
    view = lc.load_bound_roots(parents + [{'root_id': values['run_identity'], 'path': str(output), 'lineage_sha256': lineage_sha}])
    if require_terminal:
        leaf = end['last_complete_checkpoint']['checkpoint_sha256']
    else:
        own = [r for r in lc.checkpoints(view['rows']) if r['_root_id'] == values['run_identity']]
        if not own:
            raise Refused('the running attempt has no completed checkpoint yet')
        leaf = own[-1]['checkpoint_sha256']
    chain = lc.main_chain(view['rows'], leaf)
    problems = view['problems'] + lc.check_structure(view['rows']) + lc.check_running_prefix(chain)
    epochs = [r['epoch'] for r in chain]
    if problems or (require_terminal and epochs != list(range(1, 41))):
        raise Refused('native publication chain is incomplete: %r epochs %r' % (problems, epochs))
    archive = Path(document['mtr']['replica']['path'])
    if epoch == 0 and not require_terminal:  # format check: latest own completed epoch whose NAS receipt exists
        own = [r for r in chain if r['_root_id'] == values['run_identity']
               and Path(str(archive / (Path(r['checkpoint_path']).name + '.replica')) + '.tensor_digests.json').is_file()]
        if not own:
            raise Refused('no completed checkpoint of the running attempt has its NAS receipt yet')
        epoch = own[-1]['epoch']
    rows = [r for r in chain if r['epoch'] == epoch]
    if len(rows) != 1:
        raise Refused('epoch %d is not exactly once on the chain %r' % (epoch, epochs))
    row = rows[0]
    if require_terminal and (row['checkpoint_sha256'] != leaf or end['last_complete_checkpoint']['epoch'] != epoch):
        raise Refused('the epoch-%d chain row is not the run_end_record last complete checkpoint' % epoch)
    check_rows = chain if require_terminal else [row]
    for r in check_rows:
        replica = archive / (Path(r['checkpoint_path']).name + '.replica')
        if not replica.is_file() or not Path(str(replica) + '.tensor_digests.json').is_file():
            raise Refused('NAS replica or native readback receipt is absent: %s' % replica)
    path = row['checkpoint_path']
    file_sha = sha256_file(path)
    if file_sha != row['checkpoint_sha256']:
        raise Refused('checkpoint file SHA differs from its lineage row')
    replica = archive / (Path(path).name + '.replica')
    local_raw = Path(path + '.tensor_digests.json').read_bytes()
    nas_raw = Path(str(replica) + '.tensor_digests.json').read_bytes()
    receipt = json.loads(local_raw)
    if local_raw != nas_raw or receipt['checkpoint'] != path or receipt['replica'] != str(replica) \
            or receipt['identity'] != REGISTERED_IDENTITY:
        raise Refused('tensor digest receipts differ between local and NAS, or name another checkpoint')
    if replica.stat().st_size != Path(path).stat().st_size:
        raise Refused('NAS replica size differs from the checkpoint')
    record.update(lineage_sha256=lineage_sha, chain_epochs=epochs, epoch=epoch, checkpoint_path=path,
                  checkpoint_sha256=file_sha, lineage_line=row['_line'], lineage_root=row['_root_id'],
                  nas_replica=str(replica), nas_replica_size=replica.stat().st_size,
                  tensor_receipt_sha256=sha_bytes(local_raw), nas_receipts_checked=len(check_rows),
                  nas_replica_full_sha='not recomputed here (sshfs read of the whole file); receipt written after the '
                                       'publisher full-file and per-tensor readback')
    return record, receipt


def check_run_record(run_dir, values, config_sha):
    raw = (Path(run_dir) / 'run_record.json').read_bytes()
    rec = json.loads(raw)
    if rec['config_file_sha256'] != config_sha or rec['run_identity'] != RUN_IDENTITY or rec['seed'] != SEED:
        raise Refused('native run_record names another config, identity or seed')
    differing = [k for k in MODEL_VALUE_KEYS if canonical_json(rec['values'].get(k)) != canonical_json(values[k])]
    if 'mtr' in rec['values'] and canonical_json(rec['values']['mtr'].get('anchors')) != canonical_json(values['mtr']['anchors']):
        differing.append('mtr.anchors')
    if differing:
        raise Refused('run_record values differ from the bound run config for %r' % differing)
    return {'run_record_sha256': sha_bytes(raw), 'model_value_keys_equal': list(MODEL_VALUE_KEYS)}


def build_route_model(mods, values, checkpoint_path, receipt):
    te, mr, det = mods['train_entry'], mods['mtr_runtime'], mods['entry_determinism']
    rt = te.Runtime()
    rt.np, rt.torch = np, torch
    rt.OmegaConf = importlib.import_module('omegaconf').OmegaConf
    det.apply_mode(torch, values['deterministic'], values['benchmark'])
    torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    if values['precision'] != '32-true':
        raise Refused('training precision is not 32-true')
    route_record, _dataset, build_model = mr.bind_route(values, te.install_route_packages, te.check_route_modules)
    cfg = te.resolve_model_config(rt, values)
    model = build_model(cfg)
    state = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
    components = mr.component_digests(state, torch, np)
    if mr.canonical(components) != mr.canonical(receipt['components']):
        raise Refused('recomputed per-tensor digests differ from the publication receipt')
    model.load_state_dict(state['state_dict'], strict=True)
    dtypes = sorted({str(p.dtype) for p in model.parameters()})
    if dtypes != ['torch.float32']:
        raise Refused('model parameters are not all float32: %r' % dtypes)
    det.assert_mode(torch, values['deterministic'], values['benchmark'])
    module = importlib.import_module('unitraj.models.mtr.MTR')
    root = Path(values['unitraj_root'])
    info = {'route_loaded_modules': len(route_record['loaded']), 'bound_sources': len(route_record['chain']),
            'mtr_source_sha256': sha256_file(module.__file__), 'nms_source_sha256': sha256_file(module.motion_utils.__file__),
            'mtr_source_rel': str(Path(module.__file__).resolve().relative_to(root.resolve())),
            'anchors': dict(values['mtr']['anchors']), 'intention_points_file': str(cfg.MOTION_DECODER.INTENTION_POINTS_FILE),
            'state_epoch_field': state.get('epoch'), 'state_global_step': state.get('global_step'),
            'parameters': int(sum(p.numel() for p in model.parameters())),
            'parameter_dtypes': dtypes, 'tensor_digests_equal_receipt': True, 'strict_load': True,
            'deterministic': values['deterministic'], 'benchmark': values['benchmark'],
            'float32_matmul_precision': torch.get_float32_matmul_precision(),
            'num_future_frames': int(model.motion_decoder.num_future_frames)}
    del state
    return model, module.motion_utils, info


def synthetic_model(values):
    rel = 'unitraj/models/mtr/motion_utils.py'
    source = Path(values['unitraj_root']) / rel
    if sha256_file(str(source)) != values['bound_source_sha256'][rel]:
        raise Refused('motion_utils differs from the bound source')
    nms = mtr_adapter.load_file('womd_throughput_synthetic_motion_utils', source)
    return mtr_adapter.SyntheticMTR(nms), nms, {'nms_source_sha256': sha256_file(str(source)), 'model': 'C05 SyntheticMTR stand-in'}


# ---------------------------------------------------------------- inputs

def load_window(base, item):
    rel = Path(item['file'])
    file = (base / rel).resolve()
    if rel.is_absolute() or base.resolve() not in file.parents:
        raise Refused('input shard outside the manifest directory')
    raw = file.read_bytes()
    if sha_bytes(raw) != item['sha256']:
        raise Refused('input shard SHA differs')
    with np.load(io.BytesIO(raw), allow_pickle=False) as z:
        if set(z.files) != entry.INPUT_FIELDS:  # names checked before any member is retrieved
            raise Refused('not a history/map-only input shard')
        arrays = {k: z[k] for k in z.files}
    meta = item['meta']
    entry.validate_window(meta, arrays)
    return meta, arrays, item['sha256'], len(raw)


# ---------------------------------------------------------------- noise construction

def translate(x, touch, vec):
    """x: field -> (n, S, ...) arrays edited in place; touch (n, S) bool; vec (n, S, 2) float32."""
    valid = x['obj_trajs_mask'] & touch[:, :, None]
    for f in ('obj_trajs', 'obj_trajs_pos'):
        a = x[f]
        a[..., 0:2] = np.where(valid[..., None], a[..., 0:2] + vec[:, :, None, :], a[..., 0:2])
    lp = x['obj_trajs_last_pos']
    lp[..., 0:2] = np.where(touch[..., None], lp[..., 0:2] + vec, lp[..., 0:2])


def unit_vectors(theta, amp):
    return np.stack([amp * np.cos(theta), amp * np.sin(theta)], axis=-1).astype(np.float32)


def noise_stream(kind, amp_idx, window_idx):
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence([NOISE_SEED, NOISE_EXP[kind], amp_idx, window_idx])))


def noise_tries(kind, meta, amp_idx):
    """Try table and angles for n1 / n1b, drawn in registration order."""
    nv, L = editor.n_valid(meta['slot_ids']), len(meta['cand_ids'])
    if nv != 32 or L == 0:
        raise Refused('n1/n1b need a full window with outside candidates')
    rng = noise_stream(kind, amp_idx, meta['noise_window_index'])
    if kind == 'n1':
        slots = np.repeat(np.arange(1, nv, dtype=np.int16), L)
        tries = np.tile(np.arange(L, dtype=np.int32), nv - 1)
        theta = 2 * np.pi * rng.random(len(slots))
        return {'o_slot': slots, 'try_index': tries, 'theta': theta}
    n = K * L
    theta = 2 * np.pi * rng.random(n * (nv - 1))
    return {'try_index': np.arange(n, dtype=np.int32), 'theta': theta.reshape(n, nv - 1)}


def build_noise_batch(kind, s0, table, lo, hi, amp):
    n = hi - lo
    x = {f: np.repeat(s0[f][None], n, axis=0) for f in AGENT_FIELDS}
    touch = np.zeros((n, 32), dtype=bool)
    vec = np.zeros((n, 32, 2), dtype=np.float32)
    if kind == 'n1':
        rows = np.arange(n)
        slots = table['o_slot'][lo:hi].astype(np.int64)
        touch[rows, slots] = True
        vec[rows, slots] = unit_vectors(table['theta'][lo:hi], amp)
    else:
        touch[:, 1:] = True
        vec[:, 1:] = unit_vectors(table['theta'][lo:hi], amp)
    translate(x, touch, vec)
    return x, touch, vec


def n2_perturb(meta, arrays, amp_idx, eps):
    nv, L = editor.n_valid(meta['slot_ids']), len(meta['cand_ids'])
    rng = noise_stream('n2', amp_idx, meta['noise_window_index'])
    theta = 2 * np.pi * rng.random((nv - 1) + L)
    out = dict(arrays)
    s0 = {f: arrays['s0_' + f][None].copy() for f in AGENT_FIELDS}
    touch = np.zeros((1, 32), dtype=bool)
    touch[0, 1:nv] = True
    vec = np.zeros((1, 32, 2), dtype=np.float32)
    vec[0, 1:nv] = unit_vectors(theta[:nv - 1], eps)
    translate(s0, touch, vec)
    for f in AGENT_FIELDS:
        out['s0_' + f] = s0[f][0]
    if L:
        cand = {f: arrays['cand_' + f][None].copy() for f in AGENT_FIELDS}
        translate(cand, np.ones((1, L), dtype=bool), unit_vectors(theta[nv - 1:], eps)[None])
        for f in AGENT_FIELDS:
            out['cand_' + f] = cand[f][0]
    return out, theta


def construction_check(kind, meta, arrays, amp_idx):
    """One window: untouched slots/fields bitwise equal to S0; touched xy moved by the drawn vector; |vec| = amplitude."""
    s0 = {f: arrays['s0_' + f] for f in AGENT_FIELDS}
    report = {'kind': kind, 'window_id': meta['window_id']}
    if kind in ('n1', 'n1b'):
        amp = N1_AMPLITUDES[amp_idx]
        table = noise_tries(kind, meta, amp_idx)
        hi = min(len(table['try_index']), 128)
        x, touch, vec = build_noise_batch(kind, s0, table, 0, hi, amp)
        zero, _, _ = build_noise_batch(kind, s0, table, 0, hi, 0.0)
        rows = hi
    else:
        amp = N2_EPSILONS[amp_idx]
        pert, theta = n2_perturb(meta, arrays, amp_idx, amp)
        x = {f: pert['s0_' + f][None] for f in AGENT_FIELDS}
        nv = editor.n_valid(meta['slot_ids'])
        touch = np.zeros((1, 32), dtype=bool)
        touch[0, 1:nv] = True
        vec = np.zeros((1, 32, 2), dtype=np.float32)
        vec[0, 1:nv] = unit_vectors(theta[:nv - 1], amp)
        zero_arrays, _ = n2_perturb(meta, arrays, amp_idx, 0.0)
        zero = {f: zero_arrays['s0_' + f][None] for f in AGENT_FIELDS}
        rows = 1
        L = len(meta['cand_ids'])
        if L:
            cand_moved = pert['cand_obj_trajs_last_pos'][:, 0:2] - arrays['cand_obj_trajs_last_pos'][:, 0:2]
            report['cand_last_pos_shift_norm_max_dev'] = float(np.abs(np.linalg.norm(cand_moved, axis=-1) - amp).max())
            report['cand_non_xy_bitwise'] = all(bitwise_equal(pert['cand_' + f][..., 2:], arrays['cand_' + f][..., 2:])
                                                for f in ('obj_trajs', 'obj_trajs_pos', 'obj_trajs_last_pos')) and \
                bitwise_equal(pert['cand_obj_trajs_mask'], arrays['cand_obj_trajs_mask'])
            report['cand_zero_amplitude_bitwise'] = all(bitwise_equal(zero_arrays['cand_' + f], arrays['cand_' + f])
                                                        for f in AGENT_FIELDS)
    base = {f: np.repeat(s0[f][None], rows, axis=0) for f in AGENT_FIELDS}
    untouched = ~touch
    report['untouched_slots_bitwise'] = all(bitwise_equal(x[f][untouched], base[f][untouched]) for f in AGENT_FIELDS)
    report['mask_bitwise'] = bitwise_equal(x['obj_trajs_mask'], base['obj_trajs_mask'])
    report['non_xy_bitwise'] = all(bitwise_equal(x[f][..., 2:], base[f][..., 2:]) for f in ('obj_trajs', 'obj_trajs_pos', 'obj_trajs_last_pos'))
    valid = base['obj_trajs_mask'] & touch[:, :, None]
    moved = (x['obj_trajs'][..., 0:2] - base['obj_trajs'][..., 0:2])[valid]
    expect = np.broadcast_to(vec[:, :, None, :], valid.shape + (2,))[valid]
    report['touched_xy_max_abs_dev'] = float(np.abs(moved - expect).max()) if moved.size else None
    norms = np.linalg.norm(vec[touch].astype(np.float64), axis=-1)
    report['vector_norm_max_dev'] = float(np.abs(norms - amp).max()) if norms.size else None
    report['zero_amplitude_numeric_equal'] = all(np.array_equal(zero[f], base[f]) for f in AGENT_FIELDS)
    # cl275 registration section 1 item 7(ii) (its line 34): at amplitude 0 the inputs must equal S0 bit for bit
    report['zero_amplitude_bitwise_equal'] = all(bitwise_equal(zero[f], base[f]) for f in AGENT_FIELDS)
    report['rows_checked'] = rows
    report['amplitude'] = amp
    report['pass'] = bool(report['untouched_slots_bitwise'] and report['mask_bitwise'] and report['non_xy_bitwise']
                          and report['zero_amplitude_bitwise_equal'] and report['touched_xy_max_abs_dev'] is not None
                          and report['touched_xy_max_abs_dev'] <= 1e-3 and report['vector_norm_max_dev'] <= 1e-6
                          and report.get('cand_non_xy_bitwise', True) and report.get('cand_zero_amplitude_bitwise', True)
                          and report.get('cand_last_pos_shift_norm_max_dev', 0.0) <= 1e-3)
    return report


# ---------------------------------------------------------------- per-window work

def ledger_window(adapter, meta, arrays, batch_size, budget, rec):
    """C04 entry.run_window with a budget check before every batch and per-batch timing."""
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    actions = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    predictions, post_ids, tensor_hashes, sizes = [], [], [], []
    for start in range(0, len(actions), batch_size):
        if budget.stop():
            rec['interrupted_forwarded_rows'] = start
            return None, None
        t0 = time.monotonic()
        chunk = actions[start:start + batch_size]
        built = editor.build_actions(s0, cand, chunk)
        for j, (kind, o, i) in enumerate(chunk):
            after = editor.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, meta['target_id'])
            for f in AGENT_FIELDS:
                if not editor.arrays_equal(built[f][j, 0], s0[f][0]):
                    raise ValueError('Target row changed')
                if kind == A_S0 and not editor.arrays_equal(built[f][j], s0[f]):
                    raise ValueError('Native changed')
                if kind == A_REP and not editor.arrays_equal(built[f][j, -1], cand[f][i]):
                    raise ValueError('Named candidate not at tail')
            if kind == A_DEL:
                back = editor.writeback({f: built[f][j] for f in AGENT_FIELDS}, o, {f: s0[f][o] for f in AGENT_FIELDS})
                if not all(editor.arrays_equal(back[f], s0[f]) for f in AGENT_FIELDS):
                    raise ValueError('Coupled-row writeback failed')
            post_ids.append(after)
            tensor_hashes.append(editor.tensor_digest(built, j))
        t1 = time.monotonic()
        predictions.append(adapter.forward(built, arrays, meta))
        t2 = time.monotonic()
        sizes.append(len(chunk))
        rec['edit_s'] += t1 - t0
        rec['forward_s'] += t2 - t1
    out = {k: np.concatenate([p[k] for p in predictions]) for k in predictions[0]}
    out.update(a_type=np.asarray([a[0] for a in actions], dtype=np.int8),
               o_slot=np.asarray([a[1] for a in actions], dtype=np.int16),
               i_index=np.asarray([a[2] for a in actions], dtype=np.int32))
    side = dict(meta, n_actions=len(actions), post_ids=post_ids,
                post_ids_sha256=[sha256_json(x) for x in post_ids], tensor_sha256=tensor_hashes,
                batches=sizes, fixed_window_fields_sha256=sha256_json({f: sha256_json(arrays['w_' + f].tolist()) for f in entry.WINDOW_FIELDS}))
    for f in ('center_objects_world', 'map_center', 'track_index_to_predict'):
        out['w_' + f] = arrays['w_' + f]
    return out, side


def noise_try_window(adapter, kind, meta, arrays, amp_idx, budget, rec):
    amp = N1_AMPLITUDES[amp_idx]
    s0 = {f: arrays['s0_' + f] for f in AGENT_FIELDS}
    t0 = time.monotonic()
    table = noise_tries(kind, meta, amp_idx)
    rec['edit_s'] += time.monotonic() - t0
    n = len(table['try_index'])
    predictions, sizes = [], []
    for lo in range(0, n, 128):
        if budget.stop():
            rec['interrupted_forwarded_rows'] = lo
            return None, None
        hi = min(n, lo + 128)
        t0 = time.monotonic()
        x, _, _ = build_noise_batch(kind, s0, table, lo, hi, amp)
        t1 = time.monotonic()
        p = adapter.forward(x, arrays, meta)
        t2 = time.monotonic()
        predictions.append({k: p[k] for k in ('traj', 'probs', 'kept_ids', 'top1')})
        sizes.append(hi - lo)
        rec['edit_s'] += t1 - t0
        rec['forward_s'] += t2 - t1
    out = {k: np.concatenate([p[k] for p in predictions]) for k in predictions[0]}
    out.update(table)
    side = {'window_id': meta['window_id'], 'kind': kind, 'experiment': NOISE_EXP[kind], 'amp_idx': amp_idx, 'amplitude_m': amp,
            'noise_window_index': meta['noise_window_index'], 'stream': [NOISE_SEED, NOISE_EXP[kind], amp_idx, meta['noise_window_index']],
            'n_rows': n, 'L': len(meta['cand_ids']), 'batches': sizes}
    return out, side


def noise_n2_window(adapter, meta, arrays, amp_idx, budget, rec):
    eps = N2_EPSILONS[amp_idx]
    t0 = time.monotonic()
    pert, theta = n2_perturb(meta, arrays, amp_idx, eps)
    rec['edit_s'] += time.monotonic() - t0
    out, side = ledger_window(adapter, meta, pert, 128, budget, rec)
    if out is None:
        return None, None
    out = {k: out[k] for k in ('traj', 'probs', 'kept_ids', 'top1', 'a_type', 'o_slot', 'i_index')}
    out['theta'] = theta
    small = {'window_id': meta['window_id'], 'kind': 'n2', 'experiment': NOISE_EXP['n2'], 'amp_idx': amp_idx, 'epsilon_m': eps,
             'noise_window_index': meta['noise_window_index'], 'stream': [NOISE_SEED, NOISE_EXP['n2'], amp_idx, meta['noise_window_index']],
             'n_rows': side['n_actions'], 'batches': side['batches'], 'post_ids_sha256': side['post_ids_sha256'],
             'tensor_sha256': side['tensor_sha256']}
    return out, small


# ---------------------------------------------------------------- segments

def sync(device):
    if str(device).startswith('cuda'):
        torch.cuda.synchronize()


def run_segment(name, target, windows, base, out_dir, adapter, identity, budget, device, args):
    seg_dir = out_dir / name
    seg_dir.mkdir()
    (seg_dir / 'w').mkdir()
    sync(device)
    start = now()
    start_utc = utc()
    saved_rows, saved_bytes, rows, timing = 0, 0, [], []
    reason, interrupted = 'prefix exhausted', None
    for item in windows:
        if now() - start >= target:
            reason = 'segment target reached'
            break
        if budget.stop():
            reason = 'global stop-new reached'
            break
        rec = {'window_id': item['meta']['window_id'], 'load_s': 0.0, 'edit_s': 0.0, 'forward_s': 0.0, 'write_s': 0.0}
        t0 = time.monotonic()
        meta, arrays, digest, nbytes = load_window(base, item)
        rec['load_s'] = time.monotonic() - t0
        rec['input_bytes'] = nbytes
        if name in ('formal', 'certificate'):
            out, side = ledger_window(adapter, meta, arrays, 128 if name == 'formal' else 1, budget, rec)
            if out is not None:
                side.update(input_sha256=digest, seed=identity['seed'], packing=name, checkpoint_sha256=identity['checkpoint_sha256'])
        elif name in ('n1', 'n1b'):
            out, side = noise_try_window(adapter, name, meta, arrays, args.n1_amp_index, budget, rec)
            if out is not None:
                side.update(input_sha256=digest, seed=identity['seed'], checkpoint_sha256=identity['checkpoint_sha256'])
        else:
            out, side = noise_n2_window(adapter, meta, arrays, args.n2_amp_index, budget, rec)
            if out is not None:
                side.update(input_sha256=digest, seed=identity['seed'], checkpoint_sha256=identity['checkpoint_sha256'])
        if out is None:
            interrupted = rec
            reason = 'global stop-new reached inside a window (window not saved)'
            break
        t0 = time.monotonic()
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
        file = 'w/' + shard_key(meta['window_id']) + '.npz'
        data = buf.getvalue()
        sha = atomic_write_bytes(str(seg_dir / file), data)
        rec['write_s'] = time.monotonic() - t0
        n = int(side.get('n_actions', side.get('n_rows')))
        rec.update(rows=n, batches=side['batches'], output_bytes=len(data), output_sha256=sha)
        saved_rows += n
        saved_bytes += len(data)
        rows.append({'window_id': meta['window_id'], 'file': file, 'sha256': sha, 'n_actions': n})
        timing.append(rec)
    sync(device)
    end = now()
    end_utc = utc()
    # index files: finalization, timed separately from the segment wall clock
    f0 = now()
    header = {'version': 'mtr-query-ledger-1' if name in ('formal', 'certificate') else 'mtr-noise-throughput-1',
              'packing': name if name in ('formal', 'certificate') else 'noise-128', 'batch_size': 1 if name == 'certificate' else 128,
              'cache_header_sha256': args.input_sha256, 'model': identity, 'frame': entry.FRAME,
              'window_order': [r['window_id'] for r in rows], 'scientific_ledger': False, 'throughput_run': True}
    atomic_write_json(str(seg_dir / 'HEADER.json'), header)
    atomic_write_bytes(str(seg_dir / 'LEDGER.jsonl'), ''.join(canonical_json(r) + '\n' for r in rows).encode('utf-8'))
    atomic_write_bytes(str(seg_dir / 'TIMING.jsonl'), ''.join(canonical_json(r) + '\n' for r in timing).encode('utf-8'))
    wall = end - start
    summary = {'segment': name, 'target_seconds': target, 'start_s': start, 'end_s': end, 'start_utc': start_utc, 'end_utc': end_utc,
               'wall_seconds': wall, 'saved_windows': len(rows), 'saved_rows': saved_rows, 'output_bytes': saved_bytes,
               'rows_per_second': (saved_rows / wall) if wall > 0 and saved_rows else None, 'stop_reason': reason,
               'interrupted_window': interrupted, 'finalize_seconds': now() - f0,
               'load_s': sum(r['load_s'] for r in timing), 'edit_s': sum(r['edit_s'] for r in timing),
               'forward_s': sum(r['forward_s'] for r in timing), 'write_s': sum(r['write_s'] for r in timing)}
    print('CL829_WOMD_SEGMENT', json.dumps(summary, sort_keys=True), flush=True)
    return summary


def s4b_check(adapter, meta, arrays):
    """C05 placeholders (zeros) vs another synthetic future set: outputs must be bitwise equal; zeros twice checks repeatability."""
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    actions = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])[:128]
    built = editor.build_actions(s0, cand, actions)
    original = adapter.entry

    def synthetic_future(model, batch):
        d = batch['input_dict']
        for k in FUTURE_KEYS:
            v = d[k]
            if v.dtype == torch.bool:
                d[k] = torch.ones_like(v)
            elif v.dtype.is_floating_point:
                d[k] = (torch.arange(v.numel(), device=v.device, dtype=v.dtype).reshape(v.shape) % 97) * 0.37 + 5.0
            else:
                d[k] = torch.full_like(v, int(adapter.model.motion_decoder.num_future_frames) - 1)
        return original(model, batch)

    try:
        a = adapter.forward(built, arrays, meta)
        adapter.entry = synthetic_future
        b = adapter.forward(built, arrays, meta)
    finally:
        adapter.entry = original
    c = adapter.forward(built, arrays, meta)
    keys = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
    rep = all(bitwise_equal(a[k], c[k]) for k in keys)
    fut = all(bitwise_equal(a[k], b[k]) for k in keys)
    return {'window_id': meta['window_id'], 'rows': len(actions), 'zeros_repeat_bitwise_equal': rep,
            'synthetic_future_bitwise_equal': fut, 'future_keys': list(FUTURE_KEYS),
            'verdict': 'pass' if rep and fut else ('fail: output depends on future placeholders' if rep else 'inconclusive: zeros twice differ')}


def parse_segments(text):
    out = {}
    for part in text.split(','):
        k, v = part.split('=')
        out[k] = float(v)
    if tuple(out) != SEGMENT_ORDER:
        raise Refused('segments must be given in the order %r' % (SEGMENT_ORDER,))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--mode', choices=('real', 'synthetic', 'format-check'), required=True)
    ap.add_argument('--run-config', required=True)
    ap.add_argument('--run-config-sha256', required=True)
    ap.add_argument('--entry-dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--epoch', type=int, required=True)
    ap.add_argument('--input')
    ap.add_argument('--input-sha256')
    ap.add_argument('--selection')
    ap.add_argument('--selection-sha256')
    ap.add_argument('--device', default='cpu')
    ap.add_argument('--budget-seconds', type=float, default=REAL_BUDGET)
    ap.add_argument('--stop-new-at', type=float, default=REAL_STOP_NEW)
    ap.add_argument('--segments', default=','.join('%s=%g' % (k, REAL_SEGMENTS[k]) for k in SEGMENT_ORDER))
    ap.add_argument('--n1-amp-index', type=int, default=0)
    ap.add_argument('--n2-amp-index', type=int, default=1)
    args = ap.parse_args()
    segments = parse_segments(args.segments)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=False, exist_ok=False)
    init = {'process_start_utc': T0_UTC, 'argv': sys.argv, 'pid': os.getpid(), 'host': platform.node(),
            'python': sys.version, 'torch': torch.__version__, 'numpy': np.__version__,
            'code_sha256': {str(p.relative_to(CODE)): sha256_file(str(p)) for p in
                            [HERE / Path(__file__).name, WORK / 'entry.py', WORK / 'editor.py', WORK / 'mtr_adapter.py',
                             CODE / 'cl722_mtr_trial_dispatch/trial_eval.py', CODE / 'cl722_mtr_trial_dispatch/trial_stats.py']}}
    if args.mode == 'real':
        if (args.epoch, args.budget_seconds, args.stop_new_at, segments) != (REAL_EPOCH, REAL_BUDGET, REAL_STOP_NEW, REAL_SEGMENTS) \
                or (args.n1_amp_index, args.n2_amp_index) != (0, 1) or not args.device.startswith('cuda'):
            raise Refused('real mode runs only the dispatch settings (epoch 40, 2700/2400 s, 480/480/160/160/160 s, '
                          'N1/N1b 0.1 m, N2 0.1 m, CUDA)')
    elif torch.cuda.is_available():
        raise Refused('CPU dry modes must run with no visible GPU (CUDA_VISIBLE_DEVICES empty)')
    budget = Budget(args.budget_seconds, args.stop_new_at)
    document, values, _ = load_run_config(args.run_config, args.run_config_sha256)
    if args.mode == 'real':
        env = {k: os.environ.get(k) for k in values['required_process_env']}
        expected_env = dict(values['required_process_env'], CUDA_VISIBLE_DEVICES='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f')
        if env != expected_env:
            raise Refused('process environment differs from the training required_process_env: %r' % env)
    init['run_config'] = {'path': args.run_config, 'sha256': args.run_config_sha256}
    t = now()
    if args.mode in ('real', 'format-check'):
        mods, entry_code = import_entry_package(args.entry_dir, values)
        ckpt, receipt = resolve_checkpoint(mods, document, values, args.epoch, require_terminal=(args.mode == 'real'))
        init['run_record'] = check_run_record(ckpt['run_dir'], values, args.run_config_sha256)
        init['checkpoint'] = ckpt
        init['training_entry_code_sha256'] = entry_code
        init['checkpoint_resolve_seconds'] = now() - t
        t = now()
        model, nms, model_info = build_route_model(mods, values, ckpt['checkpoint_path'], receipt)
        init['model'] = model_info
        init['model_build_load_seconds'] = now() - t
        identity = {'seed': SEED, 'mode': args.mode, 'device': args.device, 'torch': torch.__version__,
                    'matmul_precision': torch.get_float32_matmul_precision(), 'prediction_entry': 'trial_eval.mtr_predictions',
                    'entry_sha256': sha256_file(str(CODE / 'cl722_mtr_trial_dispatch/trial_eval.py')),
                    'checkpoint_sha256': ckpt['checkpoint_sha256'], 'checkpoint': ckpt['checkpoint_path'], 'epoch': args.epoch,
                    'run_identity': RUN_IDENTITY, 'mtr_source_sha256': model_info['mtr_source_sha256'],
                    'nms_source_sha256': model_info['nms_source_sha256'], 'anchors_sha256': values['mtr']['anchors']['sha256'],
                    'run_config_sha256': args.run_config_sha256}
        if args.mode == 'format-check':
            init['process_end_s'] = now()
            atomic_write_json(str(out_dir / 'FORMAT_CHECK.json'), init)
            print('CL829_WOMD_FORMAT_CHECK', json.dumps({k: init[k] for k in ('checkpoint', 'model', 'run_record')}, sort_keys=True, default=str), flush=True)
            return
    else:
        model, nms, model_info = synthetic_model(values)
        init['model'] = model_info
        identity = {'seed': SEED, 'mode': 'synthetic', 'device': 'cpu', 'torch': torch.__version__,
                    'matmul_precision': torch.get_float32_matmul_precision(), 'prediction_entry': 'trial_eval.mtr_predictions',
                    'entry_sha256': sha256_file(str(CODE / 'cl722_mtr_trial_dispatch/trial_eval.py')),
                    'checkpoint_sha256': None, 'checkpoint': 'NONE: synthetic stand-in', 'nms_source_sha256': model_info['nms_source_sha256']}
    # inputs
    if sha256_file(args.input) != args.input_sha256 or sha256_file(args.selection) != args.selection_sha256:
        raise Refused('input manifest or selection SHA differs')
    manifest = json.loads(Path(args.input).read_text(encoding='utf-8'))
    selection = json.loads(Path(args.selection).read_text(encoding='utf-8'))
    if manifest['version'] != 'mtr-history-membership-1':
        raise Refused('input version')
    items = manifest['windows']
    if [i['meta']['window_id'] for i in items] != [s['window_id'] for s in selection['windows']] \
            or [i['sha256'] for i in items] != [s['npz_sha256'] for s in selection['windows']]:
        raise Refused('input manifest and selection disagree on windows or digests')
    base = Path(args.input).parent
    lists = {'formal': items, 'certificate': items, 'n1': [i for i in items if i['meta']['cand_ids']],
             'n1b': [i for i in items if i['meta']['cand_ids']], 'n2': items}
    init['input'] = {'manifest': args.input, 'sha256': args.input_sha256, 'selection': args.selection,
                     'selection_sha256': args.selection_sha256, 'windows': len(items),
                     'windows_with_candidates': len(lists['n1'])}
    # device, S4(b), warmup, construction checks
    t = now()
    if args.mode == 'real':
        torch.cuda.set_device(torch.device(args.device))
        dev = torch.cuda.current_device()
        init['cuda'] = {'device_name': torch.cuda.get_device_name(dev), 'bus_id': os.environ.get('CUDA_VISIBLE_DEVICES'),
                        'capability': list(torch.cuda.get_device_capability(dev))}
    adapter = mtr_adapter.Adapter(model, nms, mtr_predictions, identity, args.device)
    init['gpu_init_s'] = t
    meta0, arrays0, _, _ = load_window(base, items[0])
    init['s4b'] = s4b_check(adapter, meta0, arrays0)
    w0 = now()
    single = editor.build_actions({f: arrays0['s0_' + f] for f in AGENT_FIELDS}, {f: arrays0['cand_' + f] for f in AGENT_FIELDS},
                                  editor.enumerate_actions(meta0['slot_ids'], meta0['cand_ids'])[:1])
    adapter.forward(single, arrays0, meta0)
    sync(args.device)
    init['warmup_single_seconds'] = now() - w0
    checks = {}
    for kind, idx in (('n1', args.n1_amp_index), ('n1b', args.n1_amp_index), ('n2', args.n2_amp_index)):
        if lists[kind]:
            m, a, _, _ = load_window(base, lists[kind][0])
            checks[kind] = construction_check(kind, m, a, idx)
    init['construction_checks'] = checks
    init['init_end_s'] = now()
    init['init_seconds_from_process_start'] = init['init_end_s']
    atomic_write_json(str(out_dir / 'RUN_IDENTITY.json'), init)
    print('CL829_WOMD_INIT', json.dumps({k: init[k] for k in ('s4b', 'construction_checks', 'init_end_s')}, sort_keys=True), flush=True)
    summaries = []
    for name in SEGMENT_ORDER:
        between = now()
        if budget.stop():
            summaries.append({'segment': name, 'stop_reason': 'not started: global stop-new reached', 'saved_rows': 0})
            continue
        summaries.append(run_segment(name, segments[name], lists[name], base, out_dir, adapter, identity, budget, args.device, args))
        summaries[-1]['switch_seconds_before'] = summaries[-1]['start_s'] - between
    result = {'process_start_utc': T0_UTC, 'init_seconds': init['init_end_s'], 'segments': summaries,
              'budget_seconds': budget.total, 'stop_new_at_s': budget.stop_new_at, 'stop_new_reached_at_s': budget.stopped_at,
              'gpu_process_end_s': now(), 'gpu_process_end_utc': utc(), 'readback': 'separate CPU step after card handback'}
    atomic_write_json(str(out_dir / 'THROUGHPUT.json'), result)
    print('CL829_WOMD_THROUGHPUT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Refused as exc:
        print('CL829_WOMD_REFUSED', str(exc), flush=True)
        sys.exit(3)
CL829_GPU0_PAYLOAD_0_EOF
printf '%s\n' 'f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2  code/derived/womd_throughput_gpu0.py' | sha256sum -c -
cat > code/derived/verify_throughput_gpu0.py <<'CL829_GPU0_PAYLOAD_1_EOF'
"""CL829 WOMD throughput acceptance checks (CPU, after card handback; also on the CPU dry-check outputs).

One function per acceptance-plan row. Each prints observed and expected values. With --negative, each
applicable row is run once more on an in-memory copy with exactly one field changed, and must fail.
Reads only: the throughput output dir, the input dir (INPUT.json, SELECTION.json, POPULATION.jsonl,
BUILD_RECEIPT.json and the input shards' zip member names), the bound run config, the native run's
run_end_record and checkpoint (T1a), and the wrapper's handback record (T4/X2). Writes one record (--record).

usage: python -B verify_throughput.py --mode {real,synthetic,format-check} --out DIR [--inputs DIR]
       --run-config PATH --run-config-sha256 HEX [--handback FILE] --record NEW_FILE [--negative]
"""
import argparse
import copy
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WORK = CODE / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
for _p in (CODE / 'cl722_mtr_trial_dispatch', WORK, CODE / 'cl131_post_seed2_tools/tools'):
    sys.path.insert(0, str(_p))

import numpy as np  # noqa: E402

import editor  # noqa: E402
import entry  # noqa: E402

# Expected values and their origins (acceptance plan, column "origin")
EXPECT_CONFIG_SHA = 'efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548'  # TARGET_NAS_PARSE_RECEIPT.json jobs[0].config.sha256
EXPECT_WINDOWS_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'  # supp06_womd_eval_history_241.py WINDOWS constant
EXPECT_EPOCH = 40                     # dispatch section 3: completed epoch 40 of seed 20261006
EXPECT_STOP_NEW = 2400.0              # dispatch section 2: no new batch after minute 40
EXPECT_BUDGET = 2700.0                # dispatch section 2: 45-minute total card time
EXPECT_TIMEOUT = 2640.0               # wrapper: timeout -k 50 2640 (2640 + 50 < 2700)
EXPECT_GPU_UUID = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'  # run config required_process_env CUDA_VISIBLE_DEVICES
DRIVER_PID = '1693931'                # owner ruling 12-06 17:18: never signalled
K = 31
NOISE = {'n1': (1, 0), 'n1b': (3, 0), 'n2': (2, 1)}  # experiment number, registered amp_idx for this run


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def jload(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def load_segment(seg_dir):
    seg = {'header': jload(seg_dir / 'HEADER.json'),
           'ledger': [json.loads(x) for x in (seg_dir / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines()],
           'timing': [json.loads(x) for x in (seg_dir / 'TIMING.jsonl').read_text(encoding='utf-8').splitlines()],
           'shards': []}
    for row in seg['ledger']:
        path = seg_dir / row['file']
        with np.load(path, allow_pickle=False) as z:
            side = json.loads(bytes(z['side_json']).decode('utf-8'))
            shard = {'side': side, 'rows': int(z['probs'].shape[0]), 'members': sorted(z.files),
                     'sha256': sha_file(path)}
            for k in ('a_type', 'o_slot', 'i_index'):
                if k in z.files:
                    shard[k] = z[k].tolist()
        seg['shards'].append(shard)
    return seg


def load_context(a):
    ctx = {'mode': a.mode, 'out': Path(a.out)}
    raw = Path(a.run_config).read_bytes()
    ctx['config_sha_observed'] = hashlib.sha256(raw).hexdigest()
    ctx['config'] = json.loads(raw)
    if a.mode == 'format-check':
        ctx['identity'] = jload(ctx['out'] / 'FORMAT_CHECK.json')
        return ctx
    ctx['identity'] = jload(ctx['out'] / 'RUN_IDENTITY.json')
    ctx['throughput'] = jload(ctx['out'] / 'THROUGHPUT.json')
    inputs = Path(a.inputs)
    ctx['manifest'] = jload(inputs / 'INPUT.json')
    ctx['selection'] = jload(inputs / 'SELECTION.json')
    ctx['build'] = jload(inputs / 'BUILD_RECEIPT.json')
    ctx['population'] = {r['window_id']: r for r in
                         (json.loads(x) for x in (inputs / 'POPULATION.jsonl').read_text(encoding='utf-8').splitlines())}
    ctx['input_members'] = {}
    ctx['input_sha'] = {}
    for item in ctx['manifest']['windows']:
        path = inputs / item['file']
        with zipfile.ZipFile(path) as zf:
            ctx['input_members'][item['meta']['window_id']] = sorted(zf.namelist())
        ctx['input_sha'][item['meta']['window_id']] = sha_file(path)
    ctx['segments'] = {}
    for s in ctx['throughput']['segments']:
        if (ctx['out'] / s['segment']).is_dir():
            ctx['segments'][s['segment']] = load_segment(ctx['out'] / s['segment'])
    if a.handback:
        ctx['handback'] = Path(a.handback).read_text(encoding='utf-8')
    return ctx


def batches_of(n, size):
    full, tail = divmod(n, size)
    return [size] * full + ([tail] if tail else [])


def result(ok, observed, expected):
    return {'pass': bool(ok), 'observed': observed, 'expected': expected}


# ---------------------------------------------------------------- rows

def row_T1a(ctx):
    """Correct weights: the epoch-40 checkpoint of a0016 (format-check: the selected completed epoch)."""
    ck = ctx['identity']['checkpoint']
    observed = {'epoch': ck['epoch'], 'chain_epochs': ck['chain_epochs'], 'checkpoint_sha256': ck['checkpoint_sha256'],
                'config_sha256': ctx['identity']['run_config']['sha256'], 'config_sha_on_disk': ctx['config_sha_observed'],
                'tensor_digests_equal_receipt': ctx['identity']['model']['tensor_digests_equal_receipt']}
    if ctx.get('_ckpt_sha') is None:
        ctx['_ckpt_sha'] = sha_file(ck['checkpoint_path'])
    observed['file_sha_recomputed'] = ctx['_ckpt_sha']
    ok = (observed['config_sha256'] == EXPECT_CONFIG_SHA == observed['config_sha_on_disk']
          and observed['file_sha_recomputed'] == ck['checkpoint_sha256'] and observed['tensor_digests_equal_receipt'] is True
          and ck['epoch'] in ck['chain_epochs'] and ck['chain_epochs'] == list(range(1, len(ck['chain_epochs']) + 1)))
    expected = {'config_sha256': EXPECT_CONFIG_SHA, 'file_sha_recomputed': 'equal to checkpoint_sha256', 'chain': 'epochs 1..k'}
    if ctx['mode'] == 'real':
        if ctx.get('_end') is None:
            ctx['_end'] = jload(Path(ck['run_dir']) / 'run_end_record.json')
        end = ctx['_end']
        observed['run_end_record'] = {k: end[k] for k in ('terminal_state', 'completed_epochs', 'target_epochs', 'run_identity')}
        observed['run_end_last_complete'] = end['last_complete_checkpoint']
        formal_model = ctx['segments']['formal']['header']['model'] if 'formal' in ctx['segments'] else {}
        ok = ok and (ck['epoch'] == EXPECT_EPOCH and ck['chain_epochs'] == list(range(1, 41)) and end['terminal_state'] == 'finished'
                     and end['completed_epochs'] == 40 and end['last_complete_checkpoint']['epoch'] == 40
                     and end['last_complete_checkpoint']['checkpoint_sha256'] == ck['checkpoint_sha256']
                     and formal_model.get('checkpoint_sha256') == ck['checkpoint_sha256'])
        expected.update(epoch=40, terminal_state='finished', completed_epochs=40, ledger_header_checkpoint='equal')
    return result(ok, observed, expected)


def row_T1b(ctx):
    """Model built through the training route with the bound sources, strict load, FP32, training matmul precision."""
    fields = ctx['config']['fields']
    bound = fields['bound_source_sha256']['value']
    m = ctx['identity']['model']
    if ctx['mode'] == 'synthetic':
        ok = m['nms_source_sha256'] == bound['unitraj/models/mtr/motion_utils.py']
        return result(ok, {'nms_source_sha256': m['nms_source_sha256'], 'scope': 'synthetic stand-in: NMS source only'},
                      {'nms_source_sha256': bound['unitraj/models/mtr/motion_utils.py']})
    observed = {k: m.get(k) for k in ('strict_load', 'parameter_dtypes', 'float32_matmul_precision', 'deterministic', 'benchmark',
                                       'mtr_source_sha256', 'nms_source_sha256', 'bound_sources', 'num_future_frames')}
    observed['anchors_sha256'] = m['anchors']['sha256']
    expected = {'strict_load': True, 'parameter_dtypes': ['torch.float32'],
                'float32_matmul_precision': fields['float32_matmul_precision']['value'],
                'deterministic': fields['deterministic']['value'], 'benchmark': fields['benchmark']['value'],
                'mtr_source_sha256': bound['unitraj/models/mtr/MTR.py'], 'nms_source_sha256': bound['unitraj/models/mtr/motion_utils.py'],
                'bound_sources': len(bound), 'num_future_frames': 60, 'anchors_sha256': ctx['config']['mtr']['anchors']['sha256']}
    return result(observed == expected, observed, expected)


def row_T1c(ctx):
    """Label-free inputs: history/map members only, registered window list, S4(b) future independence (real)."""
    allowed = sorted(f + '.npy' for f in entry.INPUT_FIELDS)
    bad = {w: m for w, m in ctx['input_members'].items() if m != allowed}
    sha_bad = [i['meta']['window_id'] for i in ctx['manifest']['windows'] if ctx['input_sha'][i['meta']['window_id']] != i['sha256']]
    observed = {'windows': len(ctx['input_members']), 'member_set_mismatch': len(bad), 'sha_mismatch': len(sha_bad),
                'windows_jsonl_sha256': ctx['build']['windows_jsonl_sha256']}
    ok = not bad and not sha_bad and observed['windows_jsonl_sha256'] == EXPECT_WINDOWS_SHA
    expected = {'member_set': allowed, 'member_set_mismatch': 0, 'sha_mismatch': 0, 'windows_jsonl_sha256': EXPECT_WINDOWS_SHA}
    if ctx['mode'] == 'real':
        observed['s4b'] = ctx['identity']['s4b']
        ok = ok and ctx['identity']['s4b']['verdict'] == 'pass'
        expected['s4b_verdict'] = 'pass'
    if bad:
        observed['first_mismatch'] = next(iter(bad.items()))
    return result(ok, observed, expected)


def _selection(ctx):
    return {s['window_id']: s for s in ctx['selection']['windows']}


def _action_arrays(shard):
    side = shard['side']
    acts = editor.enumerate_actions(side['slot_ids'], side['cand_ids'])
    return ([a[0] for a in acts], [a[1] for a in acts], [a[2] for a in acts])


def _ledger_row(ctx, name, size):
    seg = ctx['segments'].get(name)
    if seg is None:
        return result(False, {'segment': 'absent'}, {'segment': 'present'})
    sel = _selection(ctx)
    problems = []
    for shard in seg['shards']:
        side = shard['side']
        s = sel[side['window_id']]
        want = s['formal_batches'] if size == 128 else [1] * s['n_actions']
        if side['batches'] != want:
            problems.append((side['window_id'], 'batches', side['batches'][:3], want[:3]))
        if side['n_actions'] != s['n_actions'] or shard['rows'] != s['n_actions']:
            problems.append((side['window_id'], 'n_actions', side['n_actions'], s['n_actions']))
        if (shard['a_type'], shard['o_slot'], shard['i_index']) != tuple(_action_arrays(shard)):
            problems.append((side['window_id'], 'action order'))
        if side['packing'] != name:
            problems.append((side['window_id'], 'packing', side['packing']))
    readback = ctx.get('_readback_' + name)
    if readback is None:
        try:
            rb = entry.readback(ctx['out'] / name)
            readback = {'ok': True, 'windows': len(rb['windows']), 'labels_read': rb['labels_read']}
        except Exception as exc:  # the readback's own refusal is the observation
            readback = {'ok': False, 'error': repr(exc)}
        ctx['_readback_' + name] = readback
    ok = not problems and readback['ok'] and readback.get('windows') == len(seg['shards']) and len(seg['shards']) > 0
    return result(ok, {'windows': len(seg['shards']), 'problems': problems[:5], 'n_problems': len(problems), 'readback': readback},
                  {'batches': '[128]*q + real tail' if size == 128 else 'all 1', 'action order': 'editor.enumerate_actions',
                   'readback': 'entry.readback ok, one summary per saved window', 'windows': '>0'})


def row_T2a(ctx):
    return _ledger_row(ctx, 'formal', 128)


def row_T2b(ctx):
    return _ledger_row(ctx, 'certificate', 1)


def row_T2c(ctx):
    sel = _selection(ctx)
    problems, counts = [], {}
    for name, (exp, amp_idx) in NOISE.items():
        seg = ctx['segments'].get(name)
        if seg is None:
            problems.append((name, 'segment absent'))
            continue
        counts[name] = len(seg['shards'])
        for shard in seg['shards']:
            side = shard['side']
            s = sel[side['window_id']]
            want_rows = s['n1_tries'] if name in ('n1', 'n1b') else s['n_actions']
            if side['n_rows'] != want_rows or shard['rows'] != want_rows:
                problems.append((name, side['window_id'], 'rows', side['n_rows'], want_rows))
            if side['batches'] != batches_of(want_rows, 128):
                problems.append((name, side['window_id'], 'batches'))
            if side['stream'] != [20261117, exp, amp_idx, s['noise_window_index']]:
                problems.append((name, side['window_id'], 'stream', side['stream']))
            if name in ('n1', 'n1b') and (s['L_mtr'] == 0 or side['L'] != s['L_mtr']):
                problems.append((name, side['window_id'], 'L', side['L'], s['L_mtr']))
            if name == 'n2' and (shard['a_type'], shard['o_slot'], shard['i_index']) != tuple(_action_arrays_from_sel(ctx, side['window_id'])):
                problems.append((name, side['window_id'], 'action order'))
    checks = ctx['identity']['construction_checks']
    cc = {k: v['pass'] for k, v in checks.items()}
    ok = not problems and cc == {'n1': True, 'n1b': True, 'n2': True} and all(counts.get(k, 0) > 0 for k in NOISE)
    return result(ok, {'windows': counts, 'problems': problems[:5], 'n_problems': len(problems), 'construction_checks': cc},
                  {'rows': 'n1/n1b 31*L, n2 full ledger', 'batches': '[128]*q + tail', 'stream': '[20261117, exp, amp_idx, window_idx]',
                   'amp_idx': {'n1': 0, 'n1b': 0, 'n2': 1}, 'construction_checks': 'all pass', 'windows': '>0 each'})


def _action_arrays_from_sel(ctx, wid):
    meta = next(i['meta'] for i in ctx['manifest']['windows'] if i['meta']['window_id'] == wid)
    acts = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    return ([a[0] for a in acts], [a[1] for a in acts], [a[2] for a in acts])


def row_T3(ctx):
    """Count unit = saved input rows; wall includes load, edit, forward and write; r recomputes."""
    problems, obs = [], {}
    for s in ctx['throughput']['segments']:
        name = s['segment']
        seg = ctx['segments'].get(name)
        if seg is None:
            continue
        ledger_rows = sum(r['n_actions'] for r in seg['ledger'])
        timing_rows = sum(r['rows'] for r in seg['timing'])
        shard_rows = sum(x['rows'] for x in seg['shards'])
        sha_bad = sum(1 for r, x in zip(seg['ledger'], seg['shards']) if r['sha256'] != x['sha256'])
        wall = s['end_s'] - s['start_s']
        parts = sum(r['load_s'] + r['edit_s'] + r['forward_s'] + r['write_s'] for r in seg['timing'])
        r_re = ledger_rows / wall if ledger_rows else None
        obs[name] = {'saved_rows': s['saved_rows'], 'ledger_rows': ledger_rows, 'timing_rows': timing_rows, 'shard_rows': shard_rows,
                     'shard_sha_mismatch': sha_bad, 'wall_seconds': wall, 'timed_parts_seconds': parts,
                     'r_reported': s['rows_per_second'], 'r_recomputed': r_re}
        if not (s['saved_rows'] == ledger_rows == timing_rows == shard_rows) or sha_bad or parts > wall:
            problems.append(name)
        if (r_re is None) != (s['rows_per_second'] is None) or (r_re is not None and abs(r_re - s['rows_per_second']) > 1e-9 * r_re):
            problems.append(name + ':r')
    return result(not problems and bool(obs), {'segments': obs, 'problems': problems},
                  {'saved_rows': 'equal to LEDGER, TIMING and shard row counts', 'shard sha': 'equal to LEDGER',
                   'timed parts': '<= segment wall', 'r': 'saved_rows / (end_s - start_s)'})


def _handback(ctx):
    lines = ctx['handback'].splitlines()
    kv = {}
    apps = []
    for line in lines:
        if line.startswith('HB_APP '):
            apps.append(line.split()[1:])
        elif line.startswith('HB_') and '=' in line:
            k, v = line.split('=', 1)
            kv[k] = v.strip()
    return kv, apps


def row_T4(ctx):
    kv, apps = _handback(ctx)
    t = ctx['throughput']
    # HB_APP <pid> <gpu_uuid> <used_mib> <ours>: ours = yes when the process is in the measurement session (SID)
    leftover = [a for a in apps if len(a) >= 4 and a[1] == EXPECT_GPU_UUID and a[3] == 'yes']
    total = float(kv['HB_END_EPOCH']) - float(kv['HB_START_EPOCH'])
    late = [s['segment'] for s in t['segments'] if 'start_s' in s and s['start_s'] >= EXPECT_STOP_NEW]
    observed = {'total_card_seconds': total, 'stop_new_at_s': t['stop_new_at_s'], 'gpu_process_end_s': t['gpu_process_end_s'],
                'exit_code': kv.get('HB_EXIT'), 'our_processes_on_gpu_after_exit': leftover, 'segments_started_after_stop': late,
                'post_exit_gpu0_apps': [a for a in apps if len(a) >= 2 and a[1] == EXPECT_GPU_UUID]}
    ok = (total <= EXPECT_BUDGET and t['stop_new_at_s'] == EXPECT_STOP_NEW and t['gpu_process_end_s'] <= EXPECT_TIMEOUT
          and not leftover and not late and kv.get('HB_EXIT') == '0')
    return result(ok, observed, {'total_card_seconds': '<= 2700', 'stop_new_at_s': 2400, 'gpu_process_end_s': '<= 2640',
                                 'exit_code': '0', 'our_processes_on_gpu_after_exit': []})


def row_X1(ctx):
    """Every saved window's MTR natives matched exactly one label-free cache row (physical identity)."""
    bad = []
    for s in ctx['selection']['windows']:
        p = ctx['population'][s['window_id']]
        if 'failure' in p or p['match_unique'] != p['mtr_n_valid'] or p['match_zero'] or p['match_multi']:
            bad.append(s['window_id'])
    b = ctx['build']
    observed = {'prefix_windows': len(ctx['selection']['windows']), 'prefix_windows_not_uniquely_matched': len(bad),
                'population_windows_failed': b['windows_failed'], 'failure_reasons': b['failure_reasons'],
                'mtr_actions_formula_all_windows': b['mtr_actions_formula_all_windows'],
                'mtr_actions_matched_windows': b['mtr_actions_matched_windows'], 'documented_actions': b['documented_actions']}
    return result(not bad, observed, {'prefix_windows_not_uniquely_matched': 0,
                                      'count vs 3,150,786': 'reported, not a gate (dispatch section 5)'})


def row_X2(ctx):
    """Queue non-interference: launched only when GPU0 had no compute process, by the inner script whose bytes the plan binds
    (its text travelled inside the ssh_log request, which refuses any signal word)."""
    kv, _ = _handback(ctx)
    observed = {'gpu0_occupied_at_launch': kv.get('HB_GPU0_OCCUPIED_AT_LAUNCH'), 'inner_script_sha256': kv.get('HB_INNER_SHA256')}
    expected = {'gpu0_occupied_at_launch': 'no', 'inner_script_sha256': ctx['inner_sha256']}
    return result(observed == expected, observed, expected)


ROWS = {'T1a': row_T1a, 'T1b': row_T1b, 'T1c': row_T1c, 'T2a': row_T2a, 'T2b': row_T2b, 'T2c': row_T2c,
        'T3': row_T3, 'T4': row_T4, 'X1': row_X1, 'X2': row_X2}
APPLICABLE = {'real': list(ROWS), 'synthetic': ['T1b', 'T1c', 'T2a', 'T2b', 'T2c', 'T3', 'X1'],
              'format-check': ['T1a', 'T1b']}


def flip(hexstr):
    return hexstr[:-1] + ('0' if hexstr[-1] != '0' else '1')


def mutate(ctx, row):
    """Exactly one field changed per row."""
    c = copy.deepcopy({k: v for k, v in ctx.items() if not k.startswith('_')})
    c.update({k: v for k, v in ctx.items() if k.startswith('_readback')})
    if row == 'T1a':
        c['identity']['checkpoint']['checkpoint_sha256'] = flip(c['identity']['checkpoint']['checkpoint_sha256'])
        c['_ckpt_sha'] = ctx.get('_ckpt_sha')
        if '_end' in ctx:
            c['_end'] = ctx['_end']
        what = 'identity.checkpoint.checkpoint_sha256 last hex digit changed'
    elif row == 'T1b':
        c['identity']['model']['nms_source_sha256'] = flip(c['identity']['model']['nms_source_sha256'])
        what = 'identity.model.nms_source_sha256 last hex digit changed'
    elif row == 'T1c':
        w = next(iter(c['input_members']))
        c['input_members'][w] = sorted(c['input_members'][w] + ['obj_trajs_future_state.npy'])
        what = 'first input shard member list gains obj_trajs_future_state.npy'
    elif row in ('T2a', 'T2b'):
        name = 'formal' if row == 'T2a' else 'certificate'
        c['segments'][name]['shards'][0]['side']['batches'][-1] += 1
        what = '%s first shard side.batches[-1] + 1' % name
    elif row == 'T2c':
        c['segments']['n1']['shards'][0]['side']['stream'][2] = 1
        what = 'n1 first shard side.stream amp_idx 0 -> 1'
    elif row == 'T3':
        c['throughput']['segments'][0]['saved_rows'] += 1
        what = 'THROUGHPUT segments[0].saved_rows + 1'
    elif row == 'T4':
        c['handback'] += '\nHB_APP 999999 %s 1000 yes\n' % EXPECT_GPU_UUID
        what = 'handback gains one GPU1 compute app line marked as ours'
    elif row == 'X1':
        w = c['selection']['windows'][0]['window_id']
        c['population'][w]['match_multi'] = 1
        what = 'POPULATION first prefix window match_multi 0 -> 1'
    elif row == 'X2':
        c['handback'] = c['handback'].replace('HB_GPU0_OCCUPIED_AT_LAUNCH=no', 'HB_GPU0_OCCUPIED_AT_LAUNCH=yes')
        what = 'HB_GPU0_OCCUPIED_AT_LAUNCH no -> yes'
    return c, what


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--mode', choices=('real', 'synthetic', 'format-check'), required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--inputs')
    ap.add_argument('--run-config', required=True)
    ap.add_argument('--run-config-sha256', required=True)
    ap.add_argument('--handback')
    ap.add_argument('--inner-sha256', help='real mode: SHA-256 of the inner measurement script as bound by the plan')
    ap.add_argument('--record', required=True)
    ap.add_argument('--negative', action='store_true')
    a = ap.parse_args()
    record = Path(a.record)
    if record.exists():
        raise SystemExit('record exists')
    ctx = load_context(a)
    ctx['inner_sha256'] = a.inner_sha256
    if ctx['config_sha_observed'] != a.run_config_sha256:
        raise SystemExit('run config SHA differs from the argument')
    report = {'mode': a.mode, 'verifier_sha256': sha_file(Path(__file__)), 'rows': {}, 'negative': {}}
    for name in APPLICABLE[a.mode]:
        res = ROWS[name](ctx)
        report['rows'][name] = res
        print('ROW', name, 'PASS' if res['pass'] else 'FAIL', 'observed=' + json.dumps(res['observed'], sort_keys=True, default=str),
              'expected=' + json.dumps(res['expected'], sort_keys=True, default=str), flush=True)
        if a.negative:
            bad, what = mutate(ctx, name)
            neg = ROWS[name](bad)
            report['negative'][name] = {'mutation': what, 'check_failed_as_required': not neg['pass']}
            print('NEG', name, 'FAILED-AS-REQUIRED' if not neg['pass'] else 'DID-NOT-FAIL', what, flush=True)
    report['all_rows_pass'] = all(r['pass'] for r in report['rows'].values())
    report['all_negatives_fail'] = all(v['check_failed_as_required'] for v in report['negative'].values()) if a.negative else None
    record.write_text(json.dumps(report, indent=1, sort_keys=True, default=str) + '\n', encoding='utf-8')
    print('VERIFY_SUMMARY', json.dumps({'all_rows_pass': report['all_rows_pass'], 'all_negatives_fail': report['all_negatives_fail']}), flush=True)


if __name__ == '__main__':
    main()
CL829_GPU0_PAYLOAD_1_EOF
printf '%s\n' '3be465f65236f97c1edfe45e2d06c185d180f68dd9465fca835db7e913bae022  code/derived/verify_throughput_gpu0.py' | sha256sum -c -
cat > measure_gpu0.sh <<'CL829_GPU0_PAYLOAD_2_EOF'
set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput, REAL measurement on 241 GPU0 (template; fill b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97 / 0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef from the
# accepted build into a new file s9_measure_rN.sh). Run before formal ledger
# production, or earlier empty GPU0 per the owner allocation (2026-12-09). Seed-06 epoch-40 weights. 45-minute total card budget (dispatch section 2):
# in-process stop-new at 2400 s, outer timeout -k 50 2640 (TERM at 2640 s, forced end 50 s later, both < 2700 s).
# The outer part only checks and launches; the inner script does the GPU run and the handback record. No signal to any
# process other than this measurement's own timeout; GPU1 training may continue.
nvidia-smi
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fqx 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'; then echo 'STOP: GPU0 occupied'; exit 0; fi
FREE=$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES=$FREE"
if [ "$FREE" -lt 53687091200 ]; then echo "STOP: /home free space below the 50 GiB margin"; exit 0; fi
for d in real_gpu0_20261209 handback_gpu0_20261209.txt measure_inner_gpu0_20261209.sh; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
[ "$(sha256sum inputs_r2/INPUT.json | cut -d' ' -f1)" = "b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97" ] || { echo "STOP: INPUT.json differs from the bound list"; exit 0; }
[ "$(sha256sum inputs_r2/SELECTION.json | cut -d' ' -f1)" = "0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef" ] || { echo "STOP: SELECTION.json differs"; exit 0; }
cat > measure_inner_gpu0_20261209.sh <<'CL829_WOMD_INNER'
set -u
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R"
HB="$R/handback_gpu0_20261209.txt"
echo "HB_INNER_SHA256=$(sha256sum measure_inner_gpu0_20261209.sh | cut -d' ' -f1)" > "$HB"
echo "HB_START_EPOCH=$(date +%s.%N)" >> "$HB"
echo "HB_START_UTC=$(date -u -Iseconds)" >> "$HB"
echo "HB_SID=$$" >> "$HB"
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fqx 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'; then echo 'HB_GPU0_OCCUPIED_AT_LAUNCH=yes' >> "$HB"; echo 'STOP: GPU0 occupied'; exit 0; fi
echo "HB_GPU0_OCCUPIED_AT_LAUNCH=no" >> "$HB"
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits | sed 's/^/HB_GPU_BEFORE /' >> "$HB"
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits | sed 's/^/HB_APP_BEFORE /' >> "$HB"
uptime | sed 's/^/HB_LOAD_BEFORE /' >> "$HB"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f \
  PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
timeout -k 50 2640 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/womd_throughput_gpu0.py --mode real \
  --run-config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json \
  --run-config-sha256 efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548 \
  --entry-dir /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo --out real_gpu0_20261209 --epoch 40 --device cuda:0 \
  --input inputs_r2/INPUT.json --input-sha256 b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97 --selection inputs_r2/SELECTION.json --selection-sha256 0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef
RC=$?
echo "HB_EXIT=$RC" >> "$HB"
echo "HB_END_EPOCH=$(date +%s.%N)" >> "$HB"
echo "HB_END_UTC=$(date -u -Iseconds)" >> "$HB"
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits | tr -d ' ' | tr ',' ' ' | \
  while read -r pid uuid mem; do
    sid=$(ps -o sid= -p "$pid" 2>/dev/null | tr -d ' ')
    ours=no; [ "$sid" = "$$" ] && ours=yes
    echo "HB_APP $pid $uuid $mem $ours" >> "$HB"
  done
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits | sed 's/^/HB_GPU_AFTER /' >> "$HB"
uptime | sed 's/^/HB_LOAD_AFTER /' >> "$HB"
echo "HB_DONE" >> "$HB"
CL829_WOMD_INNER
echo "INNER_SHA256 $(sha256sum measure_inner_gpu0_20261209.sh | cut -d' ' -f1)"
nohup setsid bash measure_inner_gpu0_20261209.sh > logs/measure_gpu0_20261209.log 2>&1 < /dev/null &
echo "MEASURE_LAUNCHED pid=$!"
sleep 20
cat handback_gpu0_20261209.txt
tail -5 logs/measure_gpu0_20261209.log
echo S9_END
CL829_GPU0_PAYLOAD_2_EOF
printf '%s\n' 'ac35e8cc7a7f45ea34728357f38e7b785603d0fa132d4b636c36d7fd91c4afaf  measure_gpu0.sh' | sha256sum -c -
cat > verify_gpu0.sh <<'CL829_GPU0_PAYLOAD_3_EOF'
set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput: acceptance rows on the REAL measurement outputs (template; fill cbb440ba39c6f918f2e1bd1b41acbd63bd2d0f1296d8797ea183e11b6dc39cb7 with the
# inner-script digest that fill_measure.py derives from the filled s9 script, into a new file s10_verify_real_rN.sh).
# CPU only (no GPU visible), detached, after HB_DONE is in handback_gpu0_20261209.txt. Writes verify_real_gpu0_20261209.json and its log only.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
grep -q '^HB_DONE$' handback_gpu0_20261209.txt || { echo "STOP: handback not complete"; tail -5 handback_gpu0_20261209.txt; exit 0; }
for d in verify_real_gpu0_20261209.json run_verify_real_gpu0_20261209.sh logs/verify_real_gpu0_20261209.log; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
cat > run_verify_real_gpu0_20261209.sh <<'CL829_WOMD_VERIFY'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=
echo "VERIFY_REAL_START $(date -Iseconds) pid=$$"
nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/verify_throughput_gpu0.py --mode real \
  --out real_gpu0_20261209 --inputs inputs_r2 \
  --run-config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json \
  --run-config-sha256 efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548 \
  --handback handback_gpu0_20261209.txt --inner-sha256 b83cac45523f38c95486bf5dc20411dd676c070bc5346474312b266bd3721d47 --record verify_real_gpu0_20261209.json --negative
echo "VERIFY_REAL_EXIT $? $(date -Iseconds)"
CL829_WOMD_VERIFY
echo "RUN_VERIFY_REAL_SHA256 $(sha256sum run_verify_real_gpu0_20261209.sh | cut -d' ' -f1)"
nohup setsid bash run_verify_real_gpu0_20261209.sh > logs/verify_real_gpu0_20261209.log 2>&1 < /dev/null &
echo "VERIFY_LAUNCHED pid=$!"
sleep 5
cat logs/verify_real_gpu0_20261209.log
echo S10_END
CL829_GPU0_PAYLOAD_3_EOF
printf '%s\n' '40674b338f47a0eb25c5cece2e199a3def7f8f2bef71d17a750b8dd684d31bf8  verify_gpu0.sh' | sha256sum -c -
bash measure_gpu0.sh
