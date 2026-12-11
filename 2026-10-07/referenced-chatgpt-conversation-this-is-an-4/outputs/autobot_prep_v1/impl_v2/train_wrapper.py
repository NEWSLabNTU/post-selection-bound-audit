"""Item 8: thin training wrapper for AutoBot / gate simple model / no-agent reference (single GPU, wandb off).
Launch with the cuBLAS setting already in the environment:
  PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B train_wrapper.py --model autobot --spec SPEC.json --run-dir DIR --epochs 100
Differences from UniTraj train.py are listed in the report (item 8). No UniTraj / ScenarioNet / devkit source is modified.
v2 (follow-up 1):
 (1) the training sampler reproduces the native one: UniTraj train.py (non-debug, strategy "ddp") under Lightning 2.6.0 replaces the loader's SequentialSampler by
     DistributedSampler(shuffle=True, seed=PL_GLOBAL_SEED, drop_last=False) and calls set_epoch(<epochs completed>) before every epoch; one card -> num_replicas=1, rank=0 (no process group is initialised);
 (2) PYTHONHASHSEED=20261013 must be set before the process starts;
 (3) the simple models' loss uses the valid future steps only (simple_models.simple_loss);
 (4) evaluation stops on an invalid future step."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('CUBLAS_WORKSPACE_CONFIG') == ':4096:8', 'CUBLAS_WORKSPACE_CONFIG must be set in the launch command'
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('WANDB_MODE') == 'disabled'
assert os.environ.get('PYTHONHASHSEED') == '20261013' and sys.flags.hash_randomization == 1, 'PYTHONHASHSEED=20261013 must be set in the launch command, before the process starts'
import argparse, hashlib, json, random, socket, struct, time, types
from pathlib import Path
import numpy as np
import torch
assert not torch.cuda.is_initialized(), 'CUDA initialised before the numeric settings'
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
REPOS = Path('/root/autodl-tmp/autobot_cert_v1/repos'); ADAPTER_CFG = HERE.parent / 'item1/adapter/config_used.yaml'; SEED = 20261013

def stub_package(name, path):       # same adapter as the certified cert_autobot.py::stub_package (bypasses the package __init__)
    m = types.ModuleType(name); m.__path__ = [str(path)]; sys.modules[name] = m
stub_package('unitraj.models', REPOS / 'UniTraj/unitraj/models'); stub_package('unitraj.datasets', REPOS / 'UniTraj/unitraj/datasets')
import pytorch_lightning as pl
from omegaconf import OmegaConf
from unitraj.models.autobot.autobot import AutoBotEgo
from unitraj.datasets.autobot_dataset import AutoBotDataset
from torch.utils.data import DataLoader, Subset
from torch.utils.data.distributed import DistributedSampler
import simple_models as sm, metrics as mt, autobot_optim_compat as oc

def set_numeric_state():
    """after the imports, before model / loaders are built (item 8(2)b)"""
    torch.set_float32_matmul_precision('highest'); torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.backends.cudnn.benchmark = False
    # UniTraj utils.set_seed order: torch, cuda, numpy, random, pl.seed_everything
    torch.manual_seed(SEED); torch.cuda.manual_seed(SEED); torch.cuda.manual_seed_all(SEED); np.random.seed(SEED); random.seed(SEED); pl.seed_everything(SEED, workers=True)
    assert os.environ.get('PL_GLOBAL_SEED') == str(SEED)                                             # the seed Lightning hands to the DistributedSampler it injects

def numeric_state():
    s = dict(PYTHONHASHSEED=os.environ.get('PYTHONHASHSEED'), hash_randomization_flag=sys.flags.hash_randomization, hash_probe=hash('autobot-prep-v1-hashseed-probe'),
             CUBLAS_WORKSPACE_CONFIG=os.environ.get('CUBLAS_WORKSPACE_CONFIG'), float32_matmul_precision=torch.get_float32_matmul_precision(), deterministic_algorithms=torch.are_deterministic_algorithms_enabled(),
             deterministic_warn_only=torch.is_deterministic_algorithms_warn_only_enabled(), cuda_matmul_tf32=torch.backends.cuda.matmul.allow_tf32, cudnn_tf32=torch.backends.cudnn.allow_tf32, cudnn_benchmark=torch.backends.cudnn.benchmark, seed=SEED)
    assert s['PYTHONHASHSEED'] == '20261013' and s['hash_randomization_flag'] == 1 and s['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8' and s['float32_matmul_precision'] == 'highest' and s['deterministic_algorithms'] and not s['deterministic_warn_only'] and not s['cuda_matmul_tf32'] and not s['cudnn_tf32'] and not s['cudnn_benchmark']
    return s

def build_cfg(spec, model, lr):
    cfg = OmegaConf.load(ADAPTER_CFG); n = max(len(spec['train_units']), len(spec['val_units'])); root = spec['production_root']
    over = dict(seed=SEED, debug=False, use_cache=True, overwrite_cache=False, cache_path=root + '/cache', load_num_workers=0, eval_batch_size=1, only_train_on_ego=True, remove_outliers=False, past_len=21, future_len=30,
                train_data_path=[f'{root}/sn/train/{u}' for u in spec['train_units']], val_data_path=[f'{root}/sn/validation/{u}' for u in spec['val_units']], max_data_num=[None] * n, starting_frame=[0] * n)
    if model != 'autobot': over.update(learning_rate=lr, model_name=model)
    base = OmegaConf.to_container(cfg); diff = {k: dict(cert=base.get(k, '<absent>'), used=v) for k, v in over.items() if base.get(k, '<absent>') != v}
    for k, v in over.items(): cfg[k] = v
    return cfg, diff

def to_device(batch, dev):
    batch['input_dict'] = {k: (v.to(dev) if torch.is_tensor(v) else v) for k, v in batch['input_dict'].items()}; return batch

def f32hex(x): return struct.pack('>f', float(x)).hex()
def tensors_sha(ts):
    h = hashlib.sha256()
    for t in ts: h.update(t.detach().cpu().numpy().tobytes())
    return h.hexdigest()
def all_finite(obj):
    if torch.is_tensor(obj): return bool(torch.isfinite(obj).all()) if obj.is_floating_point() else True
    if isinstance(obj, dict): return all(all_finite(v) for v in obj.values())
    if isinstance(obj, (list, tuple)): return all(all_finite(v) for v in obj)
    if isinstance(obj, float): return np.isfinite(obj)
    return True
def rng_state(): return dict(python=random.getstate(), numpy=np.random.get_state(), torch=torch.get_rng_state(), cuda=torch.cuda.get_rng_state_all())
def set_rng_state(s): random.setstate(s['python']); np.random.set_state(s['numpy']); torch.set_rng_state(s['torch']); torch.cuda.set_rng_state_all(s['cuda'])

def file_sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def code_sha256(spec_path):
    """SHA256 of every code / configuration file this run uses, taken when the run starts"""
    fs = [HERE / n for n in ('train_wrapper.py', 'simple_models.py', 'metrics.py', 'autobot_optim_compat.py')] + [ADAPTER_CFG, Path(spec_path)]
    return {('spec:' if p == Path(spec_path) else '') + p.name: file_sha(p) for p in fs}

SAMPLER_SPEC = dict(type='torch.utils.data.distributed.DistributedSampler', shuffle=True, seed=SEED, num_replicas=1, rank=0, drop_last=False)      # as measured on the native Trainer (fu1/native_sampler_probe.json)
def sampler_desc(sp): return dict(type=type(sp).__module__ + '.' + type(sp).__qualname__, shuffle=sp.shuffle, seed=sp.seed, num_replicas=sp.num_replicas, rank=sp.rank, drop_last=sp.drop_last)
def make_sampler(dataset):
    """The sampler the native training really uses. train.py builds DataLoader(train_set, batch_size, num_workers, drop_last=False, collate_fn) with no sampler / shuffle argument;
    under strategy="ddp" Lightning 2.6.0 replaces its SequentialSampler by DistributedSampler(dataset, shuffle=True, seed=int(PL_GLOBAL_SEED), num_replicas, rank) (drop_last default False).
    One card: num_replicas=1, rank=0; both are passed explicitly, so torch.distributed is not initialised. The order of epoch e is torch.randperm(n, generator seeded with seed + e):
    it depends on (n, seed, e) only, uses a generator of its own and consumes no global random numbers, so the epoch number is the whole sampler state."""
    assert int(os.environ['PL_GLOBAL_SEED']) == SAMPLER_SPEC['seed']
    sp = DistributedSampler(dataset, num_replicas=SAMPLER_SPEC['num_replicas'], rank=SAMPLER_SPEC['rank'], shuffle=SAMPLER_SPEC['shuffle'], seed=SAMPLER_SPEC['seed'], drop_last=SAMPLER_SPEC['drop_last'])
    assert sampler_desc(sp) == SAMPLER_SPEC and sp.total_size == len(dataset) == sp.num_samples; return sp
def make_loader(train_ds, tr_idx, bs, num_workers):
    """as UniTraj train.py (drop_last False, the dataset's collate_fn, no generator of its own), with the sampler Lightning injects (make_sampler). epoch_order() must be called before every epoch."""
    sub = Subset(train_ds, tr_idx)
    return DataLoader(sub, batch_size=bs, sampler=make_sampler(sub), num_workers=num_workers, drop_last=False, collate_fn=train_ds.collate_fn)
def epoch_order(loader, epoch):
    """set_epoch(epoch) as Lightning's fit loop does (fit_loop.py:441 with epoch_progress.current.processed = epochs completed); returns that epoch's index sequence (positions in loader.dataset)"""
    loader.sampler.set_epoch(epoch); idx = list(iter(loader.sampler)); assert loader.sampler.epoch == epoch and sorted(idx) == list(range(len(loader.dataset))); return idx
def ints_sha(xs): return hashlib.sha256(np.asarray(xs, dtype='<i8').tobytes()).hexdigest()
def state_sha(model, opt):
    """content hashes of the parameters / buffers and of the optimizer state tensors, in a fixed order (epoch-end states are compared between runs through them)"""
    hm = hashlib.sha256(); ho = hashlib.sha256()
    for k, v in model.state_dict().items(): hm.update(f'{k}.{v.dtype}.{tuple(v.shape)}'.encode()); hm.update(v.detach().cpu().numpy().tobytes())
    for gi, g in enumerate(opt.param_groups):
        for pi, p in enumerate(g['params']):
            for k, v in sorted(opt.state.get(p, {}).items()):
                if torch.is_tensor(v): ho.update(f'{gi}.{pi}.{k}.{v.dtype}.{tuple(v.shape)}'.encode()); ho.update(v.detach().cpu().numpy().tobytes())
    return hm.hexdigest(), ho.hexdigest()

def build_optim(model, kind, lr, cfg):
    """returns optimizer, scheduler, interval, frequency, compat record. Call after the model is on its device (Lightning: model_to_device, then setup_optimizers)."""
    if kind == 'autobot':
        ret, compat = oc.configure_optimizers_compat(model)                                         # ORIGINAL AutoBotEgo.configure_optimizers; only `verbose` is dropped for that one call
        opts, sc = oc.lightning_schedule(ret); assert len(opts) == 1 and len(sc) == 1 and not sc[0].reduce_on_plateau
        opt = opts[0]; sched = sc[0].scheduler; interval = sc[0].interval; frequency = sc[0].frequency  # as pl.Trainer derives them from [optimizer], [scheduler]
        assert type(opt) is torch.optim.Adam and type(sched) is torch.optim.lr_scheduler.MultiStepLR and sched.optimizer is opt
        assert len(opt.param_groups) == 1 and all(x is y for x, y in zip(opt.param_groups[0]['params'], model.parameters())) and len(opt.param_groups[0]['params']) == len(list(model.parameters()))
    else:
        compat = None; opt = torch.optim.Adam(model.parameters(), lr=lr); sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=list(cfg['learning_rate_sched']), gamma=0.5); interval = 'epoch'; frequency = 1
    assert interval == 'epoch'; return opt, sched, interval, frequency, compat

