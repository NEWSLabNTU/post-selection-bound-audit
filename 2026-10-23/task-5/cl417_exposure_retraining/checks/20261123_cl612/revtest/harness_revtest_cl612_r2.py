"""r2 (supersedes harness_revtest_cl612.py, which stays with its record revtest_01): the review (records/review_01, revision F4) found
cases the r1 harness cannot make.  r2 adds an optional fourth argument, a JSON object of case options, each off by default so that a case
without options runs exactly as in r1:
  strategy_model "separate"  trainer.strategy.model is a deep copy, not the model (a wrapper swapped in);
  forward "copy"             the training step calls forward on a deep copy made before the loop, so no hook on the model's submodules fires;
  save_limit_bytes N         the InitialStateRecord gets limits whose save_hard_limit_bytes is N (a recording that cannot be saved);
  np_buffer true             the model has a non-persistent buffer 'mask' (ones) that the forward multiplies in.
It also catches an exception from the loop and still prints the RESULT line, with 'raised' (type and message; null when none), and
reports the record's non-persistent buffer names and the first-forward record's at_first_step.

CL612 local test of the entry revision: one case, in its own process (started by run_revtest_cl612.py).

Imports train_entry.py (and the entry modules beside it) from SRC_DIR, builds the registered budget guard (LocalBudgetBackend), controlled
files, event buffer and PublishContext exactly as train_entry._reserved_run does, the entry's own build_loader over a stand-in dataset
wrapped in entry_samples.IdentityTrackingDataset, and the entry's own EntryRecorder (with InitialStateRecord when INITIAL is 1 and the
module has it), then drives the recorder through a stand-in loop in Lightning's order.  The model is a small AutoBot-like module on the
CPU: Linear, a TransformerEncoderLayer with dropout, LayerNorm, a non-contiguous parameter registered like AutoBot's 'pe', a buffer, and
Dropout; the training step calls model.forward(batch) directly, as BaseModel.training_step does.  An independent digest of the whole
model is taken by a forward pre-hook on the first submodule the forward calls, at the first forward only, with code written here.
Prints one RESULT line (JSON).  Writes only under OUT_DIR.

usage: python -I -B harness_revtest_cl612_r2.py SRC_DIR INITIAL OUT_DIR [OPTIONS_JSON]"""
import collections, copy, hashlib, json, math, os, random, sys

src, initial_flag, out = sys.argv[1], sys.argv[2] == '1', sys.argv[3]
OPTS = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}  # r2
sys.path.insert(0, src)
import numpy as np  # noqa: E402
import torch  # noqa: E402
from torch import nn  # noqa: E402

import train_entry  # noqa: E402  (from SRC_DIR; it puts its own folder first on sys.path for the entry modules)
import entry_budget  # noqa: E402
import entry_checkpoint  # noqa: E402
import entry_determinism  # noqa: E402
import entry_samples  # noqa: E402

assert os.path.dirname(os.path.abspath(train_entry.__file__)) == os.path.abspath(src), 'train_entry not from SRC_DIR'
SEED, EPOCHS, N, T, D = 20261007, 2, 24, 6, 16
torch.set_num_threads(1)
sha = lambda b: hashlib.sha256(b).hexdigest()


class Callback:  # stand-in for pytorch_lightning.callbacks.Callback: every hook a no-op
    pass


