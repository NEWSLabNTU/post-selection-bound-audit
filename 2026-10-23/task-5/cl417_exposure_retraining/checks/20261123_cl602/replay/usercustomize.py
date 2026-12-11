"""CL602 init-weight capture, outside the registered code (CL417 replay of an arm; not part of any formal run).

How it gets into the entry, and why only there: the replay's environment sets PYTHONUSERBASE to a private folder that holds this file as
lib/python3.10/site-packages/usercustomize.py, and CL602_CAPTURE_DIR to a new folder outside the run's output root.  Python's site module
imports usercustomize at start-up when the user site is enabled.  The registered chain starts the job and the launcher with -I -S (no site,
no environment), and the entry with -B under normal site (job_formal_local.py:927; entry_launcher.py:22, 126), so of the three only the
entry imports this file.  DataLoader workers are forked from the entry and import nothing new.

What it does: at import, only the standard library (os, sys): it adds one finder to sys.meta_path that answers for the single name
'pytorch_lightning' and for nothing else.  When the entry imports pytorch_lightning (train_entry.py:250), the finder removes itself, lets
the normal machinery find the package, and after the package has executed wraps Trainer.fit once.  The entry's only call of fit is
run_fit (train_entry.py:411-413, called once at 853) with the model built at 699, untouched since (train_entry.py:699-853).  On that call
the wrapper puts the original fit back, records, and then calls the original with the same arguments.

What it records, in CL602_CAPTURE_DIR, created exclusively:
  initial_model_state.pt   model.state_dict() written by the entry's own entry_budget.save_state_bounded, as the 11-22 rebuild did
                           (diag_init.py:34), so its SHA is comparable with initial_model_state_sha256 of that rebuild
  param_sha.json           per state_dict entry, the SHA-256 of the tensor's bytes (diag_init.py:38-39)
  init_capture.json        param_bytes_sha256 (diag_init.py:40), the file SHA, the random-state digests just before and just after the
                           recording (entry_determinism.py:65-78, the 'seeded' event's own format, plus the loader generator), devices,
                           dtypes, entry count, this file's SHA, pid, argv.
It reads tensors (detach, cpu on CPU tensors, contiguous, numpy, tobytes), hashes and writes files.  It draws no random number, moves
nothing to a device, touches no CUDA call, and changes no attribute of the model, the trainer or the loader.  Whether that is so is
measured, not assumed: the replay's step rows, sample order and epoch-1 checkpoint (with every random state) are compared bit for bit
with the real run's.  A failure of the recording raises, so the run stops before any training step instead of training unrecorded.

Nothing happens unless CL602_CAPTURE_DIR is set and this process runs train_entry.py."""
import os
import sys

_CAPTURE_DIR = os.environ.get('CL602_CAPTURE_DIR')
_STATE_LIMIT = 134217728  # budget_save_hard_limit_bytes of both arms' payloads, the limit the 11-22 rebuild passed (diag_init.py:34)
_SCHEMA = 'cl602-init-capture-v1'


def _argv():
    return list(getattr(sys, 'orig_argv', None) or getattr(sys, 'argv', None) or [])


def _is_entry():
    return any(os.path.basename(a) == 'train_entry.py' for a in _argv())


def _rng_digests(loader):
    import hashlib
    out = {}
    det = sys.modules.get('entry_determinism')
    np = sys.modules.get('numpy')
    torch = sys.modules.get('torch')
    if det is None or np is None or torch is None:
        raise RuntimeError('CL602 hook: entry_determinism, numpy or torch is not loaded at fit')
    out['python_state_sha256'] = det.python_state_sha()
    out['numpy_state_sha256'] = det.numpy_state_sha(np)
    out['torch_state_sha256'] = det.torch_state_sha(torch)
    gen = getattr(loader, 'generator', None)
    out['loader_generator_state_sha256'] = hashlib.sha256(gen.get_state().numpy().tobytes()).hexdigest() if gen is not None else None
    return out


def _write_new(path, data):
    with open(path, 'xb') as handle:
        handle.write(data)


def _capture(model, loader):
    import hashlib
    import json
    import time
    torch = sys.modules['torch']
    budget = sys.modules.get('entry_budget')
    if budget is None:
        raise RuntimeError('CL602 hook: entry_budget is not loaded at fit')
    record = {'schema': _SCHEMA, 'pid': os.getpid(), 'argv': _argv(), 'time_unix_start': time.time(), 'model_class': type(model).__name__}
    with open(os.path.abspath(__file__), 'rb') as handle:
        record['hook_sha256'] = hashlib.sha256(handle.read()).hexdigest()
    record['rng_before'] = _rng_digests(loader)
    state = model.state_dict()
    params = {}
    for name, tensor in state.items():
        params[name] = hashlib.sha256(tensor.detach().cpu().contiguous().numpy().tobytes()).hexdigest()
    record['param_bytes_sha256'] = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()
    record['entries'] = len(params)
    record['devices'] = sorted({str(t.device) for t in state.values()})
    record['dtypes'] = sorted({str(t.dtype) for t in state.values()})
    path = os.path.join(_CAPTURE_DIR, 'initial_model_state.pt')
    budget.save_state_bounded(torch, state, path, _STATE_LIMIT, None)
    with open(path, 'rb') as handle:
        record['initial_model_state_sha256'] = hashlib.sha256(handle.read()).hexdigest()
    record['rng_after'] = _rng_digests(loader)
    record['rng_unchanged'] = record['rng_before'] == record['rng_after']
    record['time_unix_end'] = time.time()
    _write_new(os.path.join(_CAPTURE_DIR, 'param_sha.json'), json.dumps(params, sort_keys=True, indent=0).encode())
    _write_new(os.path.join(_CAPTURE_DIR, 'init_capture.json'), json.dumps(record, sort_keys=True, indent=1).encode())


def _patch(package):
    trainer_cls = package.Trainer
    real_fit = trainer_cls.fit

    def fit(self, *args, **kwargs):
        trainer_cls.fit = real_fit  # once: everything after this sees the original
        model = kwargs['model'] if 'model' in kwargs else args[0]
        loader = kwargs['train_dataloaders'] if 'train_dataloaders' in kwargs else (args[1] if len(args) > 1 else None)
        _capture(model, loader)
        return real_fit(self, *args, **kwargs)

    trainer_cls.fit = fit


class _Finder:
    """Answers for 'pytorch_lightning' only, once; every other name goes on to the normal finders untouched."""

    def find_spec(self, fullname, path=None, target=None):
        if fullname != 'pytorch_lightning':
            return None
        try:
            sys.meta_path.remove(self)
        except ValueError:
            pass
        import importlib.util
        spec = importlib.util.find_spec(fullname)
        if spec is None or spec.loader is None or not hasattr(spec.loader, 'exec_module'):
            raise ImportError('CL602 hook: pytorch_lightning has no loader with exec_module')
        real_exec = spec.loader.exec_module

        def exec_module(module):
            real_exec(module)
            _patch(module)

        spec.loader.exec_module = exec_module
        return spec


if _CAPTURE_DIR and _is_entry():
    sys.meta_path.insert(0, _Finder())
