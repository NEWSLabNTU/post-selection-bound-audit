"""Checkpoint save -> load -> restore round trip (CPU, synthetic data), using the wrapper's OWN functions:
train_wrapper.make_loader / epoch_order / build_optim / build_checkpoint / save_checkpoint / load_checkpoint / restore / rng_state.
v2 (follow-up 1): the loader carries the native sampler (DistributedSampler, reshuffled every epoch); its whole state is the epoch number, which the checkpoint stores; the resumed side uses a NEW loader object.
Run: PYTHONHASHSEED=20261013 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B test_checkpoint_roundtrip.py
Limit of a CPU test, stated plainly: with no visible GPU, torch.cuda.get_rng_state_all() is an empty list, so CUDA generator states are not exercised here;
they are verified on the GPU inside every resumed smoke process (run_meta_resume_e*.json: resume_state.restore.rng_restored_bitwise.cuda)."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('CUDA_VISIBLE_DEVICES') == '' and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('WANDB_MODE') == 'disabled'
os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'                 # asserted by the wrapper at import; has no effect on the CPU
assert os.environ.get('PYTHONHASHSEED') == '20261013'             # must come from the launch command
os.environ['PL_GLOBAL_SEED'] = '20261013'                         # set by pl.seed_everything in a real run; the sampler reads it
import copy, hashlib, inspect, json, random, shutil, struct, traceback
from pathlib import Path
import numpy as np, torch
torch.set_num_threads(2)
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'impl_v2'))
import train_wrapper as tw, simple_models as sm
from omegaconf import OmegaConf
TMP = HERE / 'tmp_roundtrip'; RES = dict(tests=[], records={})

def batch(B, seed):
    g = torch.Generator().manual_seed(seed)
    obj = torch.randn(B, 15, 21, 39, generator=g); om = torch.rand(B, 15, 21, generator=g) > 0.4; om[:, 0] = True; om[:, 5:8] = False
    mp = torch.randn(B, 256, 20, 29, generator=g); mm = torch.rand(B, 256, 20, generator=g) > 0.3; mm[:, 100:] = False; mm[:, 10:20, 5:] = False
    return dict(obj_trajs=obj, obj_trajs_mask=om, track_index_to_predict=torch.zeros(B, dtype=torch.long), map_polylines=mp, map_polylines_mask=mm,
                center_gt_trajs=torch.randn(B, 30, 4, generator=g), center_gt_trajs_mask=torch.ones(B, 30, dtype=torch.bool), center_gt_final_valid_idx=torch.full((B,), 29.))
class SynthDS(torch.utils.data.Dataset):
    def __init__(self, n=8): b = batch(n, 21); self.items = [{k: v[i] for k, v in b.items()} for i in range(n)]
    def __len__(self): return len(self.items)
    def __getitem__(self, i): return self.items[i]
    def collate_fn(self, items): return dict(batch_size=len(items), input_dict={k: torch.stack([it[k] for it in items]) for k in items[0]})

def same(a, b, where='', out=None):
    """bit-for-bit comparison of nested state; returns the list of differing locations"""
    out = [] if out is None else out
    if torch.is_tensor(a) or torch.is_tensor(b):
        if not (torch.is_tensor(a) and torch.is_tensor(b) and a.dtype == b.dtype and a.shape == b.shape and a.detach().cpu().numpy().tobytes() == b.detach().cpu().numpy().tobytes()): out.append(where)
    elif isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        if not (isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()): out.append(where)
    elif isinstance(a, dict) and isinstance(b, dict):
        if type(a) != type(b) or list(a.keys()) != list(b.keys()): out.append(where + f':keys types {type(a).__name__}/{type(b).__name__} only_a {[k for k in a if k not in b][:8]} only_b {[k for k in b if k not in a][:8]} same_set {set(a) == set(b)} n {len(a)}/{len(b)}')
        else: [same(a[k], b[k], f'{where}.{k}', out) for k in a]
    elif isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if type(a) != type(b) or len(a) != len(b): out.append(where + ':len')
        else: [same(x, y, f'{where}[{i}]', out) for i, (x, y) in enumerate(zip(a, b))]
    elif isinstance(a, float) and isinstance(b, float):
        if struct.pack('>d', a) != struct.pack('>d', b): out.append(where)
    elif type(a) != type(b) or a != b: out.append(where)
    return out

def train_epoch(model, kind, opt, loader, epoch):
    """the wrapper's epoch: set_epoch(<epochs completed>), then per batch forward, zero_grad, backward, clip at 5, step. Returns the epoch's index sequence."""
    order = tw.epoch_order(loader, epoch)
    for b in loader:
        _, loss, _ = tw.forward(model, kind, b); opt.zero_grad(set_to_none=True); loss.backward(); torch.nn.utils.clip_grad_norm_([p for p in model.parameters() if p.requires_grad], 5.0); opt.step()
    return order
def draw(): return (random.random(), np.random.rand(4).tobytes(), torch.rand(4).numpy().tobytes())
def live_rng_equals(ref):
    """independent of the wrapper's own comparison helper"""
    n = np.random.get_state()
    return dict(python=random.getstate() == ref['python'], numpy=(n[0] == ref['numpy'][0] and n[1].tobytes() == ref['numpy'][1].tobytes() and n[2:] == ref['numpy'][2:]),
                torch=(torch.get_rng_state().dtype == ref['torch'].dtype and torch.get_rng_state().numpy().tobytes() == ref['torch'].numpy().tobytes()),
                cuda=(len(torch.cuda.get_rng_state_all()) == len(ref['cuda']) and all(x.numpy().tobytes() == y.numpy().tobytes() for x, y in zip(torch.cuda.get_rng_state_all(), ref['cuda']))))

