"""Native SkillFormer topology, explicit FP32 training loop and runtime gates."""
import dataclasses
import hashlib
import importlib
import math
import os
from pathlib import Path
import random
import sys
import time
import numpy as np
from .common import checked, digest, fresh_output, load, require, save, sha, signed
from .protocol import verify_prepared


def environment(contract, device):
    # Must precede CUDA initialization (also set by __main__ and shell script).
    os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
    import torch
    import pytorch_lightning as pl
    require(torch.cuda.is_available() and str(device).startswith('cuda:'),
            'GPU unavailable. Enable GPU mode, then rerun smoke; CPU training is not this protocol.')
    torch.cuda.set_device(torch.device(device))
    torch.set_num_threads(8)
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    runtime = {'python_major_minor': '%s.%s' % sys.version_info[:2], 'numpy': np.__version__,
               'torch': torch.__version__, 'lightning': pl.__version__, 'cuda_runtime': torch.version.cuda,
               'GPU': torch.cuda.get_device_name(), 'device': str(device),
               'threads': torch.get_num_threads(), 'CUBLAS_WORKSPACE_CONFIG': os.environ['CUBLAS_WORKSPACE_CONFIG'],
               'deterministic': True, 'TF32': False}
    for key, value in contract['runtime_expected'].items():
        require(runtime[key] == value, 'Runtime differs: %s = %s (expected %s)' % (key, runtime[key], value))
    return torch, runtime


def set_seed(seed):
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def native_modules(contract):
    project = Path(contract['native']['project']).resolve()
    require('Wayformer' not in sys.modules, 'Native project must be loaded in a fresh process')
    sys.path.insert(0, str(project))
    module = importlib.import_module('Wayformer.wayformer')
    cfgmod = importlib.import_module('Wayformer.wayformer_config')
    require(Path(module.__file__).resolve() == project / 'Wayformer' / 'wayformer.py', 'Wrong native model import')
    require(Path(cfgmod.__file__).resolve() == project / 'Wayformer' / 'wayformer_config.py', 'Wrong config import')
    require(cfgmod.config.USE_HISTORY is False and cfgmod.config.NUM_HEADS == 2,
            'Native module-global history/head settings differ')
    return module.WayformerPL, cfgmod.config


def native_config(contract, config_class, directory):
    raw = load(contract['template_config'])
    fields = {f.name for f in dataclasses.fields(config_class)}
    values = {k: v for k, v in raw.items() if k in fields}
    t = contract['training']
    values.update(exp_name='controlled_seed_mini', output_dir=str(directory / 'native_output'),
                  temp_file_dir=str(directory / 'native_temp'), NUM_AGENTS=19, USE_HISTORY=False,
                  DIM_T=20, pred_horizon=30, do_train=True, do_eval=False, do_test=False,
                  batch_size=16, data_workers=0, max_epochs=70, learning_rate=t['learning_rate'],
                  use_z_norm=True, vae_weight_path=contract['native']['vae'],
                  z_stats_path=contract['native']['z_stats'])
    require(set(values) <= fields, 'Native config schema cannot represent the frozen settings')
    cfg = config_class(**values)
    require(cfg.NUM_HEADS == 2, 'Native unannotated NUM_HEADS default differs')
    cfg.traj_loss_weight = t['trajectory_loss_weight']
    # Do not inherit the unused stale local path in template vae_ckpt_path.
    if hasattr(cfg, 'vae_ckpt_path'):
        cfg.vae_ckpt_path = contract['native']['vae']
    return cfg


def state_hash(state):
    h = hashlib.sha256()
    for name, tensor in sorted(state.items()):
        a = tensor.detach().cpu().contiguous().numpy()
        h.update(digest({'name': name, 'shape': list(a.shape), 'dtype': a.dtype.str}).encode())
        h.update(a.tobytes())
    return h.hexdigest()


def predictor_hash(model):
    return state_hash({k: v for k, v in model.state_dict().items() if not k.startswith('model.decoder.vae.')})


def frozen_hash(model):
    return state_hash(model.model.decoder.vae.state_dict())


