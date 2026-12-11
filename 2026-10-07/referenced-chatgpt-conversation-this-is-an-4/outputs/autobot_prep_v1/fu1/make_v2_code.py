"""Follow-up 1: produce impl_v2/simple_models.py and impl_v2/train_wrapper.py from the frozen smoke-3 versions in impl/ by exact string replacement.
Run from the round directory: python fu1/make_v2_code.py   (impl/ is only read; impl_v2/metrics.py and impl_v2/autobot_optim_compat.py are byte copies)"""
import hashlib, io, shutil

def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, s):
    assert '\r' not in s
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

assert sha('impl/train_wrapper.py') == 'cefc483e5c71cacb36bf0190247e2ad6bbe2f03ca85411916b958c5eda3ed53f'
assert sha('impl/simple_models.py') == 'f3c83b69d1e4435b48e75f3e7ab3ae9592ec18615e29e6a040f15b0dcfa3a0b3'
for n in ('metrics.py', 'autobot_optim_compat.py'): shutil.copyfile('impl/' + n, 'impl_v2/' + n)

# ---------------- simple_models v2: loss on the valid future steps only
s = rd('impl/simple_models.py')
old = s[s.index('def simple_loss(out, input_dict):'):s.index('def constant_velocity(input_dict):')]
new = '''def simple_loss(out, input_dict):
    """L = L_reg + 1.0 * L_cls, computed on the VALID future steps only (center_gt_trajs_mask).
    Per sample: ADE of every mode = mean Euclidean distance over that sample's valid future steps; best mode = smallest such ADE (first minimum on exact ties);
    L_reg = that ADE of the best mode; L_cls = cross-entropy with the best mode as label (unchanged). The batch value is the mean over the samples.
    A sample without any valid future step takes part in nothing (neither loss nor best-mode selection); their number is returned as n_excluded.
    A batch in which no sample has a valid future step raises. Ground truth at invalid steps is replaced by zeros before any arithmetic, so its values cannot matter."""
    pred, logits = out['predicted_trajectory'], out['logits']
    gt = input_dict['center_gt_trajs'][..., :2].float()                                          # (B,30,2)
    valid = input_dict['center_gt_trajs_mask'].bool()                                            # (B,30)
    assert gt.shape[1:] == (T_FUT, 2) and valid.shape == gt.shape[:2], (gt.shape, valid.shape)
    n_valid = valid.sum(-1)                                                                      # (B,)
    keep = n_valid > 0; n_excluded = int((~keep).sum())
    if n_excluded == keep.numel(): raise RuntimeError('simple_loss: no sample of the batch has a valid future step')
    if n_excluded:                                                                               # drop them before anything is computed
        pred, logits, gt, valid, n_valid = pred[keep], logits[keep], gt[keep], valid[keep], n_valid[keep]
    gt = torch.where(valid.unsqueeze(-1), gt, torch.zeros_like(gt))
    dist = torch.linalg.vector_norm(pred - gt.unsqueeze(1), dim=-1)                              # (b,6,30)
    dist = torch.where(valid.unsqueeze(1), dist, torch.zeros_like(dist))
    ade = dist.sum(-1) / n_valid.unsqueeze(1).to(dist.dtype)                                     # (b,6): mean over the valid steps
    best = ade.argmin(1)                                                                         # first minimum on ties
    l_reg = ade.gather(1, best.unsqueeze(1)).squeeze(1).mean()
    l_cls = F.cross_entropy(logits, best.detach())
    return l_reg + 1.0 * l_cls, dict(l_reg=l_reg.detach(), l_cls=l_cls.detach(), best=best.detach(), n_excluded=n_excluded, n_used=int(keep.sum()), ade=ade.detach())


'''
assert s.count(old) == 1; wr('impl_v2/simple_models.py', s.replace(old, new))

# ---------------- train_wrapper v2
s = rd('impl/train_wrapper.py')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)

rep('''  CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B train_wrapper.py --model autobot --spec SPEC.json --run-dir DIR --epochs 100
Differences from UniTraj train.py are listed in the report (item 8). No UniTraj / ScenarioNet / devkit source is modified."""''',
'''  PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B train_wrapper.py --model autobot --spec SPEC.json --run-dir DIR --epochs 100
Differences from UniTraj train.py are listed in the report (item 8). No UniTraj / ScenarioNet / devkit source is modified.
v2 (follow-up 1):
 (1) the training sampler reproduces the native one: UniTraj train.py (non-debug, strategy "ddp") under Lightning 2.6.0 replaces the loader's SequentialSampler by
     DistributedSampler(shuffle=True, seed=PL_GLOBAL_SEED, drop_last=False) and calls set_epoch(<epochs completed>) before every epoch; one card -> num_replicas=1, rank=0 (no process group is initialised);
 (2) PYTHONHASHSEED=20261013 must be set before the process starts;
 (3) the simple models' loss uses the valid future steps only (simple_models.simple_loss);
 (4) evaluation stops on an invalid future step."""''')
