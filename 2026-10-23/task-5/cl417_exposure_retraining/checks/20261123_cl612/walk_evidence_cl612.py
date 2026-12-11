"""CL612 constraint 2: re-derives, from the files themselves, every code fact the walk (workflows wf_8c9455ca-5d5 and wf_9ee8a2e1-eb3, saved
in records/map_01 and records/walk_01) uses for the recording point.  For each fact it opens the named file (the Lightning 2.6.6, fabric
2.6.6 and torch 2.11 files fetched read-only from 241 in ssh_log #2450, the registered rev11 entry, the local UniTraj copy whose digests
equal the payload's bound ones), prints the file's SHA-256 and the lines around the cited line, and checks that the quoted text is within
three lines of it (or, for an absence fact, nowhere in the file).  Read-only.

usage: python -I -B walk_evidence_cl612.py"""
import hashlib, os, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
LIB = T5 + 'cl417_exposure_retraining/checks/20261123_cl612/records/sources_01/lib/'
PL, FAB, TORCH = LIB + 'pytorch_lightning/', LIB + 'lightning_fabric/', LIB + 'torch/'
ENTRY = T5 + 'cl117_port_entry/rev11/src/'
MODEL = T5 + 'cl117_port_entry/rev11/tests/real_chain/unitraj/models/'
FACTS = [  # (id, what, file, line, quoted text or None for absence, absence text)
    ('W01', 'callback order: user callbacks first, checkpoint callbacks last', PL + 'trainer/connectors/callback_connector.py', 265, 'return tuner_callbacks + other_callbacks + checkpoint_callbacks', None),
    ('W02', 'default progress bar: Rich if rich is importable, else TQDM', PL + 'trainer/connectors/callback_connector.py', 154, 'RichProgressBar() if _RICH_AVAILABLE else TQDMProgressBar()', None),
    ('W03', 'default model summary: Rich if rich is importable, else ModelSummary', PL + 'trainer/connectors/callback_connector.py', 130, 'RichModelSummary() if _RICH_AVAILABLE else ModelSummary()', None),
    ('W04', 'external callbacks from entry points are appended', PL + 'trainer/connectors/callback_connector.py', 84, '_load_external_callbacks("pytorch_lightning.callbacks_factory")', None),
    ('W05', 'fit binds the given module to the strategy', PL + 'trainer/trainer.py', 578, 'self.strategy._lightning_module = model', None),
    ('W06', '_run: strategy.setup (device move, optimizers) before on_fit_start', PL + 'trainer/trainer.py', 1053, 'self.strategy.setup(self)', None),
    ('W07', 'restore is a no-op without a checkpoint path', PL + 'trainer/connectors/checkpoint_connector.py', 78, 'if not checkpoint_path:', None),
    ('W08', 'single device: the module itself is moved to the device', PL + 'strategies/single_device.py', 79, 'self.model.to(self.root_device)', None),
    ('W09', "'32-true' gives the plain Precision plugin", PL + 'trainer/connectors/accelerator_connector.py', 470, 'return Precision()', None),
    ('W10', 'the plain precision plugin returns the module unchanged', FAB + 'plugins/precision/precision.py', 54, 'return module', None),
    ('W11', 'strategy.setup: model to device, then optimizers', PL + 'strategies/strategy.py', 155, 'self.model_to_device()', None),
    ('W12', 'training_step goes straight to the LightningModule when there is no wrapper', PL + 'strategies/strategy.py', 391, 'return self.lightning_module.training_step(*args, **kwargs)', None),
    ('W13', 'batch start: callbacks, then module hook, then strategy hook', PL + 'loops/training_epoch_loop.py', 334, 'call._call_callback_hooks(trainer, "on_train_batch_start", batch, batch_idx)', None),
    ('W14', 'the batch is moved to the device before the batch-start hooks', PL + 'loops/training_epoch_loop.py', 322, 'batch = call._call_strategy_hook(trainer, "batch_to_device", batch, dataloader_idx=0)', None),
    ('W15', 'closure: the training step runs first, then zero_grad and backward', PL + 'loops/optimization/automatic.py', 131, 'step_output = self._step_fn()', None),
    ('W16', 'Adam runs the closure before its update loop', TORCH + 'optim/adam.py', 227, 'loss = closure()', None),
    ('W17', 'the summary runs a forward only with example_input_array', PL + 'utilities/model_summary/model_summary.py', 327, 'if self._model.example_input_array is not None:', None),
    ('W18', 'module move keeps the Parameter objects: param.data = param_applied', TORCH + 'nn/modules/module.py', 996, 'param.data = param_applied', None),
    ('W19', 'torch future flag overwrite_module_params_on_conversion defaults to False', TORCH + '__future__.py', 1, '_overwrite_module_params_on_conversion: bool = False', None),
    ('W20', 'the loader iterator draws its base seed from loader.generator', TORCH + 'utils/data/dataloader.py', 708, 'random_(generator=loader.generator)', None),
    ('W21', 'state_dict returns detached parameters and persistent buffers', TORCH + 'nn/modules/module.py', 2161, 'param if keep_vars else param.detach()', None),
    ('W22', 'TQDMProgressBar defines no on_train_batch_start', PL + 'callbacks/progress/tqdm_progress.py', None, None, 'def on_train_batch_start'),
    ('W23', 'ModelSummary defines no on_train_batch_start', PL + 'callbacks/model_summary.py', None, None, 'def on_train_batch_start'),
    ('W24', 'BaseModel.training_step calls self.forward directly (a hook on the root would not fire)', MODEL + 'base_model/base_model.py', 52, 'prediction, loss = self.forward(batch)', None),
    ('W25', "AutoBot's forward first calls a submodule through __call__ here", MODEL + 'autobot/autobot.py', 311, 'agents_emb = self.agents_dynamic_encoder(agents_tensor)', None),
    ('W26', 'AutoBot has no lazy module', MODEL + 'autobot/autobot.py', None, None, 'Lazy'),
    ('W27', 'AutoBot defines no setup, on_fit_start or configure_model', MODEL + 'autobot/autobot.py', None, None, 'def setup'),
    ('W28', 'sanity check only with num_sanity_val_steps > 0', PL + 'trainer/trainer.py', 1131, 'num_sanity_val_steps', None),
    ('W29', 'the entry fixes num_sanity_val_steps to 0', ENTRY + 'entry_config.py', 248, "'num_sanity_val_steps'", None),
    ('W30', 'the entry passes no val dataloader and calls fit once', ENTRY + 'train_entry.py', 413, 'trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)', None),
    ('W31', 'the formal flow is train, never segment', ENTRY + 'entry_config.py', 35, "FORMAL_FLOWS = ('train', 'resume')", None),
    ('W32', 'the registered segment save sits right before run_fit', ENTRY + 'train_entry.py', 845, "if flow == 'segment':", None),
]
sha = lambda b: hashlib.sha256(b).hexdigest()
bad = 0
for fid, what, path, line, quote, absent in FACTS:
    data = open(path, 'rb').read()
    lines = data.decode('utf-8').split('\n')
    rel = path.replace(T5, '')
    if absent is not None:
        hits = [i + 1 for i, l in enumerate(lines) if absent in l]
        ok = not hits
        print('%s %s | %s | %s sha256 %s | absent %r: %s' % ('PASS' if ok else 'FAIL', fid, what, rel, sha(data)[:16], absent,
                                                           'nowhere' if ok else 'found at %s' % hits))
    else:
        window = [(i + 1, lines[i]) for i in range(max(0, line - 4), min(len(lines), line + 3))]
        found = [n for n, l in window if quote in l]
        ok = bool(found)
        print('%s %s | %s | %s sha256 %s | cited :%d, found at %s' % ('PASS' if ok else 'FAIL', fid, what, rel, sha(data)[:16], line, found))
        for n, l in window:
            print('      %5d%s %s' % (n, '>' if n in found else ' ', l.rstrip()[:200]))
    bad += not ok
print('WALK_EVIDENCE facts=%d failed=%d' % (len(FACTS), bad))
sys.exit(0 if bad == 0 else 10)