def build_checkpoint(model, opt, sched, epoch, step, history, order_sha, kind):
    # sampler: its whole state is the epoch number (the next epoch calls set_epoch(epoch)); the fixed settings are stored and asserted on resume
    return dict(model=model.state_dict(), optimizer=opt.state_dict(), scheduler=sched.state_dict(), rng=rng_state(), epoch=epoch, global_step=step, eval_history=history, order_sha=order_sha, model_kind=kind,
                lr_after_epoch=[g['lr'] for g in opt.param_groups], sampler=dict(SAMPLER_SPEC, next_set_epoch=epoch))
def save_checkpoint(ck, path):
    path = Path(path); tmp = path.with_name(path.name + '.tmp'); torch.save(ck, tmp); tmp.replace(path)
def load_checkpoint(path):
    """Always onto the CPU. The saved torch-CPU and CUDA generator states are CPU ByteTensors and torch.set_rng_state / torch.cuda.set_rng_state_all require them there
    (map_location=cuda moved them to the GPU -> "RNG state must be a torch.ByteTensor"). load_state_dict copies parameters and optimizer state to the devices of the live objects."""
    return torch.load(path, map_location='cpu', weights_only=False)
def rng_equal(a, b):
    """component-wise bit-for-bit equality of two rng_state() results"""
    tb = lambda t: (str(t.dtype), tuple(t.shape), t.cpu().numpy().tobytes())
    return dict(python=a['python'] == b['python'], numpy=(a['numpy'][0] == b['numpy'][0] and a['numpy'][1].dtype == b['numpy'][1].dtype and a['numpy'][1].tobytes() == b['numpy'][1].tobytes() and tuple(a['numpy'][2:]) == tuple(b['numpy'][2:])),
                torch=tb(a['torch']) == tb(b['torch']), cuda=(len(a['cuda']) == len(b['cuda']) and all(tb(x) == tb(y) for x, y in zip(a['cuda'], b['cuda']))))