rep('''assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('WANDB_MODE') == 'disabled'
''', '''assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('WANDB_MODE') == 'disabled'
assert os.environ.get('PYTHONHASHSEED') == '20261013' and sys.flags.hash_randomization == 1, 'PYTHONHASHSEED=20261013 must be set in the launch command, before the process starts'
''')
rep("from torch.utils.data import DataLoader, Subset\n", "from torch.utils.data import DataLoader, Subset\nfrom torch.utils.data.distributed import DistributedSampler\n")
rep("np.random.seed(SEED); random.seed(SEED); pl.seed_everything(SEED, workers=True)\n",
    "np.random.seed(SEED); random.seed(SEED); pl.seed_everything(SEED, workers=True)\n"
    "    assert os.environ.get('PL_GLOBAL_SEED') == str(SEED)                                             # the seed Lightning hands to the DistributedSampler it injects\n")
rep("def numeric_state():\n    s = dict(CUBLAS_WORKSPACE_CONFIG=os.environ.get('CUBLAS_WORKSPACE_CONFIG'), ",
    "def numeric_state():\n    s = dict(PYTHONHASHSEED=os.environ.get('PYTHONHASHSEED'), hash_randomization_flag=sys.flags.hash_randomization, hash_probe=hash('autobot-prep-v1-hashseed-probe'),\n"
    "             CUBLAS_WORKSPACE_CONFIG=os.environ.get('CUBLAS_WORKSPACE_CONFIG'), ")
rep("    assert s['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8' and ", "    assert s['PYTHONHASHSEED'] == '20261013' and s['hash_randomization_flag'] == 1 and s['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8' and ")
rep('''def make_loader(train_ds, tr_idx, bs, num_workers):
    """as UniTraj train.py: no shuffle argument (SequentialSampler, no generator of its own), drop_last False, the dataset's collate_fn"""
    return DataLoader(Subset(train_ds, tr_idx), batch_size=bs, num_workers=num_workers, drop_last=False, collate_fn=train_ds.collate_fn)
''', '''SAMPLER_SPEC = dict(type='torch.utils.data.distributed.DistributedSampler', shuffle=True, seed=SEED, num_replicas=1, rank=0, drop_last=False)      # as measured on the native Trainer (fu1/native_sampler_probe.json)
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
''')
rep("def build_checkpoint(model, opt, sched, epoch, step, history, order_sha, kind):\n    return dict(",
    "def build_checkpoint(model, opt, sched, epoch, step, history, order_sha, kind):\n"
    "    # sampler: its whole state is the epoch number (the next epoch calls set_epoch(epoch)); the fixed settings are stored and asserted on resume\n    return dict(")
rep("                lr_after_epoch=[g['lr'] for g in opt.param_groups])\n", "                lr_after_epoch=[g['lr'] for g in opt.param_groups], sampler=dict(SAMPLER_SPEC, next_set_epoch=epoch))\n")
rep('''        out, loss = model(batch); return dict(predicted_trajectory=out['predicted_trajectory'][..., :2], predicted_probability=out['predicted_probability']), loss
    out = model(batch['input_dict']); loss, _ = sm.simple_loss(out, batch['input_dict']); return out, loss
''', '''        out, loss = model(batch); return dict(predicted_trajectory=out['predicted_trajectory'][..., :2], predicted_probability=out['predicted_probability']), loss, None
    out = model(batch['input_dict']); loss, aux = sm.simple_loss(out, batch['input_dict']); return out, loss, aux['n_excluded']       # loss on the valid future steps only
''')
rep('''            b = to_device(val_ds.collate_fn([val_ds[i]]), dev); assert b['batch_size'] == 1 and b['input_dict']['obj_trajs'].shape[0] == 1
            out, loss = forward(model, kind, b)
''', '''            b = to_device(val_ds.collate_fn([val_ds[i]]), dev); assert b['batch_size'] == 1 and b['input_dict']['obj_trajs'].shape[0] == 1
            check_eval_future_valid(b['input_dict']['center_gt_trajs_mask'], b['input_dict']['scenario_id'][0], epoch)
            out, loss, _ = forward(model, kind, b)
''')
rep("            assert bool(b['input_dict']['center_gt_trajs_mask'][0].all())\n", "")
rep("def evaluate(model, kind, val_ds, val_idx, val_meta, dev, run, epoch, step):\n",
    "def check_eval_future_valid(mask, sid, epoch):\n"
    "    \"\"\"the evaluation metrics average over all 30 future steps: an invalid future step stops the run, it is never handled silently\"\"\"\n"
    "    m = mask.bool()\n"
    "    if tuple(m.shape) != (1, 30) or not bool(m.all()): raise RuntimeError(f'evaluation: invalid future step(s) in window {sid} at eval epoch {epoch}: {int((~m).sum())} invalid, mask shape {tuple(m.shape)}')\n\n"
    "def evaluate(model, kind, val_ds, val_idx, val_meta, dev, run, epoch, step):\n")