def roundtrip(kind):
    cfg = OmegaConf.load(tw.ADAPTER_CFG); lr = None if kind == 'autobot' else 1e-3; lr0 = float(cfg['learning_rate']) if kind == 'autobot' else lr
    def new_model(seed):
        torch.manual_seed(seed); m = tw.AutoBotEgo(cfg) if kind == 'autobot' else sm.GateSimple(with_agents=(kind == 'gate')); m.train(); return m
    ds = SynthDS(); loader = tw.make_loader(ds, list(range(len(ds))), 4, 0)
    # sampler: DistributedSampler(shuffle=True, seed, num_replicas=1): the order of an epoch is a function of (n, seed, epoch) only; the loader has no generator of its own; the epoch number is all there is to save
    assert type(loader.sampler) is torch.utils.data.distributed.DistributedSampler and tw.sampler_desc(loader.sampler) == tw.SAMPLER_SPEC and loader.generator is None and loader.num_workers == 0
    # ---------- "first process": 11 epochs (the scheduler passes milestone 10), then a checkpoint
    random.seed(1); np.random.seed(2); model = new_model(3); opt, sched, interval, freq, compat = tw.build_optim(model, kind, lr, cfg)
    orders = []
    for e in range(11): orders.append(train_epoch(model, kind, opt, loader, e)); sched.step()
    assert len({tuple(o) for o in orders}) > 1                                                 # the order really changes between epochs
    draw()                                                                                   # generators are away from their seeded start
    hist = [dict(epoch=5, minADE6=1.25), dict(epoch=10, minADE6=0.5)]
    ck = tw.build_checkpoint(model, opt, sched, 11, 22, hist, 'order-sha', kind); ref = copy.deepcopy(ck); dev_before = tw.optimizer_state_devices(opt)
    assert opt.param_groups[0]['lr'] == lr0 * 0.5 and sched.last_epoch == 11 and len(opt.state) > 0      # non-trivial optimizer / scheduler state
    path = TMP / f'{kind}_last.pt'; tw.save_checkpoint(ck, path); assert path.exists() and not path.with_name(path.name + '.tmp').exists()
    # continuation in the uninterrupted process (reference)
    nxt = draw(); order_next = train_epoch(model, kind, opt, loader, 11); sched.step(); cont = copy.deepcopy(tw.build_checkpoint(model, opt, sched, 12, 24, hist, 'order-sha', kind))
    # ---------- "new process": different initialisation and generator states, then load the way the wrapper loads, and restore
    random.seed(99); np.random.seed(98); model2 = new_model(1234); opt2, sched2, _, _, _ = tw.build_optim(model2, kind, lr, cfg); torch.manual_seed(97); draw()
    loader2 = tw.make_loader(SynthDS(), list(range(len(ds))), 4, 0); assert loader2.sampler is not loader.sampler and loader2.sampler.epoch == 0      # a new loader, as in a new process
    assert same(model2.state_dict(), ref['model']) and not all(live_rng_equals(ref['rng'])[k] for k in ('python', 'numpy', 'torch'))             # really different before restoring
    src = inspect.getsource(tw.load_checkpoint); assert "map_location='cpu'" in src and 'weights_only=False' in src
    ck2 = tw.load_checkpoint(path)
    # the loaded file itself equals what was saved, and the generator states are CPU byte tensors (what torch.set_rng_state requires)
    assert same(ck2, ref) == [], same(ck2, ref)[:5]
    assert ck2['rng']['torch'].device.type == 'cpu' and ck2['rng']['torch'].dtype == torch.uint8 and all(t.device.type == 'cpu' and t.dtype == torch.uint8 for t in ck2['rng']['cuda'])
    info = tw.restore(ck2, model2, opt2, sched2)
    # generators: bit-for-bit the saved ones, checked here independently of the wrapper
    live = live_rng_equals(ref['rng']); assert all(live.values()), live; assert all(info['rng_restored_bitwise'].values())
    # model / optimizer / scheduler: bit-for-bit the saved ones
    d = same(model2.state_dict(), ref['model'], 'model') + same(opt2.state_dict(), ref['optimizer'], 'optimizer') + same(sched2.state_dict(), ref['scheduler'], 'scheduler'); assert d == [], d[:5]
    assert (ck2['epoch'], ck2['global_step'], ck2['eval_history'], ck2['order_sha'], ck2['model_kind'], ck2['lr_after_epoch']) == (11, 22, hist, 'order-sha', kind, [lr0 * 0.5])
    assert ck2['sampler'] == dict(tw.SAMPLER_SPEC, next_set_epoch=11)                                    # sampler settings and the epoch the next set_epoch() gets
    assert opt2.param_groups[0]['lr'] == lr0 * 0.5 and sched2.last_epoch == 11 and sched2._step_count == ref['scheduler']['_step_count']
    # devices of the optimizer state tensors: equal to the parameters' (and to the optimizer that was never interrupted)
    dev_after = tw.optimizer_state_devices(opt2); assert dev_after == dev_before and dev_after['state_tensors'] > 0
    per = [(k, str(v.device), str(p.device)) for g in opt2.param_groups for p in g['params'] for k, v in opt2.state.get(p, {}).items() if torch.is_tensor(v)]; assert per and all(vd == pd for _, vd, pd in per)      # .get: indexing the defaultdict would insert an empty state entry
    # continuation after the restore equals the continuation without interruption: next random numbers, then one more epoch
    nxt2 = draw(); assert nxt2 == nxt
    order_next2 = train_epoch(model2, kind, opt2, loader2, ck2['epoch']); sched2.step(); assert order_next2 == order_next; cont2 = tw.build_checkpoint(model2, opt2, sched2, 12, 24, ck2['eval_history'], 'order-sha', kind); d = same(cont2, cont, 'continued'); assert d == [], d[:5]
    return dict(kind=kind, optimizer_state_tensors=dev_after['state_tensors'], optimizer_state_devices_by_key=dev_after['devices_by_key'], parameter_devices=dev_after['parameter_devices'], optimizer_state_keys=sorted({k for k, _, _ in per}),
                lr_at_checkpoint=opt2.param_groups[0]['lr'], scheduler_last_epoch=11, cuda_generators_in_checkpoint=len(ck2['rng']['cuda']), sampler=tw.sampler_desc(loader.sampler), loader_generator=None, sampler_state_in_checkpoint=ck2['sampler'], next_epoch_order_equal_after_restore=True,
                rng_restored_bitwise=live, file_content_equals_saved=True, model_optimizer_scheduler_bitwise=True, next_random_numbers_equal=True, one_more_epoch_bitwise_equal=True, compat=compat,
                checkpoint_sha256=hashlib.sha256(path.read_bytes()).hexdigest())