def init_model(contract, model_class, cfg_class, directory, seed, device):
    import torch
    set_seed(seed)
    cfg = native_config(contract, cfg_class, directory)
    model = model_class(cfg)
    original = torch.load(contract['native']['vae'], map_location='cpu', weights_only=False)
    model.model.decoder.vae.load_state_dict(original, strict=True)
    model.model.decoder.vae.requires_grad_(False)
    model.model.decoder.vae.eval()
    require(frozen_hash(model) == state_hash(original), 'VAE not restored after native initializer')
    stats = torch.load(contract['native']['z_stats'], map_location='cpu', weights_only=False)
    require(stats['mean'].numel() == stats['std'].numel() == 8 and torch.isfinite(stats['mean']).all()
            and torch.isfinite(stats['std']).all() and (stats['std'] >= 0).all()
            and stats['mean'].dtype == stats['std'].dtype == torch.float32,
            'Invalid or non-FP32 frozen z statistics')
    require(torch.equal(model.model.z_mean.cpu(), stats['mean'].cpu())
            and torch.equal(model.model.z_std.cpu(), stats['std'].cpu()), 'Native z buffers differ')
    model.to(device)
    require(all(p.dtype == torch.float32 for p in model.parameters()), 'Model parameters must be FP32')
    return model


def check_frozen(model, expected):
    import torch
    vae = model.model.decoder.vae
    require(not vae.training and not any(p.requires_grad or p.grad is not None for p in vae.parameters()),
            'VAE changed mode/trainability or acquired gradients')
    current = dict(vae=frozen_hash(model), mean=state_hash({'mean': model.model.z_mean}),
                   std=state_hash({'std': model.model.z_std}))
    require(current == expected, 'Shared frozen VAE/z state changed during training')
    require(torch.stack([torch.isfinite(p).all() for p in model.parameters()]).all(), 'Nonfinite model state')


def frozen_record(model):
    return dict(vae=frozen_hash(model), mean=state_hash({'mean': model.model.z_mean}),
                std=state_hash({'std': model.model.z_std}))


def train_mode(model):
    model.train()
    # Enforce even when the native .train implementation changes; source hash remains checked.
    model.model.decoder.vae.eval()
    require(not any(p.requires_grad for p in model.model.decoder.vae.parameters()), 'VAE is trainable')


def loss_parts(model, batch):
    import torch
    from torch.nn import functional as F
    net = model.model
    z = net.regress_skill(batch, model.device)
    mu = net.encode_gt_skill(batch, model.device)  # native @no_grad posterior means
    require(not mu.requires_grad, 'Ground-truth skill target must be detached')
    gt = torch.as_tensor(np.asarray([x['labels'] for x in batch]), device=model.device,
                         dtype=torch.float32)[..., :2]
    pred = net.decoder.decode(z)  # preserve the path through frozen weights to z
    require(pred.shape == gt.shape == (len(batch), 30, 2) and z.shape == (len(batch), 8),
            'Native prediction shape differs')
    std = net.z_std.clamp(min=1e-4)
    skill = F.mse_loss((z - net.z_mean) / std, (mu - net.z_mean) / std)
    trajectory = F.smooth_l1_loss(pred, gt, beta=1.)
    total = skill + 2. * trajectory
    require(torch.isfinite(total), 'Nonfinite loss')
    distances = torch.linalg.vector_norm(pred - gt, dim=-1)
    metrics = dict(loss=total.detach().item(), skill_loss=skill.detach().item(),
                   trajectory_loss=trajectory.detach().item(), ADE=distances.detach().mean().item(),
                   FDE=distances.detach()[:, -1].mean().item())
    return total, trajectory, z, metrics


def optimizers(model, contract):
    import torch
    t = contract['training']
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                 lr=t['learning_rate'], weight_decay=t['weight_decay'], eps=t['adam_eps'])
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, **t['scheduler_kwargs'])
    return optimizer, scheduler


def batches(data, order, size=16):
    for start in range(0, len(order), size):
        yield [data[int(i)] for i in order[start:start + size]]