rep("ap.add_argument('--resume', action='store_true'); ap.add_argument('--lr', type=float, default=None); a = ap.parse_args()\n",
    "ap.add_argument('--resume', action='store_true'); ap.add_argument('--lr', type=float, default=None)\n"
    "    ap.add_argument('--keep-epoch-states', action='store_true', help='test facility: also keep model / optimizer / scheduler state of every epoch end (state_epoch_XXX.pt)'); a = ap.parse_args()\n")
rep("# dataset order kept (one-time shuffle done by the UniTraj loader)", "# dataset order kept (per-path shuffle done once by the UniTraj loader); the sampler permutes it anew every epoch")
rep("    loader = make_loader(train_ds, tr_idx, bs, cfg.load_num_workers); assert type(loader.sampler).__name__ == 'SequentialSampler' and loader.generator is None      # no generator of its own to save\n",
    "    loader = make_loader(train_ds, tr_idx, bs, cfg.load_num_workers); assert type(loader.sampler) is DistributedSampler and loader.generator is None and len(loader.dataset) == len(tr_idx)      # sampler state = epoch number only\n"
    "    sub_ids = [tr_ids[i] for i in tr_idx]\n")
rep("        ck = load_checkpoint(run / 'last.pt'); assert ck['order_sha'] == order_sha and ck['model_kind'] == a.model\n",
    "        ck = load_checkpoint(run / 'last.pt'); assert ck['order_sha'] == order_sha and ck['model_kind'] == a.model and ck['sampler'] == dict(SAMPLER_SPEC, next_set_epoch=ck['epoch'])\n")
rep("                loader=dict(sampler=type(loader.sampler).__name__, shuffle=False, drop_last=loader.drop_last, num_workers=loader.num_workers, collate='AutoBotDataset.collate_fn'),",
    "                loader=dict(sampler=sampler_desc(loader.sampler), sampler_total_size=loader.sampler.total_size, set_epoch='before every epoch, with the number of epochs completed', drop_last=loader.drop_last, num_workers=loader.num_workers, collate='AutoBotDataset.collate_fn'),")
rep('''        t0 = time.time(); model.train(); lr_now = [g['lr'] for g in opt.param_groups]; recs = []
        for batch in loader:
            batch = to_device(batch, dev); out, loss = forward(model, a.model, batch)
''', '''        t0 = time.time(); model.train(); lr_now = [g['lr'] for g in opt.param_groups]; recs = []
        order = epoch_order(loader, epoch); read_ids = []                                            # native: set_epoch(<epochs completed>) before the epoch
        for batch in loader:
            read_ids += [str(x) for x in batch['input_dict']['scenario_id']]
            batch = to_device(batch, dev); out, loss, n_excl = forward(model, a.model, batch)
''')
rep("params_updated=delta > 0, lr=lr_now))\n",
    "params_updated=delta > 0, lr=lr_now, excluded_no_valid_future=n_excl))\n"
    "        assert read_ids == [sub_ids[j] for j in order], 'samples were not read in the sampler order'\n")
rep("        epoch += 1\n        with (run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\\n') for r in recs]\n",
    "        epoch += 1; m_sha, o_sha = state_sha(model, opt)\n        with (run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\\n') for r in recs]\n"
    "        with (run / 'order.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=epoch - 1, n=len(order), indices=order)) + '\\n')\n")
rep("f.write(json.dumps(dict(epoch=epoch, lr_during=lr_now, lr_after_scheduler_step=[g['lr'] for g in opt.param_groups], ",
    "f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=epoch - 1, order_indices_sha256=ints_sha(order), order_ids_sha256=hashlib.sha256('|'.join(read_ids).encode()).hexdigest(), model_sha256=m_sha, optimizer_state_sha256=o_sha,\n"
    "                                                                         lr_during=lr_now, lr_after_scheduler_step=[g['lr'] for g in opt.param_groups], ")
rep("        if is_eval: save_checkpoint(ck, run / f'ckpt_epoch_{epoch:03d}.pt')                                   # kept for every evaluation epoch\n",
    "        if is_eval: save_checkpoint(ck, run / f'ckpt_epoch_{epoch:03d}.pt')                                   # kept for every evaluation epoch\n"
    "        if a.keep_epoch_states: save_checkpoint(dict(epoch=epoch, model=ck['model'], optimizer=ck['optimizer'], scheduler=ck['scheduler'], rng=ck['rng']), run / f'state_epoch_{epoch:03d}.pt')\n")
wr('impl_v2/train_wrapper.py', s)
import ast
for f in ('impl_v2/train_wrapper.py', 'impl_v2/simple_models.py'): ast.parse(rd(f)); print('syntax ok', f, sha(f))