if TMP.exists(): shutil.rmtree(TMP)
TMP.mkdir()
for kind in ('gate', 'noagent', 'autobot'):
    name = f't11_checkpoint_roundtrip_{kind}'
    try: RES['records'][kind] = roundtrip(kind); RES['tests'].append(dict(name=name, passed=True))
    except Exception as e: RES['tests'].append(dict(name=name, passed=False, error=type(e).__name__ + ': ' + str(e)[:400], tb=traceback.format_exc()[-900:]))
shutil.rmtree(TMP)
RES['passed'] = sum(t['passed'] for t in RES['tests']); RES['failed'] = sum(not t['passed'] for t in RES['tests']); RES['torch'] = torch.__version__; RES['cuda_available'] = torch.cuda.is_available()
RES['wrapper_sha256'] = hashlib.sha256((HERE.parent / 'impl_v2/train_wrapper.py').read_bytes()).hexdigest(); RES['load_checkpoint_source'] = inspect.getsource(tw.load_checkpoint)
RES['limit'] = 'no GPU in this test: CUDA generator list is empty; CUDA generator restore and GPU-side optimizer-state devices are verified in the smoke resume processes'
(HERE / 'test_checkpoint_roundtrip_results.json').write_text(json.dumps(RES, indent=1)); print(json.dumps({k: v for k, v in RES.items() if k != 'load_checkpoint_source'})[:3500])
