#!/usr/bin/env python3
"""CL v0.94 strict determinism, seeding, whitelisted environment record and the shuffle-order trace.

Nothing here falls back to a warning: an unsupported operation is the user's stop rule (1403 line 9, 1409 line 22).
torch / numpy are passed in by the caller, so importing this module loads neither.  No function here touches
torch.cuda; CUDA RNG handling sits in entry_checkpoint and only runs when the trainer's device really is cuda."""
import hashlib
import os
import random
import sys

# Approval note line 19: only these names are read, an unset name is recorded as unset, and nothing else is exported.
ENV_WHITELIST = (
    'CUBLAS_WORKSPACE_CONFIG', 'CUDA_DEVICE_ORDER', 'CUDA_LAUNCH_BLOCKING', 'CUDA_VISIBLE_DEVICES',
    'HYDRA_FULL_ERROR', 'KMP_AFFINITY', 'LC_ALL', 'LD_LIBRARY_PATH', 'MKL_NUM_THREADS', 'MKL_THREADING_LAYER',
    'NUMEXPR_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'PL_GLOBAL_SEED', 'PL_SEED_WORKERS',
    'PYTHONHASHSEED', 'PYTHONPATH', 'PYTORCH_CUDA_ALLOC_CONF', 'TMPDIR', 'TZ', 'WANDB_MODE',
)
BOUND_SHUFFLE_FILE = 'base_dataset.py'
BOUND_SHUFFLE_LINE = 528
BOUND_SHUFFLE_FUNCTION = 'get_data_list'


class DeterminismRefused(RuntimeError):
    pass


def snapshot_env(environ=None):
    environ = os.environ if environ is None else environ
    out = {}
    for name in ENV_WHITELIST:
        out[name] = {'state': 'set', 'value': environ[name]} if name in environ else {'state': 'unset'}
    return out


def check_required_env(required, environ=None):
    """Compare only: the launcher constrained these before the interpreter started (13:20 point 4).  The entry runs this ahead
    of its heavy imports, so it is no longer a check made after the fact, and it still sets nothing."""
    environ = os.environ if environ is None else environ
    missing = [name for name in required if name not in ENV_WHITELIST]
    if missing:
        raise DeterminismRefused('required env outside the whitelist cannot be recorded: %s' % missing)
    wrong = {name: environ.get(name) for name, value in required.items() if environ.get(name) != value}
    if wrong:
        raise DeterminismRefused('required process env differs: %s' % sorted(wrong))


class CpuNumericsRefused(RuntimeError):
    """rev12: cpu_numerics_env and the process differ; the entry turns it into a configuration refusal (rev10 semantics)."""


def check_cpu_numerics_env(spec, keys, environ=None):
    """rev12.  null: nothing is read or changed, None is returned (the rev11 path).  A map: before torch is imported, each name in `keys`
    that the map lists must be set in the environment to exactly that value, and each one it does not list must be absent.  Sets nothing."""
    if spec is None:
        return None
    environ = os.environ if environ is None else environ
    wrong = []
    for name in keys:
        if name in spec:
            if environ.get(name) != spec[name]:
                wrong.append('%s is %r, cpu_numerics_env says %r' % (name, environ.get(name), spec[name]))
        elif name in environ:
            wrong.append('%s is set to %r, cpu_numerics_env does not list it' % (name, environ[name]))
    if wrong:
        raise CpuNumericsRefused('cpu_numerics_env differs from the process environment: %s' % '; '.join(wrong))
    return {name: ({'state': 'set', 'value': environ[name]} if name in environ else {'state': 'unset'}) for name in keys}