def evaluate(model, data):
    import torch
    model.eval()
    totals = {}
    with torch.no_grad():
        for batch in batches(data, range(len(data))):
            _, _, _, metrics = loss_parts(model, batch)
            for key, value in metrics.items():
                totals[key] = totals.get(key, 0.) + value * len(batch)
    return {k: v / len(data) for k, v in totals.items()}


def update(model, batch, optimizer, contract, probe=False):
    import torch
    optimizer.zero_grad(set_to_none=True)
    loss, trajectory, z, metrics = loss_parts(model, batch)
    if probe:
        z_grad = torch.autograd.grad(trajectory, z, retain_graph=True)[0]
        require(torch.isfinite(z_grad).all() and z_grad.abs().sum() > 0,
                'Frozen decoder blocks trajectory gradients to predicted z')
    loss.backward()
    grads = [(k, p.grad) for k, p in model.named_parameters() if p.requires_grad and p.grad is not None]
    require(grads, 'Missing predictor gradients')
    if probe:
        require(torch.stack([torch.isfinite(g).all() for _, g in grads]).all(), 'Nonfinite predictor gradients')
        for prefix in ('model.encoder.', 'model.decoder.'):
            active = [g.abs().sum() > 0 for k, g in grads if k.startswith(prefix)]
            require(active and torch.stack(active).any(), 'No active nonzero gradient: ' + prefix)
    # The nonfinite aggregate norm check rejects NaN/Inf on every production update.
    norm = torch.nn.utils.clip_grad_norm_([p for p in model.parameters() if p.requires_grad],
                                       contract['training']['clip_grad_norm'], error_if_nonfinite=True)
    optimizer.step()
    metrics['gradient_norm_before_clip'] = float(norm)
    return metrics


def rng_state(generator):
    import torch
    return {'python': random.getstate(), 'numpy': np.random.get_state(), 'torch': torch.get_rng_state(),
            'cuda': torch.cuda.get_rng_state_all(), 'shuffle': generator.get_state()}


def restore_rng(state, generator):
    import torch
    random.setstate(state['python'])
    np.random.set_state(state['numpy'])
    torch.set_rng_state(state['torch'].cpu())
    torch.cuda.set_rng_state_all([x.cpu() for x in state['cuda']])
    generator.set_state(state['shuffle'].cpu())


def checkpoint(model, optimizer, scheduler, contract, runtime, seed, epochs_done,
               generator, initial_hash, history):
    import pytorch_lightning as pl
    return {'state_dict': model.state_dict(), 'hyper_parameters': {'config': model.config},
            'pytorch-lightning_version': pl.__version__, 'epoch': epochs_done - 1,
            'global_step': epochs_done * contract['training']['updates_per_epoch'],
            'controlled_training': {'contract_signature': contract['signature'], 'runtime': runtime,
                                    'seed': seed, 'completed_epochs': epochs_done,
                                    'initial_predictor_sha256': initial_hash, 'history': history},
            'optimizer_states': [optimizer.state_dict()], 'lr_schedulers': [scheduler.state_dict()],
            'controlled_rng': rng_state(generator)}


def save_checkpoint(path, value):
    import torch
    tmp = Path(path).with_suffix('.ckpt.partial')
    torch.save(value, tmp)
    tmp.replace(path)


