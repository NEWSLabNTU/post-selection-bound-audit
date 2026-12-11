"""Follow-up 1, item 1 (4)d / (5): native pl.Trainer run (native_ref.py train) against the wrapper's explicit loop (train_wrapper.py --keep-epoch-states), same subset, seed, numeric settings and sampler.
Compared bit for bit: the loss of every step, the learning rate of every epoch (during / after the scheduler step), parameters and optimizer state at every epoch end.
Also reported: the order of every epoch, scheduler state, post-clip gradient norm of every step, and (information only) the random generator states at every epoch end.
usage: python compare_native.py <native_dir> <wrapper_dir> <out.json>"""
import os, sys
sys.dont_write_bytecode = True
os.environ['CUDA_VISIBLE_DEVICES'] = ''
import json, struct
from pathlib import Path
import numpy as np, torch
N, W, OUTF = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
jl = lambda p: [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
unhex = lambda h: struct.unpack('>f', bytes.fromhex(h))[0]
def beq(a, b): return a.dtype == b.dtype and a.shape == b.shape and a.detach().cpu().numpy().tobytes() == b.detach().cpu().numpy().tobytes()

def cmp_state(a, b, where, diffs, maxd):
    """nested state comparison; records differing locations and the largest absolute difference of floating tensors"""
    if torch.is_tensor(a) or torch.is_tensor(b):
        if not (torch.is_tensor(a) and torch.is_tensor(b) and a.dtype == b.dtype and a.shape == b.shape): diffs.append(where + ': dtype/shape'); return
        if not beq(a, b):
            diffs.append(where); d = (a.double() - b.double()).abs().max().item() if a.is_floating_point() else float((a != b).sum()); maxd[0] = max(maxd[0], d)
    elif isinstance(a, dict) and isinstance(b, dict):
        if list(a.keys()) != list(b.keys()): diffs.append(where + f': keys {sorted(set(map(str, a)) ^ set(map(str, b)))[:6]}')
        else: [cmp_state(a[k], b[k], f'{where}.{k}', diffs, maxd) for k in a]
    elif isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if len(a) != len(b): diffs.append(where + ': length')
        else: [cmp_state(x, y, f'{where}[{i}]', diffs, maxd) for i, (x, y) in enumerate(zip(a, b))]
    elif isinstance(a, float) and isinstance(b, float):
        if struct.pack('>d', a) != struct.pack('>d', b): diffs.append(where); maxd[0] = max(maxd[0], abs(a - b))
    elif isinstance(a, np.ndarray) and isinstance(b, np.ndarray):
        if not (a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()): diffs.append(where)
    elif type(a) != type(b) or a != b: diffs.append(where)

ns, ws = jl(N / 'steps.jsonl'), jl(W / 'steps.jsonl'); ne, we = jl(N / 'epochs.jsonl'), jl(W / 'epochs.jsonl'); no, wo = jl(N / 'order.jsonl'), jl(W / 'order.jsonl')
nm, wm = json.loads((N / 'run_meta.json').read_text()), json.loads((W / 'run_meta.json').read_text())
res = dict(native=str(N), wrapper=str(W), steps=dict(native=len(ns), wrapper=len(ws)), epochs=dict(native=len(ne), wrapper=len(we)))
first = None
def note(kind, where, detail):
    global first
    if first is None: first = dict(item=kind, where=where, detail=detail)

# ---- preconditions that must be equal for the comparison to mean anything
pre = dict(order_sha_equal=nm['order_sha'] == wm['order_sha'], train_samples_equal=nm['train_samples'] == wm['train_samples'], steps_per_epoch_equal=nm['steps_per_epoch'] == wm['steps_per_epoch'],
           numeric_state_equal=nm['numeric_state_at_train_start'] == wm['numeric_state_at_train_start'], numeric_state=wm['numeric_state_at_train_start'],
           sampler_native=nm['loader']['sampler'], sampler_wrapper=wm['loader']['sampler'], sampler_equal=nm['loader']['sampler'] == wm['loader']['sampler'],
           batch_size=(nm['loader']['batch_size'], wm['batch_size']), optim_equal=nm['optim'] == wm['optim'], optim=wm['optim'], parameters=(nm['parameters'], wm['parameters']),
           wrapper_code_equal={k: nm['code_sha256'].get(k) == v for k, v in wm['code_sha256'].items()}, wrapper_code_sha256=wm['code_sha256'], native_ref_sha256=nm['code_sha256'].get('native_ref.py'))
res['preconditions'] = pre
# ---- order of every epoch
od = [i for i, (a, b) in enumerate(zip(no, wo)) if (a['sampler_set_epoch'], a['indices']) != (b['sampler_set_epoch'], b['indices'])]
res['order'] = dict(epochs_compared=min(len(no), len(wo)), identical=(len(no) == len(wo) and not od), first_differing_epoch=(no[od[0]]['epoch'] if od else None), native_set_epoch_values=[r['sampler_set_epoch'] for r in no],
                    wrapper_set_epoch_values=[r['sampler_set_epoch'] for r in wo], ids_sha_equal=all(a['order_ids_sha256'] == b['order_ids_sha256'] for a, b in zip(ne, we)),
                    distinct_orders_native=len({a['order_indices_sha256'] for a in ne}))
if od: note('order', f"epoch {no[od[0]]['epoch']}", 'index sequence differs')
# ---- loss of every step
ld = [i for i, (a, b) in enumerate(zip(ns, ws)) if a['loss_hex'] != b['loss_hex']]; lmax = max([abs(unhex(a['loss_hex']) - unhex(b['loss_hex'])) for a, b in zip(ns, ws)] or [0.0])
res['step_loss'] = dict(compared=min(len(ns), len(ws)), identical=(len(ns) == len(ws) and not ld), differing_steps=len(ld), first_differing=(dict(epoch=ns[ld[0]]['epoch'], global_step=ns[ld[0]]['global_step'], native=unhex(ns[ld[0]]['loss_hex']), wrapper=unhex(ws[ld[0]]['loss_hex'])) if ld else None),
                        max_abs_difference=lmax, counters_equal=all((a['epoch'], a['global_step'], a['batch']) == (b['epoch'], b['global_step'], b['batch']) for a, b in zip(ns, ws)), all_finite=all(np.isfinite(unhex(a['loss_hex'])) and np.isfinite(unhex(b['loss_hex'])) for a, b in zip(ns, ws)))
if ld: note('step loss', f"epoch {ns[ld[0]]['epoch']} global_step {ns[ld[0]]['global_step']}", f"max abs difference over all steps {lmax}")
gd = [i for i, (a, b) in enumerate(zip(ns, ws)) if a['grad_norm_post_hex'] != b['grad_norm_post_hex']]
res['step_post_clip_grad_norm'] = dict(identical=not gd, differing_steps=len(gd), max_abs_difference=max([abs(unhex(a['grad_norm_post_hex']) - unhex(b['grad_norm_post_hex'])) for a, b in zip(ns, ws)] or [0.0]),
                                       first_differing=(dict(epoch=ns[gd[0]]['epoch'], global_step=ns[gd[0]]['global_step']) if gd else None))
# ---- learning rate of every epoch
keys = ['lr_during', 'lr_after_scheduler_step', 'scheduler_last_epoch', 'scheduler_step_count', 'param_groups']
lrd = [(a['epoch'], k) for a, b in zip(ne, we) for k in keys if a[k] != b[k]]
res['epoch_lr'] = dict(compared=min(len(ne), len(we)), identical=(len(ne) == len(we) and not lrd), differences=lrd[:5], lr_during_by_epoch={a['epoch']: a['lr_during'] for a in ne}, lr_after_step_by_epoch={a['epoch']: a['lr_after_scheduler_step'] for a in ne},
                       lr_step_per_step_equal=all(a['lr'] == b['lr'] for a, b in zip(ns, ws)), optimizer_state_devices_equal=all(a['optimizer_state_devices'] == b['optimizer_state_devices'] for a, b in zip(ne, we)))
if lrd: note('epoch lr', f'epoch {lrd[0][0]}', lrd[0][1])
# ---- parameters / optimizer state / scheduler state at every epoch end (+ generator states, information only)
per = []; rng_info = []
for a in ne:
    e = a['epoch']; fa, fb = N / f'state_epoch_{e:03d}.pt', W / f'state_epoch_{e:03d}.pt'
    if not (fa.exists() and fb.exists()): per.append(dict(epoch=e, missing=True)); continue
    A = torch.load(fa, map_location='cpu', weights_only=False); B = torch.load(fb, map_location='cpu', weights_only=False); row = dict(epoch=e)
    for part in ('model', 'optimizer', 'scheduler'):
        d = []; m = [0.0]; cmp_state(A[part], B[part], part, d, m); row[part] = dict(identical=not d, differing=len(d), first=(d[0] if d else None), max_abs_difference=m[0])
        fin = all(bool(torch.isfinite(t).all()) for t in (A[part].values() if part == 'model' else []) if torch.is_tensor(t) and t.is_floating_point()); row[part]['finite_native'] = fin if part == 'model' else None
    row['model_keys'] = len(A['model']); row['sha_fields_equal'] = (a['model_sha256'], a['optimizer_state_sha256']) == (we[e - 1]['model_sha256'], we[e - 1]['optimizer_state_sha256'])
    d = []; cmp_state(A['rng'], B['rng'], 'rng', d, [0.0]); rng_info.append(dict(epoch=e, python=not any(x.startswith('rng.python') for x in d), numpy=not any(x.startswith('rng.numpy') for x in d), torch_cpu=not any(x.startswith('rng.torch') for x in d), cuda=not any(x.startswith('rng.cuda') for x in d)))
    per.append(row)
    for part in ('model', 'optimizer'):
        if not row[part]['identical']: note(f'epoch-end {part}', f'epoch {e}', f"{row[part]['first']}; max abs difference {row[part]['max_abs_difference']}")
res['epoch_end_state'] = dict(epochs_compared=len(per), parameters_identical_every_epoch=all(r.get('model', {}).get('identical') for r in per), optimizer_state_identical_every_epoch=all(r.get('optimizer', {}).get('identical') for r in per),
                              scheduler_state_identical_every_epoch=all(r.get('scheduler', {}).get('identical') for r in per), max_abs_difference=dict(parameters=max([r['model']['max_abs_difference'] for r in per if 'model' in r] or [0.0]),
                              optimizer_state=max([r['optimizer']['max_abs_difference'] for r in per if 'optimizer' in r] or [0.0])), per_epoch=per)
res['generator_states_at_epoch_end_information_only'] = rng_info
req = [res['step_loss']['identical'], res['epoch_lr']['identical'], res['epoch_end_state']['parameters_identical_every_epoch'], res['epoch_end_state']['optimizer_state_identical_every_epoch']]
res['required_items_bitwise_identical'] = all(req) and len(ne) == len(we) == len(per) and not any(r.get('missing') for r in per); res['first_difference'] = first
res['crossed_lr_decay'] = any(a['lr_after_scheduler_step'] != a['lr_during'] for a in ne)
OUTF.write_text(json.dumps(res, indent=1)); print(json.dumps({k: v for k, v in res.items() if k not in ('epoch_end_state', 'preconditions', 'generator_states_at_epoch_end_information_only')}, indent=0)[:3000])
print('EPOCH_END', json.dumps({k: v for k, v in res['epoch_end_state'].items() if k != 'per_epoch'})); print('RNG', json.dumps(rng_info)); print('PRE', json.dumps({k: v for k, v in pre.items() if k not in ('optim', 'numeric_state', 'wrapper_code_sha256')}))
