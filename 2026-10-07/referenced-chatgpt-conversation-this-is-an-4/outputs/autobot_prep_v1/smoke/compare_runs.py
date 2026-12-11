"""Item 10(4)(5): finiteness, then strict bit-for-bit comparison of state CONTENT between two runs (not file bytes).
usage: python compare_runs.py <runX> <runY> <out.json>"""
import os, sys
sys.dont_write_bytecode = True
os.environ['CUDA_VISIBLE_DEVICES'] = ''
import json, struct, subprocess
from pathlib import Path
import numpy as np, torch
X, Y, OUTF = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); HERE = Path(__file__).resolve().parent
EXEMPT = ['run_meta.json: machine_fields.hostname', 'run_meta.json: machine_fields.pid', 'run_meta.json: machine_fields.run_dir', 'run_meta.json: machine_fields.started_utc', 'run_meta.json: machine_fields.argv',
          'run_meta_resume_e*.json (exists only for a resumed run; its non-machine fields are compared with run_meta.json except resumed_from_epoch)', 'timing.json / timing_resume.json: every field (seconds, peak memory)',
          'file paths, file modification times and file bytes of *.pt / *.npz (state CONTENT is compared instead)', 'stdout logs']
diffs = []; checks = {}
def note(where, what):
    diffs.append(dict(where=where, what=what))
def beq(a, b): return a.dtype == b.dtype and a.shape == b.shape and a.detach().cpu().numpy().tobytes() == b.detach().cpu().numpy().tobytes()
def cmp_obj(a, b, where):
    if torch.is_tensor(a) or torch.is_tensor(b):
        if not (torch.is_tensor(a) and torch.is_tensor(b) and beq(a, b)): note(where, 'tensor differs')
    elif isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        if not (isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()): note(where, 'array differs')
    elif isinstance(a, dict) and isinstance(b, dict):
        if list(a.keys()) != list(b.keys()): note(where, 'keys differ')
        else: [cmp_obj(a[k], b[k], f'{where}.{k}') for k in a]
    elif isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if type(a) != type(b) or len(a) != len(b): note(where, 'sequence type/length differs')
        else: [cmp_obj(u, v, f'{where}[{i}]') for i, (u, v) in enumerate(zip(a, b))]
    elif isinstance(a, float) and isinstance(b, float):
        if struct.pack('>d', a) != struct.pack('>d', b): note(where, 'float differs')
    elif type(a) != type(b) or a != b: note(where, f'value differs')
def finite(o):
    if torch.is_tensor(o): return bool(torch.isfinite(o).all()) if o.is_floating_point() else True
    if isinstance(o, np.ndarray): return bool(np.isfinite(o).all()) if o.dtype.kind == 'f' else True
    if isinstance(o, dict): return all(finite(v) for v in o.values())
    if isinstance(o, (list, tuple)): return all(finite(v) for v in o)
    if isinstance(o, float): return bool(np.isfinite(o))
    return True
unhex = lambda h: struct.unpack('>f', bytes.fromhex(h))[0]
def load_run(r):
    steps = [json.loads(l) for l in (r / 'steps.jsonl').read_text().splitlines() if l.strip()]; ev = [json.loads(l) for l in (r / 'eval_history.jsonl').read_text().splitlines() if l.strip()]
    cks = {p.name: torch.load(p, map_location='cpu', weights_only=False) for p in sorted(r.glob('ckpt_epoch_*.pt')) + [r / 'last.pt']}
    npz = {p.name: dict(np.load(p)) for p in sorted(r.glob('eval_epoch_*.npz'))}
    eps = [json.loads(l) for l in (r / 'epochs.jsonl').read_text().splitlines() if l.strip()]
    return dict(steps=steps, eval=ev, ckpts=cks, npz=npz, epochs=eps, meta=json.loads((r / 'run_meta.json').read_text()), resume=[json.loads(p.read_text()) for p in sorted(r.glob('run_meta_resume_e*.json'))])
A, B = load_run(X), load_run(Y)
# ---- a0: finiteness first (both runs); identical NaNs would NOT count as agreement
fin = {}
for name, R in [('X', A), ('Y', B)]:
    fin[name] = dict(step_losses=all(np.isfinite(unhex(s['loss_hex'])) for s in R['steps']), step_grad_norms=all(np.isfinite(unhex(s['grad_norm_pre_hex'])) and np.isfinite(unhex(s['grad_norm_post_hex'])) for s in R['steps']),
                     checkpoint_params=all(finite(c['model']) for c in R['ckpts'].values()), optimizer_state=all(finite(c['optimizer']) for c in R['ckpts'].values()),
                     eval_predictions=all(finite(v['traj']) and finite(v['prob']) for v in R['npz'].values()), eval_metrics=all(finite([e['top1_ADE'], e['minADE6']]) for e in R['eval']))