def optimizer_state_devices(opt):
    """device of every optimizer state tensor, by state key, next to the device of its parameter. (torch keeps Adam's `step` counter on the CPU unless capturable / fused, in a fresh optimizer as well as after load_state_dict.)"""
    by = {}; ok = True; n = 0
    for g in opt.param_groups:
        for p in g['params']:
            for k, v in opt.state.get(p, {}).items():
                if torch.is_tensor(v): n += 1; by.setdefault(k, set()).add(str(v.device)); ok = ok and (k == 'step' or v.device == p.device)
    return dict(state_tensors=n, devices_by_key={k: sorted(v) for k, v in sorted(by.items())}, parameter_devices=sorted({str(p.device) for g in opt.param_groups for p in g['params']}), all_non_step_tensors_on_parameter_device=ok)
def restore(ck, model, opt, sched):
    """the resume path: model, optimizer, scheduler, then the generator states (last). Verifies the generators bit-for-bit and the optimizer state devices."""
    model.load_state_dict(ck['model']); opt.load_state_dict(ck['optimizer']); sched.load_state_dict(ck['scheduler']); set_rng_state(ck['rng'])
    eq = rng_equal(rng_state(), ck['rng']); dv = optimizer_state_devices(opt); assert all(eq.values()), eq; assert dv['all_non_step_tensors_on_parameter_device'], dv
    return dict(rng_restored_bitwise=eq, optimizer_state=dv, checkpoint_rng_tensor_devices=sorted({str(t.device) for t in [ck['rng']['torch']] + list(ck['rng']['cuda'])}), cuda_generators=len(ck['rng']['cuda']))