def roundtrip(path, model, batch, contract, device):
    import torch
    from diagnostics.model import FrozenSkillFormer
    unlabeled = [{k: x[k] for k in ('agents', 'matrix', 'token')} for x in batch]
    # Compare identical inference states, not trainable-eval vs frozen-eval kernels.
    # Restore every flag even if loading or a gate fails; this never freezes training.
    parameter_flags = [(p, p.requires_grad) for p in model.parameters()]
    module_flags = [(m, m.training) for m in model.modules()]
    restored = None
    try:
        model.eval()
        model.requires_grad_(False)
        with torch.inference_mode():
            before = model.model.predict(unlabeled, model.device)
        restored = FrozenSkillFormer(str(path), device=device, vae_weights=contract['native']['vae'],
                                     z_stats=contract['native']['z_stats'])
        left, right = model.state_dict(), restored.pl.state_dict()
        require(set(left) == set(right), 'Checkpoint/native state keys differ')
        for name in sorted(left):
            x, y = left[name].detach().cpu(), right[name].detach().cpu()
            require(x.dtype == y.dtype and x.shape == y.shape and torch.equal(x, y),
                    'Checkpoint/native state tensor differs: ' + name)
        require(not any(m.training for m in restored.pl.modules())
                and not any(p.requires_grad for p in restored.pl.parameters()),
                'Restored adapter is not frozen in eval mode')
        with torch.inference_mode():
            after = restored.net.predict(unlabeled, restored.device)
        require(before.shape == after.shape == (len(batch), 30, 2), 'Inference round-trip shape differs')
        error = float((before - after).abs().max())
        require(error <= 1e-6 and torch.isfinite(before).all() and torch.isfinite(after).all(),
                'Checkpoint/native inference round-trip differs: max_absolute_error=%.9g' % error)
        return {'strict_native_adapter_loaded': True, 'no_future_label_input': True,
                'exact_state_tensors_equal': True,
                'comparison_mode': 'both frozen eval + inference_mode; original flags restored in finally',
                'absolute_tolerance': 1e-6,
                'maximum_prediction_error': error, 'checkpoint_sha256': sha(path)}
    finally:
        for parameter, flag in parameter_flags:
            parameter.requires_grad_(flag)
        for module, flag in module_flags:
            module.training = flag
        del restored
        torch.cuda.empty_cache()


def resume_equivalence(path, model, optimizer, scheduler, generator, data, contract):
    import torch

    def restore():
        # Load anew: AdamW's CPU step counters may alias loaded state and be mutated by .step().
        saved = torch.load(path, map_location='cpu', weights_only=False)
        model.load_state_dict(saved['state_dict'], strict=True)
        optimizer.load_state_dict(saved['optimizer_states'][0])
        scheduler.load_state_dict(saved['lr_schedulers'][0])
        restore_rng(saved['controlled_rng'], generator)
        train_mode(model)

    def next_update():
        # Exercise every saved RNG family, then the actual shuffle/dropout/AdamW path.
        random_draws = [random.random(), float(np.random.random()), torch.rand(1).item(),
                        torch.rand(1, device=model.device).item()]
        order = torch.randperm(len(data), generator=generator).tolist()
        metrics = update(model, [data[i] for i in order[:16]], optimizer, contract)
        scheduler.step()
        return {'RNG_draws': random_draws, 'shuffle_sha256': digest(order),
                'metrics': metrics, 'parameters_sha256': predictor_hash(model),
                'lr': optimizer.param_groups[0]['lr'], 'scheduler_epoch': scheduler.last_epoch}

    restore()
    first = next_update()
    restore()
    second = next_update()
    require(first == second, 'Restored next optimizer update differs: RNG/model/optimizer/scheduler gate failed')
    restore()  # discard both additional verification updates
    model.eval()
    return {'passed': True, 'two_discarded_verification_updates': 2,
            'identical_next_update_parameters_loss_rng_shuffle_lr': True}