class MiniAutoBot(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Linear(2, D)
        self.blocks = nn.TransformerEncoder(nn.TransformerEncoderLayer(d_model=D, nhead=4, dim_feedforward=32, dropout=0.1), num_layers=1,
                                            enable_nested_tensor=False)
        self.norm = nn.LayerNorm(D)
        self.head = nn.Linear(D, 2)
        pe = torch.zeros(T, D)
        position = torch.arange(0, T, dtype=torch.float).unsqueeze(1)
        div = torch.exp(torch.arange(0, D, 2).float() * (-math.log(10000.0) / D))
        pe[:, 0::2] = torch.sin(position * div)
        pe[:, 1::2] = torch.cos(position * div)
        self.register_parameter('pe', nn.Parameter(pe.unsqueeze(0).transpose(0, 1), requires_grad=False))  # as autobot.py:125-126
        self.register_buffer('scale', torch.tensor(0.5))
        self.drop = nn.Dropout(0.2)
        if OPTS.get('np_buffer'):  # r2
            self.register_buffer('mask', torch.ones(D), persistent=False)

    def forward(self, batch):
        x, y = batch['input_dict']['x'], batch['input_dict']['y']
        h = self.encoder(x).transpose(0, 1)
        if OPTS.get('np_buffer'):  # r2
            h = h * self.mask
        h = h + self.pe[:h.size(0)]
        h = self.blocks(h)
        pred = self.head(self.drop(self.norm(h))).transpose(0, 1)
        return ((pred - y) ** 2).mean() * self.scale


class Synthetic:
    def __init__(self):
        g = torch.Generator().manual_seed(123)
        self.x = torch.randn(N, T, 2, generator=g)
        self.y = torch.randn(N, T, 2, generator=g)

    def __len__(self):
        return N

    def __getitem__(self, i):
        return {'x': self.x[i], 'y': self.y[i]}

    def collate_fn(self, records):
        return {'input_dict': {'x': torch.stack([r['x'] for r in records]), 'y': torch.stack([r['y'] for r in records])}}


class SchedulerConfig:
    def __init__(self, scheduler):
        self.scheduler = scheduler


class Strategy:
    def __init__(self, model):
        self.model = model


class Trainer:  # the attributes EntryRecorder and record_initial_state read
    def __init__(self, model, optimizer, scheduler, loader):
        self.global_step, self.current_epoch, self.is_global_zero = 0, 0, True
        self.optimizers = [optimizer]
        self.lr_scheduler_configs = [SchedulerConfig(scheduler)]
        self.train_dataloader = loader
        self.lightning_module = model
        self.strategy = Strategy(model)


def independent_digest(model):
    """Written here, not taken from the entry: per-entry SHA-256 of the CPU bytes, and the 11-22 aggregate."""
    state = model.state_dict()
    per = collections.OrderedDict()
    copies = collections.OrderedDict()
    copies._metadata = state._metadata
    for name in state:
        t = state[name].detach().to('cpu')
        copies[name] = t
        per[name] = hashlib.sha256(t.contiguous().numpy().tobytes()).hexdigest()
    return per, sha(json.dumps(dict(per), sort_keys=True).encode()), copies


os.makedirs(out)
root = os.path.join(out, 'root')
harness_dir = os.path.join(out, 'harness')
os.makedirs(harness_dir)
entry_determinism.enable_strict_determinism(torch)
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
model = MiniAutoBot()
generator = torch.Generator()
generator.manual_seed(SEED)
values = {'devices': 1, 'train_batch_size': 4, 'load_num_workers': 0, 'train_shuffle': True, 'drop_last': False, 'accelerator': 'cpu',
          'strategy': 'auto'}
rt = train_entry.Runtime()
rt.torch, rt.np, rt.CallbackBase, rt.DataLoader = torch, np, Callback, torch.utils.data.DataLoader
tracking = entry_samples.IdentityTrackingDataset(Synthetic())
loader = train_entry.build_loader(rt, values, tracking, None, generator)
limits = entry_budget.BudgetLimits(512 << 20, 64 << 20, 64 << 20, 8 << 20, 8 << 20, 0)
run_id = 'r' * 32
run_dir = os.path.join(root, 'runs', run_id)
backend = entry_budget.LocalBudgetBackend(root, 512 << 20, 0, out)
guard = entry_budget.BudgetGuard(limits, backend, os.path.join(run_dir, 'budget_log.jsonl'))
files = entry_budget.ControlledFiles(root, guard)
guard.open(files)
files.make_root()
files.makedirs(os.path.join(root, 'runs'))
files.makedirs(run_dir)
files.makedirs(os.path.join(root, 'checkpoints'))
events = train_entry.EventBuffer()
events.attach(files, os.path.join(run_dir, 'run_events.jsonl'))
ctx = entry_checkpoint.PublishContext(torch, np, generator, os.path.join(root, 'RUN_LINEAGE.jsonl'), os.path.join(root, 'checkpoints'), run_id,
                                      'b' + run_id[:16], guard, {'binding_config_sha256': 'stand-in'}, None, events, files, 'standin-root')
has_initial = hasattr(train_entry, 'InitialStateRecord')
initial_limits = limits if 'save_limit_bytes' not in OPTS else entry_budget.BudgetLimits(512 << 20, OPTS['save_limit_bytes'], 64 << 20, 8 << 20, 8 << 20, 0)  # r2
initial = train_entry.InitialStateRecord(initial_limits, model) if (initial_flag and has_initial) else None
recorder = train_entry.build_recorder(rt, ctx, values, run_dir, files, initial) if has_initial else train_entry.build_recorder(rt, ctx, values, run_dir, files)
optimizer = torch.optim.Adam(model.parameters(), lr=0.001, eps=0.0001)
scheduler = torch.optim.lr_scheduler.MultiStepLR(optimizer, milestones=[1], gamma=0.5)
trainer = Trainer(model, optimizer, scheduler, loader)
if OPTS.get('strategy_model') == 'separate':  # r2
    trainer.strategy = Strategy(copy.deepcopy(model))
forward_model = copy.deepcopy(model) if OPTS.get('forward') == 'copy' else model  # r2: made before any hook is registered
independent = {}


def first_forward_hook(module, args):
    if not independent:
        per, agg, copies = independent_digest(model)
        independent.update(per=per, agg=agg)
        path = os.path.join(harness_dir, 'independent_state.pt')
        entry_budget.save_state_bounded(torch, copies, path, 64 << 20, None)
        independent['state_sha256'] = sha(open(path, 'rb').read())


model.encoder.register_forward_pre_hook(first_forward_hook)
if initial is not None:
    initial.build_point = train_entry.build_point_digests(model)  # as _reserved_run does, right before fit
model.train()
forward_model.train()
recorder.on_train_start(trainer, model)
ckpt_sha = []
raised = None
try:  # r2: an exception from the loop is reported in RESULT
    for epoch in range(EPOCHS):
        trainer.current_epoch = epoch
        recorder.on_train_epoch_start(trainer, model)
        for batch_idx, batch in enumerate(iter(loader)):
            recorder.on_train_batch_start(trainer, model, batch, batch_idx)
            loss = forward_model.forward(batch)  # BaseModel.training_step: self.forward(batch)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            trainer.global_step += 1
            recorder.on_train_batch_end(trainer, model, {'loss': loss}, batch, batch_idx)
        scheduler.step()
        ctx.completed = epoch + 1
        path = os.path.join(harness_dir, 'epoch_%d.pt' % (epoch + 1))
        torch.save({'state_dict': model.state_dict(), 'optimizer': optimizer.state_dict(), 'scheduler': scheduler.state_dict(),
                    'rng': {'torch': torch.get_rng_state(), 'numpy': np.random.get_state(), 'python': random.getstate(), 'loader': generator.get_state()}},
                   path)
        ckpt_sha.append(sha(open(path, 'rb').read()))
    recorder.on_train_end(trainer, model)
except Exception as exc:
    raised = '%s: %s' % (type(exc).__name__, str(exc)[:300])


def file_sha(name):
    p = os.path.join(run_dir, name)
    return sha(open(p, 'rb').read()) if os.path.isfile(p) else None


record_path = os.path.join(run_dir, 'initial_state_record.json')
record = json.load(open(record_path, encoding='utf-8')) if os.path.isfile(record_path) else None
ev = [json.loads(line) for line in open(os.path.join(run_dir, 'run_events.jsonl'), encoding='utf-8')]
budget_rows = [json.loads(line) for line in open(os.path.join(run_dir, 'budget_log.jsonl'), encoding='utf-8')] if os.path.isfile(os.path.join(run_dir, 'budget_log.jsonl')) else []
result = {'src': src, 'initial': initial_flag, 'has_initial_class': has_initial, 'train_entry_sha256': sha(open(train_entry.__file__, 'rb').read()),
          'step_log_sha256': file_sha('step_log_rank0.jsonl'), 'exposure_sha256': file_sha('exposure_rank0.jsonl'), 'checkpoint_sha256': ckpt_sha,
          'run_dir_files': sorted(os.listdir(run_dir)), 'independent_param_bytes_sha256': independent.get('agg'),
          'independent_state_sha256': independent.get('state_sha256'), 'record': record is not None, 'raised': raised, 'options': OPTS}
if record is not None:
    per_rec = dict((e['name'], e['sha256']) for e in record['entries'])
    result.update(record_param_bytes_sha256=record['param_bytes_sha256'],
                  record_entries_equal_independent=per_rec == dict(independent.get('per', {})),
                  record_equals_independent=record['param_bytes_sha256'] == independent.get('agg') and per_rec == dict(independent.get('per', {}))
                  and record['state_file']['sha256'] == independent.get('state_sha256'),
                  state_file_equals_independent=record['state_file']['sha256'] == independent.get('state_sha256'),
                  rng_unchanged=record['rng_unchanged'], build_point_equal=record['build_point']['equal_to_first_pass'], position=record['position'],
                  pl_module_is_built_model=record['objects']['pl_module_is_built_model'], entry_count=record['entry_count'],
                  kinds=sorted(set(e['kind'] for e in record['entries'])), devices=sorted(set(e['device'] for e in record['entries'])),
                  non_persistent=[e['name'] for e in record.get('non_persistent_buffers', [])],
                  objects=dict((k, record['objects'][k]) for k in ('pl_module_is_built_model', 'lightning_module_is_pl_module', 'strategy_model_is_pl_module')))
ff_path = os.path.join(run_dir, 'initial_state_first_forward.json')
if os.path.isfile(ff_path):
    ff = json.load(open(ff_path, encoding='utf-8'))
    result['first_forward'] = {'equal_to_batch_start': ff['equal_to_batch_start'], 'module': ff['module'], 'global_step': ff['position']['global_step'],
                               'at_first_step': ff.get('at_first_step'), 'differing_non_persistent': ff.get('differing_non_persistent'),
                               'rng_equal_to_batch_start_after': ff['rng_equal_to_batch_start_after'],
                               'equals_independent': ff['param_bytes_sha256'] == independent.get('agg'),
                               'events': sum(1 for e in ev if e.get('kind') == 'initial_state_first_forward')}
    result['first_forward_info'] = {'differing_entries': ff['differing_entries'], 'cuda_allocations': ff['cuda_allocations']}
else:
    result['first_forward'] = None
result['recorded_events'] = sum(1 for e in ev if e.get('kind') == 'initial_state_recorded')
result['initial_state_budget_rows'] = [r.get('event') for r in budget_rows if r.get('epoch') == 'initial_state']
result['initial_state_budget_rows_passed'] = [r.get('passed') for r in budget_rows if r.get('epoch') == 'initial_state' and r.get('event') == 'after_save']
print('RESULT ' + json.dumps(result, sort_keys=True))