def forward(model, kind, batch):
    if kind == 'autobot':
        out, loss = model(batch); return dict(predicted_trajectory=out['predicted_trajectory'][..., :2], predicted_probability=out['predicted_probability']), loss, None
    out = model(batch['input_dict']); loss, aux = sm.simple_loss(out, batch['input_dict']); return out, loss, aux['n_excluded']       # loss on the valid future steps only

def check_eval_future_valid(mask, sid, epoch):
    """the evaluation metrics average over all 30 future steps: an invalid future step stops the run, it is never handled silently"""
    m = mask.bool()
    if tuple(m.shape) != (1, 30) or not bool(m.all()): raise RuntimeError(f'evaluation: invalid future step(s) in window {sid} at eval epoch {epoch}: {int((~m).sum())} invalid, mask shape {tuple(m.shape)}')

def evaluate(model, kind, val_ds, val_idx, val_meta, dev, run, epoch, step):
    """batch size 1, eval mode, own metrics (item 7). Returns the JSONL record; per-window arrays go to eval_epoch_XXX.npz."""
    before = tensors_sha(model.parameters()); was_training = model.training; model.eval(); assert not model.training
    rows = []; trajs = []; probs = []; ids = []
    with torch.inference_mode():
        for i in val_idx:
            b = to_device(val_ds.collate_fn([val_ds[i]]), dev); assert b['batch_size'] == 1 and b['input_dict']['obj_trajs'].shape[0] == 1
            check_eval_future_valid(b['input_dict']['center_gt_trajs_mask'], b['input_dict']['scenario_id'][0], epoch)
            out, loss, _ = forward(model, kind, b)
            t = out['predicted_trajectory'][0].float().cpu().numpy(); p = out['predicted_probability'][0].float().cpu().numpy()
            if not (np.isfinite(t).all() and np.isfinite(p).all()): raise FloatingPointError(f'non-finite prediction at eval epoch {epoch}')
            sid = b['input_dict']['scenario_id'][0]; gt = b['input_dict']['center_gt_trajs'][0, :, :2].float().cpu().numpy()
            top1, mina = mt.window_metrics(t, p, gt); m = val_meta[sid]
            rows.append(dict(recording=m['recording'], vehicle_day=m['vehicle_day'], city=m['city'], top1=top1, minADE6=mina)); trajs.append(t); probs.append(p); ids.append(sid)
    after = tensors_sha(model.parameters()); assert before == after, 'evaluation changed parameters'
    if was_training: model.train()
    a1, c1 = mt.aggregate(rows, 'top1'); a6, c6 = mt.aggregate(rows, 'minADE6')
    np.savez(run / f'eval_epoch_{epoch:03d}.npz', ids=np.array(ids), traj=np.stack(trajs), prob=np.stack(probs), top1=np.array([r['top1'] for r in rows]), minADE6=np.array([r['minADE6'] for r in rows]))
    return dict(epoch=epoch, global_step=step, windows=len(rows), top1_ADE=a1, minADE6=a6, top1_ADE_hex=mt.f64hex(a1), minADE6_hex=mt.f64hex(a6), per_city_minADE6_hex={c: mt.f64hex(v) for c, v in c6.items()},
                prediction_sha256=hashlib.sha256(np.stack(trajs).tobytes() + np.stack(probs).tobytes()).hexdigest(), eval_mode_during=True, batch_size=1, train_mode_restored=bool(model.training) == bool(was_training), params_unchanged=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--model', required=True, choices=['autobot', 'gate', 'noagent']); ap.add_argument('--spec', required=True); ap.add_argument('--run-dir', required=True)
    ap.add_argument('--epochs', type=int, required=True); ap.add_argument('--stop-after', type=int, default=None); ap.add_argument('--resume', action='store_true'); ap.add_argument('--lr', type=float, default=None)
    ap.add_argument('--keep-epoch-states', action='store_true', help='test facility: also keep model / optimizer / scheduler state of every epoch end (state_epoch_XXX.pt)'); a = ap.parse_args()
    run = Path(a.run_dir); spec = json.loads(Path(a.spec).read_text()); t_start = time.time()
    if a.resume: assert (run / 'last.pt').exists()
    else: run.mkdir(parents=True, exist_ok=False)
    assert (a.model == 'autobot') == (a.lr is None), 'AutoBot keeps its default learning rate; simple models need --lr'
    assert not torch.cuda.is_initialized(); set_numeric_state(); state0 = numeric_state()
    cfg, diff = build_cfg(spec, a.model, a.lr)
    # construction order of UniTraj train.py: set_seed -> build_model -> train set -> val set
    if a.model == 'autobot':
        model = AutoBotEgo(cfg)
    else:
        model = sm.GateSimple(with_agents=(a.model == 'gate')); assert sum(p.numel() for p in model.parameters()) == sm.expected_param_count(a.model == 'gate')
    cwd = os.getcwd(); os.chdir(run)
    train_ds = AutoBotDataset(config=cfg, is_validation=False); val_ds = AutoBotDataset(config=cfg, is_validation=True); os.chdir(cwd)
    chain = dict(train_keys=len(train_ds), val_keys=len(val_ds), h5_paths_absolute=all(os.path.isabs(v['h5_path']) for v in train_ds.data_loaded.values()), h5_files=sorted({v['h5_path'] for v in list(train_ds.data_loaded.values()) + list(val_ds.data_loaded.values())}),
                 expected_train=spec.get('expected_train_samples'), expected_val=spec.get('expected_val_samples'))
    assert chain['expected_train'] in (None, chain['train_keys']) and chain['expected_val'] in (None, chain['val_keys']), 'sample count differs: truncation or missing cache'
    def ids_of(ds): return [ds[i]['scenario_id'] for i in range(len(ds))]
    tr_ids = ids_of(train_ds); va_ids = ids_of(val_ds); assert len(set(tr_ids)) == len(tr_ids) and len(set(va_ids)) == len(va_ids)
    tr_keep = set(spec['train_subset_ids']) if spec.get('train_subset_ids') else None; va_keep = set(spec['val_subset_ids']) if spec.get('val_subset_ids') else None
    tr_idx = [i for i, s in enumerate(tr_ids) if tr_keep is None or s in tr_keep]                     # dataset order kept (per-path shuffle done once by the UniTraj loader); the sampler permutes it anew every epoch
    va_idx = sorted([i for i, s in enumerate(va_ids) if va_keep is None or s in va_keep], key=lambda i: va_ids[i])     # evaluation order: sorted by scenario id
    assert tr_keep is None or len(tr_idx) == len(tr_keep); assert va_keep is None or len(va_idx) == len(va_keep)
    order_sha = hashlib.sha256('|'.join(tr_ids[i] for i in tr_idx).encode()).hexdigest(); val_meta = spec['val_meta']
    bs = max(int(cfg['train_batch_size']) // 1, 1)                                                     # train.py: train_batch_size // len(devices)
    loader = make_loader(train_ds, tr_idx, bs, cfg.load_num_workers); assert type(loader.sampler) is DistributedSampler and loader.generator is None and len(loader.dataset) == len(tr_idx)      # sampler state = epoch number only
    sub_ids = [tr_ids[i] for i in tr_idx]
    dev = torch.device('cuda:0'); model.to(dev); model.train()
    opt, sched, interval, frequency, compat = build_optim(model, a.model, a.lr, cfg); optim_desc = oc.describe(opt, sched, interval, frequency)
    nparam = sum(p.numel() for p in model.parameters()); params = [p for p in model.parameters() if p.requires_grad]
    epoch = 0; step = 0; history = []; restored = None
    if a.resume:
        ck = load_checkpoint(run / 'last.pt'); assert ck['order_sha'] == order_sha and ck['model_kind'] == a.model and ck['sampler'] == dict(SAMPLER_SPEC, next_set_epoch=ck['epoch'])
        jl = [json.loads(l) for l in (run / 'eval_history.jsonl').read_text().splitlines() if l.strip()]; assert [r['epoch'] for r in jl] == [r['epoch'] for r in ck['eval_history']]
        restored = restore(ck, model, opt, sched); epoch = ck['epoch']; step = ck['global_step']; history = ck['eval_history']      # generator states are set last, inside restore()
    resume_state = dict(optim=oc.describe(opt, sched, interval, frequency), lr=[g['lr'] for g in opt.param_groups], scheduler_last_epoch=int(sched.last_epoch), scheduler_step_count=int(sched._step_count), epoch=epoch, global_step=step, restore=restored) if a.resume else None
    state1 = numeric_state()                                                                        # "callback" at training start: assert again (item 8(2)c)
    meta = dict(model=a.model, lr=(cfg['learning_rate'] if a.model == 'autobot' else a.lr), parameters=nparam, batch_size=bs, steps_per_epoch=len(loader), train_samples=len(tr_idx), val_windows=len(va_idx), numeric_state_before_build=state0,
                numeric_state_at_train_start=state1, read_chain=chain, order_sha=order_sha, config_diff_vs_cert=diff, resumed_from_epoch=(epoch if a.resume else None),
                optim=(json.loads((run / 'run_meta.json').read_text())['optim'] if a.resume else optim_desc), optim_compat=compat, resume_state=resume_state, code_sha256=code_sha256(a.spec),
                loader=dict(sampler=sampler_desc(loader.sampler), sampler_total_size=loader.sampler.total_size, set_epoch='before every epoch, with the number of epochs completed', drop_last=loader.drop_last, num_workers=loader.num_workers, collate='AutoBotDataset.collate_fn'),
                torch=torch.__version__, lightning=pl.__version__, device=torch.cuda.get_device_name(0),
                machine_fields=dict(hostname=socket.gethostname(), pid=os.getpid(), run_dir=str(run), started_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), argv=sys.argv))
    (run / (f'run_meta_resume_e{epoch}.json' if a.resume else 'run_meta.json')).write_text(json.dumps(meta, indent=1, default=str))
    if not a.resume: (run / 'config_final.yaml').write_text(OmegaConf.to_yaml(cfg))
    timing = []; torch.cuda.reset_peak_memory_stats()
    while epoch < a.epochs:
        t0 = time.time(); model.train(); lr_now = [g['lr'] for g in opt.param_groups]; recs = []
        order = epoch_order(loader, epoch); read_ids = []                                            # native: set_epoch(<epochs completed>) before the epoch
        for batch in loader:
            read_ids += [str(x) for x in batch['input_dict']['scenario_id']]
            batch = to_device(batch, dev); out, loss, n_excl = forward(model, a.model, batch)
            if not torch.isfinite(loss): raise FloatingPointError(f'non-finite loss at epoch {epoch + 1} step {step + 1}')
            opt.zero_grad(set_to_none=True); loss.backward()
            if not all(torch.isfinite(p.grad).all() for p in params if p.grad is not None): raise FloatingPointError(f'non-finite gradient at epoch {epoch + 1} step {step + 1}')
            pre = torch.nn.utils.clip_grad_norm_(params, float(cfg['grad_clip_norm']))               # Lightning default gradient_clip_algorithm = "norm"
            post = torch.linalg.vector_norm(torch.stack([torch.linalg.vector_norm(p.grad) for p in params if p.grad is not None]))
            before = [p.detach().clone() for p in params]; opt.step()
            delta = float(sum((p.detach() - b).abs().sum() for p, b in zip(params, before))); step += 1
            recs.append(dict(epoch=epoch + 1, global_step=step, batch=int(batch['batch_size']), loss_hex=f32hex(loss.item()), grad_norm_pre_hex=f32hex(pre.item()), grad_norm_post_hex=f32hex(post.item()),
                             clipped=bool(pre.item() > float(cfg['grad_clip_norm'])), post_le_threshold=bool(post.item() <= float(cfg['grad_clip_norm']) * (1 + 1e-5)), params_updated=delta > 0, lr=lr_now, excluded_no_valid_future=n_excl))
        assert read_ids == [sub_ids[j] for j in order], 'samples were not read in the sampler order'
        # Lightning steps an interval="epoch" scheduler right after the last training batch of the epoch, before validation (training_epoch_loop.py:361-362), when (epoch index + 1) % frequency == 0
        if (epoch + 1) % frequency == 0: sched.step()
        epoch += 1; m_sha, o_sha = state_sha(model, opt)
        with (run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\n') for r in recs]
        with (run / 'order.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=epoch - 1, n=len(order), indices=order)) + '\n')
        with (run / 'epochs.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=epoch - 1, order_indices_sha256=ints_sha(order), order_ids_sha256=hashlib.sha256('|'.join(read_ids).encode()).hexdigest(), model_sha256=m_sha, optimizer_state_sha256=o_sha,
                                                                         lr_during=lr_now, lr_after_scheduler_step=[g['lr'] for g in opt.param_groups], scheduler_last_epoch=int(sched.last_epoch), scheduler_step_count=int(sched._step_count),
                                                                         param_groups=len(opt.param_groups), optimizer_state_devices=optimizer_state_devices(opt), group_hyper=[{k: (list(v) if isinstance(v, tuple) else v) for k, v in g.items() if k != 'params'} for g in opt.param_groups])) + '\n')
        if not all_finite(model.state_dict()) or not all_finite(opt.state_dict()): raise FloatingPointError(f'non-finite parameter or optimizer state after epoch {epoch}')
        is_eval = (epoch % 5 == 0)
        if is_eval:
            rec = evaluate(model, a.model, val_ds, va_idx, val_meta, dev, run, epoch, step); history.append(rec)
            with (run / 'eval_history.jsonl').open('a') as f: f.write(json.dumps(rec) + '\n')                # append-only
        ck = build_checkpoint(model, opt, sched, epoch, step, history, order_sha, a.model)
        save_checkpoint(ck, run / 'last.pt')                                                                 # per-epoch resume checkpoint (overwritten)
        if is_eval: save_checkpoint(ck, run / f'ckpt_epoch_{epoch:03d}.pt')                                   # kept for every evaluation epoch
        if a.keep_epoch_states: save_checkpoint(dict(epoch=epoch, model=ck['model'], optimizer=ck['optimizer'], scheduler=ck['scheduler'], rng=ck['rng']), run / f'state_epoch_{epoch:03d}.pt')
        timing.append(dict(epoch=epoch, seconds=time.time() - t0, evaluated=is_eval))
        if a.stop_after is not None and epoch == a.stop_after: break
    close = getattr(train_ds, 'close_files', None); close and close(); val_ds.close_files()
    tfile = run / ('timing_resume.json' if a.resume else 'timing.json')
    tfile.write_text(json.dumps(dict(epochs=timing, peak_gpu_MiB=torch.cuda.max_memory_allocated() / 2 ** 20, total_seconds=time.time() - t_start, finished_epoch=epoch), indent=1))
    print('DONE', a.model, 'epoch', epoch, 'steps', step, flush=True)

if __name__ == '__main__': main()
