"""Follow-up 1: produce tests_v2/test_all.py and tests_v2/test_checkpoint_roundtrip.py from the frozen tests/ versions by exact string replacement (tests/ is only read)."""
import hashlib, io
def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, s):
    assert '\r' not in s
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha('tests/test_all.py') == 'ab38acc4bab4b7a155073c0490b78611f58266a992117b5c192cf49b0fe7df01' and sha('tests/test_checkpoint_roundtrip.py') == 'ebf6832430add07ec5ef6522f87eee9fcfd9541b728993a89e644fec3b2b1e03'
s = rd('tests/test_all.py')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# test_all.py: only the implementation directory changes (impl -> impl_v2); the tests themselves are unchanged
rep("sys.path.insert(0, str(HERE.parent / 'impl'))", "sys.path.insert(0, str(HERE.parent / 'impl_v2'))")
wr('tests_v2/test_all.py', s)

s = rd('tests/test_checkpoint_roundtrip.py')
rep("train_wrapper.make_loader / build_optim / build_checkpoint / save_checkpoint / load_checkpoint / restore / rng_state.\n",
    "train_wrapper.make_loader / epoch_order / build_optim / build_checkpoint / save_checkpoint / load_checkpoint / restore / rng_state.\n"
    "v2 (follow-up 1): the loader carries the native sampler (DistributedSampler, reshuffled every epoch); its whole state is the epoch number, which the checkpoint stores; the resumed side uses a NEW loader object.\n")
rep("Run: CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1", "Run: PYTHONHASHSEED=20261013 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1")
rep("os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'                 # asserted by the wrapper at import; has no effect on the CPU\n",
    "os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'                 # asserted by the wrapper at import; has no effect on the CPU\n"
    "assert os.environ.get('PYTHONHASHSEED') == '20261013'             # must come from the launch command\n"
    "os.environ['PL_GLOBAL_SEED'] = '20261013'                         # set by pl.seed_everything in a real run; the sampler reads it\n")
rep("sys.path.insert(0, str(HERE.parent / 'impl'))", "sys.path.insert(0, str(HERE.parent / 'impl_v2'))")
rep('''def train_epoch(model, kind, opt, loader):
    """the wrapper's training step: forward, zero_grad, backward, clip at 5, step"""
    for b in loader:
        _, loss = tw.forward(model, kind, b); ''', '''def train_epoch(model, kind, opt, loader, epoch):
    """the wrapper's epoch: set_epoch(<epochs completed>), then per batch forward, zero_grad, backward, clip at 5, step. Returns the epoch's index sequence."""
    order = tw.epoch_order(loader, epoch)
    for b in loader:
        _, loss, _ = tw.forward(model, kind, b); ''')
rep("opt.step()\ndef draw()", "opt.step()\n    return order\ndef draw()")
rep('''    ds = SynthDS(); loader = tw.make_loader(ds, list(range(len(ds))), 4, 0)
    # sampler: the wrapper's loader has no random generator of its own, so there is nothing sampler-specific to save
    assert type(loader.sampler) is torch.utils.data.SequentialSampler and loader.generator is None and getattr(loader.sampler, 'generator', None) is None and loader.num_workers == 0
''', '''    ds = SynthDS(); loader = tw.make_loader(ds, list(range(len(ds))), 4, 0)
    # sampler: DistributedSampler(shuffle=True, seed, num_replicas=1): the order of an epoch is a function of (n, seed, epoch) only; the loader has no generator of its own; the epoch number is all there is to save
    assert type(loader.sampler) is torch.utils.data.distributed.DistributedSampler and tw.sampler_desc(loader.sampler) == tw.SAMPLER_SPEC and loader.generator is None and loader.num_workers == 0
''')
rep("    for _ in range(11): train_epoch(model, kind, opt, loader); sched.step()\n",
    "    orders = []\n    for e in range(11): orders.append(train_epoch(model, kind, opt, loader, e)); sched.step()\n"
    "    assert len({tuple(o) for o in orders}) > 1                                                 # the order really changes between epochs\n")
rep("    nxt = draw(); train_epoch(model, kind, opt, loader); sched.step(); cont =", "    nxt = draw(); order_next = train_epoch(model, kind, opt, loader, 11); sched.step(); cont =")
rep("model2 = new_model(1234); opt2, sched2, _, _, _ = tw.build_optim(model2, kind, lr, cfg); torch.manual_seed(97); draw()\n",
    "model2 = new_model(1234); opt2, sched2, _, _, _ = tw.build_optim(model2, kind, lr, cfg); torch.manual_seed(97); draw()\n"
    "    loader2 = tw.make_loader(SynthDS(), list(range(len(ds))), 4, 0); assert loader2.sampler is not loader.sampler and loader2.sampler.epoch == 0      # a new loader, as in a new process\n")
rep("    assert (ck2['epoch'], ck2['global_step'], ck2['eval_history'], ck2['order_sha'], ck2['model_kind'], ck2['lr_after_epoch']) == (11, 22, hist, 'order-sha', kind, [lr0 * 0.5])\n",
    "    assert (ck2['epoch'], ck2['global_step'], ck2['eval_history'], ck2['order_sha'], ck2['model_kind'], ck2['lr_after_epoch']) == (11, 22, hist, 'order-sha', kind, [lr0 * 0.5])\n"
    "    assert ck2['sampler'] == dict(tw.SAMPLER_SPEC, next_set_epoch=11)                                    # sampler settings and the epoch the next set_epoch() gets\n")
rep("    train_epoch(model2, kind, opt2, loader); sched2.step(); cont2 =", "    order_next2 = train_epoch(model2, kind, opt2, loader2, ck2['epoch']); sched2.step(); assert order_next2 == order_next; cont2 =")
rep("sampler=type(loader.sampler).__name__, loader_generator=None,", "sampler=tw.sampler_desc(loader.sampler), loader_generator=None, sampler_state_in_checkpoint=ck2['sampler'], next_epoch_order_equal_after_restore=True,")
rep("(HERE.parent / 'impl/train_wrapper.py')", "(HERE.parent / 'impl_v2/train_wrapper.py')")
wr('tests_v2/test_checkpoint_roundtrip.py', s)

# small corrections to the new test file are made in place (it is new in this follow-up)
import ast
for f in ('tests_v2/test_all.py', 'tests_v2/test_checkpoint_roundtrip.py', 'tests_v2/test_followup1.py'): ast.parse(rd(f)); print('syntax ok', f, sha(f))