def smoke(args):
    import fcntl
    c, d, data = verify_prepared(args.workspace)
    torch, runtime = environment(c, args.device)
    out = Path(args.workspace) / 'smoke'
    out.mkdir(exist_ok=True)
    with (out / 'smoke.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('GPU smoke is already running')
        if (out / 'gate.json').exists():
            gate = checked(load(out / 'gate.json'))
            require(gate['passed'] and gate['contract_signature'] == c['signature']
                    and gate['runtime'] == runtime, 'Existing smoke gate differs')
            print('Verified existing GPU smoke gate; no repeat optimization.', flush=True)
            return
        _smoke(args, c, d, data, torch, runtime, out)


def _smoke(args, c, d, data, torch, runtime, out):
    model_class, cfg_class = native_modules(c)
    hashes = []
    for seed in (c['seeds'][0], c['seeds'][0], c['seeds'][1]):
        model = init_model(c, model_class, cfg_class, out, seed, args.device)
        hashes.append(predictor_hash(model))
        del model
        torch.cuda.empty_cache()
    require(hashes[0] == hashes[1] and hashes[0] != hashes[2], 'Seed initialization reproducibility/difference failed')
    print('Initialization gate passed: same seed identical; different seeds differ; shared VAE/z identical', flush=True)
    model = init_model(c, model_class, cfg_class, out, c['seeds'][0], args.device)
    frozen = frozen_record(model)
    initial = predictor_hash(model)
    # Compare explicit logged loss with native model.forward in eval mode (dropout disabled).
    sample = data['train'][:16]
    model.eval()
    with torch.no_grad():
        a = model(sample).item()
        b = loss_parts(model, sample)[0].item()
    require(abs(a - b) <= max(1e-6, abs(a) * 1e-6), 'Logged loss differs from native joint loss')
    optimizer, scheduler = optimizers(model, c)
    generator = torch.Generator().manual_seed(c['seeds'][0])
    train_mode(model)
    torch.cuda.reset_peak_memory_stats()
    times = []
    steps = 0
    # Exactly 100 discarded optimizer updates; first5 are warm-up for the timing estimate.
    for epoch in range(2):
        order = torch.randperm(len(data['train']), generator=generator).tolist()
        for batch in batches(data['train'], order):
            torch.cuda.synchronize()
            start = time.perf_counter()
            metrics = update(model, batch, optimizer, c, probe=steps == 0)
            torch.cuda.synchronize()
            elapsed = time.perf_counter() - start
            steps += 1
            if steps > 5:
                times.append(elapsed)
            if steps == 1 or steps % 10 == 0:
                print('GPU smoke %s/100 | loss %.6f | %.3fs/update' % (steps, metrics['loss'], elapsed), flush=True)
            if steps == 100:
                break
        if steps == 100:
            break
        scheduler.step()  # only after the full56-update epoch
    require(steps == 100 and predictor_hash(model) != initial, 'No predictor update observed')
    check_frozen(model, frozen)
    torch.cuda.synchronize()
    start = time.perf_counter()
    dev_metrics = evaluate(model, data['dev'])
    torch.cuda.synchronize()
    dev_seconds = time.perf_counter() - start
    checkpoint_path = out / 'discarded_smoke.ckpt'
    save_checkpoint(checkpoint_path, checkpoint(model, optimizer, scheduler, c, runtime, c['seeds'][0],
                                                0, generator, initial, []))
    resume_check = resume_equivalence(checkpoint_path, model, optimizer, scheduler, generator, data['train'], c)
    check_frozen(model, frozen)
    load_check = roundtrip(checkpoint_path, model, sample[:2], c, args.device)
    from .common import code_hashes
    require(c['harness_sha256'] == code_hashes(), 'Training code changed during smoke')
    mean_step = float(np.mean(times))
    expected_per_run = mean_step * 3920 + dev_seconds * 70
    gate = signed({'schema': 1, 'passed': True, 'contract_signature': c['signature'], 'runtime': runtime,
                   'initial_predictor_sha256_by_seed': dict(zip(map(str, c['seeds']), (hashes[0], hashes[2]))),
                   'steps': steps, 'warmup_excluded': 5, 'mean_seconds_per_update': mean_step,
                   'development_pass_seconds': dev_seconds, 'estimated_hours_one_run': expected_per_run / 3600.,
                   'estimated_hours_two_runs': expected_per_run * 2 / 3600.,
                   'estimate_note': 'Single smoke estimate; excludes checkpoint writes, queue/disk variation and startup.',
                   'peak_GPU_allocated_GiB': torch.cuda.max_memory_allocated() / 1024 ** 3,
                   'native_joint_loss_match': True, 'trajectory_to_latent_gradient_verified': True,
                   'VAE_z_unchanged': True, 'native_checkpoint_roundtrip': load_check,
                   'resume_next_update_equivalence': resume_check,
                   'smoke_dev_metrics_not_for_selection': dev_metrics,
                   'smoke_state_discarded_from_production': True})
    save(out / 'gate.json', gate)
    print('GPU smoke passed. Estimated70-epoch training: %.2fh/run; %.2fh/two sequential runs' %
          (gate['estimated_hours_one_run'], gate['estimated_hours_two_runs']), flush=True)
    print('Gate: ' + str(out / 'gate.json'), flush=True)


def train(args):
    import fcntl
    c, d, data = verify_prepared(args.workspace)
    require(args.seed in c['seeds'], 'Seed is not in the frozen two-run contract')
    gate_path = Path(args.workspace) / 'smoke' / 'gate.json'
    gate = checked(load(gate_path))
    require(gate['passed'] and gate['contract_signature'] == c['signature'], 'Missing/mismatched GPU smoke gate')
    torch, runtime = environment(c, args.device)
    require(runtime == gate['runtime'], 'GPU/runtime differs from smoke gate')
    model_class, cfg_class = native_modules(c)
    out = Path(args.workspace) / 'runs' / ('seed_%s' % args.seed)
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'run.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('This seed is already running')
        final = out / 'final_epoch_070.ckpt'
        complete = out / 'complete.json'
        last = out / 'last.ckpt'
        if complete.exists():
            before = checked(load(complete))
            require(before['contract_signature'] == c['signature'] and before['seed'] == args.seed
                    and before['checkpoint_sha256'] == sha(final), 'Completed run differs')
            print('Verified completed seed%s; no retraining.' % args.seed, flush=True)
            return
        require(args.resume or not last.exists(), 'last.ckpt exists; use explicit --resume after interruption')
        model = init_model(c, model_class, cfg_class, out, args.seed, args.device)
        frozen = frozen_record(model)
        initial = predictor_hash(model)
        require(initial == gate['initial_predictor_sha256_by_seed'][str(args.seed)], 'Production initial state differs from smoke')
        optimizer, scheduler = optimizers(model, c)
        generator = torch.Generator().manual_seed(args.seed)
        history = []
        epochs_done = 0
        if args.resume:
            require(last.exists(), 'No last.ckpt to resume')
            saved = torch.load(last, map_location='cpu', weights_only=False)
            record = saved['controlled_training']
            require(record['contract_signature'] == c['signature'] and record['seed'] == args.seed
                    and record['runtime'] == runtime and record['initial_predictor_sha256'] == initial,
                    'Resume training contract/runtime differs')
            epochs_done = record['completed_epochs']
            require(0 <= epochs_done <= 70 and saved['global_step'] == epochs_done * 56, 'Resume step count differs')
            model.load_state_dict(saved['state_dict'], strict=True)
            # Initialize scheduler before loading optimizer so restoration does not reset saved lr.
            optimizer.load_state_dict(saved['optimizer_states'][0])
            scheduler.load_state_dict(saved['lr_schedulers'][0])
            history = record['history']
            require(len(history) == epochs_done, 'Resume epoch history differs')
            restore_rng(saved['controlled_rng'], generator)
            print('Resume seed%s after completed epoch%s; incomplete epoch will be repeated.' %
                  (args.seed, epochs_done), flush=True)
        check_frozen(model, frozen)
        run_start = time.perf_counter()
        for epoch in range(epochs_done, 70):
            start = time.perf_counter()
            train_mode(model)
            lr_start = optimizer.param_groups[0]['lr']
            totals = {}
            seen = 0
            updates = 0
            order = torch.randperm(len(data['train']), generator=generator).tolist()
            for batch in batches(data['train'], order):
                metrics = update(model, batch, optimizer, c)
                seen += len(batch)
                updates += 1
                for key, value in metrics.items():
                    totals[key] = totals.get(key, 0.) + len(batch) * value
                if updates % 20 == 0:
                    print('seed%s epoch%02d/70 updates%s/56 | loss %.6f' %
                          (args.seed, epoch + 1, updates, metrics['loss']), flush=True)
            require(seen == 888 and updates == 56, 'Incomplete training epoch')
            dev_metrics = evaluate(model, data['dev'])
            check_frozen(model, frozen)
            scheduler.step()  # exactly once per completed epoch, matching native scheduler cadence
            record = {'epoch': epoch + 1, 'train_samples': seen, 'optimizer_updates': updates,
                      'cumulative_updates': (epoch + 1) * 56, 'lr_start': lr_start,
                      'lr_after_epoch_step': optimizer.param_groups[0]['lr'],
                      'train': {k: v / seen for k, v in totals.items()}, 'dev': dev_metrics,
                      'seconds_without_checkpoint_write': time.perf_counter() - start}
            history.append(record)
            value = checkpoint(model, optimizer, scheduler, c, runtime, args.seed, epoch + 1,
                               generator, initial, history)
            save_checkpoint(last, value)
            save(out / 'history.json', signed({'contract_signature': c['signature'], 'seed': args.seed,
                                             'epochs': history}))
            print('seed%s epoch%02d/70 complete | train loss %.6f | dev ADE %.6f | lr %.8g | %.1fs' %
                  (args.seed, epoch + 1, record['train']['loss'], dev_metrics['ADE'], lr_start,
                   record['seconds_without_checkpoint_write']), flush=True)
        require(len(history) == 70 and history[-1]['cumulative_updates'] == 3920, 'Final training budget differs')
        # final is the same last-epoch native state, independent of development outcomes.
        saved_final = torch.load(last, map_location='cpu', weights_only=False)
        save_checkpoint(final, saved_final)
        check_frozen(model, frozen)
        load_check = roundtrip(final, model, data['train'][:2], c, args.device)
        from .common import code_hashes
        require(c['harness_sha256'] == code_hashes(), 'Training implementation changed during run')
        result = signed({'schema': 1, 'seed': args.seed, 'contract_signature': c['signature'],
                         'runtime': runtime, 'completed_epochs': 70, 'optimizer_updates': 3920,
                         'initial_predictor_sha256': initial, 'final_predictor_sha256': predictor_hash(model),
                         'checkpoint': str(final), 'checkpoint_sha256': sha(final),
                         'checkpoint_selection': 'final_epoch_070; no development/confirmation selection',
                         'native_checkpoint_roundtrip': load_check, 'VAE_z_unchanged': True,
                         'final_dev': history[-1]['dev'], 'elapsed_this_invocation_seconds': time.perf_counter() - run_start,
                         'confirmation_inference_performed': False})
        save(complete, result)
        print('Completed seed%s | 70epochs /3920updates | %s' % (args.seed, final), flush=True)


def status(args):
    c = checked(load(Path(args.workspace) / 'training_contract.json'))
    rows = []
    for seed in c['seeds']:
        root = Path(args.workspace) / 'runs' / ('seed_%s' % seed)
        path = root / 'complete.json'
        if path.exists():
            result = checked(load(path))
            require(result['contract_signature'] == c['signature'] and result['checkpoint_sha256']
                    == sha(root / 'final_epoch_070.ckpt'), 'Completed checkpoint identity differs')
            print('seed%s verified complete: 70/70epochs |3920/3920updates' % seed)
            rows.append(result)
        else:
            history = root / 'history.json'
            count = len(checked(load(history))['epochs']) if history.exists() else 0
            print('seed%s last completed epoch: %s/70 (not a running-process check)' % (seed, count))
    if len(rows) == 2:
        require(rows[0]['initial_predictor_sha256'] != rows[1]['initial_predictor_sha256'], 'Identical predictor initializations')
        save(Path(args.workspace) / 'trained_models.json', signed({
            'protocol': c['protocol'], 'contract_signature': c['signature'], 'models': [
                {'id': 'skillformer_seed_%s' % r['seed'], 'kind': 'skillformer', 'enabled': True,
                 'project_root': c['native']['project'], 'checkpoint': r['checkpoint'],
                 'checkpoint_sha256': r['checkpoint_sha256'], 'vae_weights': c['native']['vae'],
                 'z_stats': c['native']['z_stats'], 'source_sha256': c['native']['code_sha256'],
                 'training_contract_signature': c['signature']} for r in rows],
            'confirmation_evaluation_started': False}))
        print('Both new runs complete. trained_models.json saved; no confirmation inference yet.')