all_finite = all(all(v.values()) for v in fin.values())
if all_finite:
    # ---- per-step training loss / gradient norms / lr / counters
    if len(A['steps']) != len(B['steps']): note('steps.jsonl', f"length {len(A['steps'])} vs {len(B['steps'])}")
    for i, (s, t) in enumerate(zip(A['steps'], B['steps'])):
        if s != t: note(f"steps.jsonl record {i} (epoch {s['epoch']}, global_step {s['global_step']})", 'fields differ: ' + ','.join(k for k in s if s[k] != t.get(k))); break
    cmp_obj(A['epochs'], B['epochs'], 'epochs.jsonl')                                # per-epoch lr before / after the scheduler step, scheduler counters, parameter-group hyper-parameters
    # ---- evaluation records (all fields are deterministic) and per-window predictions
    cmp_obj(A['eval'], B['eval'], 'eval_history.jsonl')
    if list(A['npz']) != list(B['npz']): note('eval npz', 'file set differs')
    else: [cmp_obj(A['npz'][k], B['npz'][k], k) for k in A['npz']]
    # ---- checkpoints at every evaluation epoch + final: parameters, optimizer, scheduler, RNG states, counters, eval history
    if list(A['ckpts']) != list(B['ckpts']): note('checkpoints', f"file set differs {list(A['ckpts'])} vs {list(B['ckpts'])}")
    else:
        for k in A['ckpts']:
            for part in ['model', 'optimizer', 'scheduler', 'rng', 'epoch', 'global_step', 'eval_history', 'order_sha', 'model_kind', 'lr_after_epoch']: cmp_obj(A['ckpts'][k][part], B['ckpts'][k][part], f'{k}:{part}')
    # ---- run metadata except the listed machine fields
    NOCMP = ('machine_fields', 'resumed_from_epoch', 'resume_state')
    ma = {k: v for k, v in A['meta'].items() if k not in NOCMP}; mb = {k: v for k, v in B['meta'].items() if k not in NOCMP}; cmp_obj(ma, mb, 'run_meta.json')
    for p in sorted(Y.glob('run_meta_resume_e*.json')):
        mr = {k: v for k, v in json.loads(p.read_text()).items() if k not in NOCMP}; cmp_obj(ma, mr, p.name)
    # ---- selection script result
    sel = []
    for r in (X, Y):
        subprocess.run([sys.executable, '-B', str(HERE.parent / 'impl/metrics.py'), str(r / 'eval_history.jsonl'), str(r / 'selection.json')], check=True, stdout=subprocess.DEVNULL); sel.append(json.loads((r / 'selection.json').read_text()))
    cmp_obj(sel[0], sel[1], 'selection.json'); checks['selected_epoch'] = sel[0]['selected_epoch']; checks['selection_members'] = sel[0].get('members')
    # ---- functional checks (item 10(5)) on run X
    st = A['steps']; lr_by_epoch = {}
    for s in st: lr_by_epoch.setdefault(s['epoch'], set()).add(tuple(s['lr']))
    lr0 = st[0]['lr'][0]; thr_ok = all(s['post_le_threshold'] for s in st)
    checks.update(steps=len(st), epochs=max(s['epoch'] for s in st), params_updated_every_step=all(s['params_updated'] for s in st), steps_clipped=sum(s['clipped'] for s in st), post_clip_norm_le_5_every_step=thr_ok,
                  clipped_steps_post_norm_equals_5=all(abs(unhex(s['grad_norm_post_hex']) - 5.0) < 1e-3 for s in st if s['clipped']), unclipped_steps_norm_unchanged=all(s['grad_norm_pre_hex'] == s['grad_norm_post_hex'] or abs(unhex(s['grad_norm_pre_hex']) - unhex(s['grad_norm_post_hex'])) < 1e-4 * max(1.0, unhex(s['grad_norm_pre_hex'])) for s in st if not s['clipped']),
                  max_pre_clip_norm=max(unhex(s['grad_norm_pre_hex']) for s in st), one_lr_per_epoch=all(len(v) == 1 for v in lr_by_epoch.values()),
                  lr_schedule_ok=all(abs(next(iter(lr_by_epoch[e]))[0] - lr0 * (0.5 ** sum(e - 1 >= m for m in [10, 20, 30, 40, 50]))) < 1e-15 for e in lr_by_epoch), lr_by_epoch={e: next(iter(v))[0] for e, v in lr_by_epoch.items()},
                  eval_epochs=[e['epoch'] for e in A['eval']], eval_mode_and_batch1=all(e['eval_mode_during'] and e['batch_size'] == 1 for e in A['eval']), train_mode_restored=all(e['train_mode_restored'] for e in A['eval']), eval_does_not_change_params=all(e['params_unchanged'] for e in A['eval']),
                  eval_windows=[e['windows'] for e in A['eval']])
    # ---- optimizer / scheduler checks (version-compatibility adaptation): parameter groups, the decay boundary at epoch 10, the state after resume
    ep = {e['epoch']: e for e in A['epochs']}; od = A['meta']['optim']; g0 = od['param_groups']
    checks['optim'] = dict(optimizer_type=od['optimizer_type'], scheduler_type=od['scheduler_type'], optimizer_defaults=od['optimizer_defaults'], milestones=od['milestones'], gamma=od['gamma'], interval=od['interval'], frequency=od['frequency'],
                           param_groups=len(g0), group_tensors=[g['tensors'] for g in g0], group_elements=[g['elements'] for g in g0], all_parameters_in_groups=sum(g['elements'] for g in g0) == A['meta']['parameters'], compat=A['meta'].get('optim_compat'),
                           param_groups_constant_over_epochs=all(e['param_groups'] == len(g0) for e in A['epochs']),
                           lr_epochs_1_to_10_equal_initial=all(ep[e]['lr_during'] == [lr0] for e in range(1, 11)), lr_after_step_of_epoch_9=ep[9]['lr_after_scheduler_step'], lr_after_step_of_epoch_10=ep[10]['lr_after_scheduler_step'],
                           lr_during_epoch_11=ep[11]['lr_during'], decay_boundary_ok=(ep[9]['lr_after_scheduler_step'] == [lr0] and ep[10]['lr_during'] == [lr0] and ep[10]['lr_after_scheduler_step'] == [lr0 * 0.5] and ep[11]['lr_during'] == [lr0 * 0.5]),
                           scheduler_last_epoch_equals_epoch=all(e['scheduler_last_epoch'] == e['epoch'] for e in A['epochs']))
    if B['resume']:
        rs = B['resume'][0]['resume_state']; e7 = ep[rs['epoch']]
        checks['resume'] = dict(resumed_from_epoch=rs['epoch'], global_step=rs['global_step'], lr_after_load=rs['lr'], scheduler_last_epoch_after_load=rs['scheduler_last_epoch'], scheduler_step_count_after_load=rs['scheduler_step_count'],
                                equals_uninterrupted_run_at_same_epoch=(rs['lr'] == e7['lr_after_scheduler_step'] and rs['scheduler_last_epoch'] == e7['scheduler_last_epoch'] and rs['scheduler_step_count'] == e7['scheduler_step_count']
                                                                        and [g['hyper'] for g in rs['optim']['param_groups']] == e7['group_hyper'] and len(rs['optim']['param_groups']) == e7['param_groups']),
                                types_and_settings_equal=all(rs['optim'][k] == od[k] for k in ['optimizer_type', 'scheduler_type', 'optimizer_defaults', 'milestones', 'gamma', 'interval', 'frequency', 'base_lrs']),
                                group_sizes_equal=[(g['tensors'], g['elements']) for g in rs['optim']['param_groups']] == [(g['tensors'], g['elements']) for g in g0],
                                restore_checks_in_resumed_process=rs.get('restore'), optimizer_state_devices_equal_uninterrupted_run=(rs['restore']['optimizer_state'] == e7['optimizer_state_devices']))
# ---- code identity: SHA256 of the code / configuration files recorded by every process at its start
code = [A['meta'].get('code_sha256'), B['meta'].get('code_sha256')] + [r.get('code_sha256') for r in A['resume'] + B['resume']]
checks['code_sha256_at_start'] = code[0]; checks['code_identical_in_all_processes_of_both_runs'] = all(c is not None and c == code[0] for c in code); checks['processes_checked'] = len(code)
if not checks['code_identical_in_all_processes_of_both_runs']: note('run_meta*.json:code_sha256', 'code files differ between processes')
res = dict(run_X=str(X), run_Y=str(Y), finiteness=fin, all_finite=all_finite, compared=all_finite, bitwise_identical=(all_finite and not diffs), first_difference=(diffs[0] if diffs else None), differences=len(diffs), exempt_fields=EXEMPT, functional_checks_run_X=checks)
OUTF.write_text(json.dumps(res, indent=1)); print(json.dumps({k: v for k, v in res.items() if k not in ('exempt_fields',)})[:1800])