def check_cpu_capability(spec, torch, expected_map):
    """rev12: after torch is imported, torch.backends.cpu.get_cpu_capability() must be what ATEN_CPU_CAPABILITY asks for.  null: not read."""
    if spec is None:
        return None
    actual = torch.backends.cpu.get_cpu_capability()
    expected = expected_map[spec['ATEN_CPU_CAPABILITY']] if 'ATEN_CPU_CAPABILITY' in spec else None
    if expected is not None and actual != expected:
        raise CpuNumericsRefused('cpu capability is %s, ATEN_CPU_CAPABILITY=%s asks for %s' % (actual, spec['ATEN_CPU_CAPABILITY'], expected))
    return {'cpu_capability': actual, 'expected_cpu_capability': expected}


def enable_strict_determinism(torch):
    torch.use_deterministic_algorithms(True, warn_only=False)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    assert_strict(torch)


def assert_strict(torch):
    """Read the flags back; Lightning or a later import must not have downgraded them."""
    if not torch.are_deterministic_algorithms_enabled():
        raise DeterminismRefused('deterministic algorithms are not enabled')
    if torch.is_deterministic_algorithms_warn_only_enabled():
        raise DeterminismRefused('deterministic algorithms were downgraded to warn_only')
    if torch.backends.cudnn.benchmark or not torch.backends.cudnn.deterministic:
        raise DeterminismRefused('cudnn flags are not deterministic')


def numpy_state_sha(np):
    name, keys, pos, has_gauss, cached = np.random.get_state()
    digest = hashlib.sha256()
    digest.update(repr((name, int(pos), int(has_gauss), float(cached).hex())).encode())
    digest.update(keys.tobytes())
    return digest.hexdigest()


def python_state_sha():
    return hashlib.sha256(repr(random.getstate()).encode()).hexdigest()


def torch_state_sha(torch):
    return hashlib.sha256(torch.get_rng_state().numpy().tobytes()).hexdigest()


def seed_all(seed, torch, np, pl):
    """Python, numpy, torch and Lightning's worker seeding, before any dataset is built (1357 line 24)."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    pl.seed_everything(seed, workers=True)
    return {'seed': seed, 'python_state_sha256': python_state_sha(), 'numpy_state_sha256': numpy_state_sha(np),
            'torch_state_sha256': torch_state_sha(torch)}


class ShuffleTrace:
    """Record every np.random.shuffle made while the dataset is built.

    Setting a seed once does not bind the call order (1357 line 24).  The trace records caller, length and the numpy
    state on both sides, which binds the order base_dataset.py line 528 consumes numpy randomness in.  It wraps the
    function object for the duration of the build only and changes no source file (deviation D-16)."""

    def __init__(self, np):
        self.np = np
        self.calls = []
        self._real = None

    def __enter__(self):
        self._real = self.np.random.shuffle

        def traced(x):
            frame = sys._getframe(1)
            row = {'file': os.path.basename(frame.f_code.co_filename), 'line': frame.f_lineno,
                   'function': frame.f_code.co_name, 'length': len(x), 'state_before': numpy_state_sha(self.np)}
            result = self._real(x)
            row['state_after'] = numpy_state_sha(self.np)
            self.calls.append(row)
            return result

        self.np.random.shuffle = traced
        return self

    def __exit__(self, *exc):
        self.np.random.shuffle = self._real
        return False


def verify_shuffle_trace(calls, expected_lengths):
    """One bound call per training root, in root order, with no numpy consumption between roots."""
    problems = []
    if len(calls) != len(expected_lengths):
        problems.append('expected %d shuffle calls, one per root, saw %d' % (len(expected_lengths), len(calls)))
    for i, row in enumerate(calls):
        where = (row['file'], row['line'], row['function'])
        if where != (BOUND_SHUFFLE_FILE, BOUND_SHUFFLE_LINE, BOUND_SHUFFLE_FUNCTION):
            problems.append('shuffle call %d came from %s' % (i, where))
        if i < len(expected_lengths) and row['length'] != expected_lengths[i]:
            problems.append('shuffle call %d covered %d samples, root has %d' % (i, row['length'], expected_lengths[i]))
        if i and calls[i - 1]['state_after'] != row['state_before']:
            problems.append('numpy randomness was consumed between shuffle calls %d and %d' % (i - 1, i))
    return problems
