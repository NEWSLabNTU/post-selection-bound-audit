#!/usr/bin/env python3
"""CL v0.94 what the process really is: first-line registration and the post-import record (13:20 points 1 and 4).

Standard library only, because train_entry.py runs capture_startup() as its first statement, before any heavy import.  The
launcher constrains; this module records and compares.  Under normal site the .pth files have already run by the time this
line runs.  That is accepted by 13:38 point 2 and is registered in the deviation list as a part this line cannot constrain.

A version string is never the sole evidence: interpreter, module __file__, version attribute, file SHA and runtime API
readings are recorded side by side, and a missing or conflicting item is reported as such.  Nothing here picks a winner."""
import hashlib
import importlib.metadata
import json
import os
import sys

import entry_determinism

RECORD_VARIABLE = 'CL94_LAUNCH_RECORD'
RECORD_SCHEMA = 'cl94-launch-record-v1'
HEAVY_MODULES = ('numpy', 'scipy', 'torch', 'pytorch_lightning', 'lightning_fabric', 'lightning', 'h5py', 'omegaconf', 'hydra')
PTH_MODULES = ('__editable___metadrive_simulator_0_4_3_finder', '__editable___scenarionet_0_0_1_finder',
               '_cuda_bindings_redirector', '_distutils_hack')
# module name in sys.modules -> distribution name in metadata; a lookup that fails is reported, never replaced.
KEY_MODULES = {'numpy': 'numpy', 'scipy': 'scipy', 'torch': 'torch', 'pytorch_lightning': 'pytorch-lightning',
               'lightning_fabric': 'lightning-fabric', 'h5py': 'h5py', 'omegaconf': 'omegaconf', 'hydra': 'hydra-core',
               'torchmetrics': 'torchmetrics', 'metadrive': 'metadrive-simulator', 'scenarionet': 'scenarionet'}


class LauncherMismatch(RuntimeError):
    def __init__(self, problems):
        super().__init__('; '.join(problems))
        self.problems = list(problems)


def capture_startup():
    """Raw facts only, kept in memory: nothing may be written before the reservation."""
    flags = sys.flags
    return {'executable': sys.executable, 'orig_argv': getattr(sys, 'orig_argv', None), 'argv': list(sys.argv),
            'flags': {'no_site': flags.no_site, 'isolated': flags.isolated, 'ignore_environment': flags.ignore_environment,
                      'no_user_site': flags.no_user_site, 'dont_write_bytecode': flags.dont_write_bytecode},
            'heavy_modules_at_first_line': sorted(m for m in HEAVY_MODULES if m in sys.modules),
            'pth_modules_at_first_line': sorted(m for m in PTH_MODULES if m in sys.modules),
            'env': entry_determinism.snapshot_env(), 'launch_record_raw': os.environ.get(RECORD_VARIABLE)}


def check_startup(startup, config_sha, required_env, mode):
    """Launcher absent, variable changed, interpreter or arguments different: each one refuses, before any heavy import.

    Returns the parsed launcher record for the run record."""
    raw = startup.get('launch_record_raw')
    if raw is None:
        raise LauncherMismatch(['the launcher did not run: %s is unset' % RECORD_VARIABLE])
    try:
        record = json.loads(raw)
    except ValueError:
        raise LauncherMismatch(['%s is not JSON' % RECORD_VARIABLE])
    problems = []
    if record.get('schema') != RECORD_SCHEMA:
        problems.append('launch record has an unknown schema')
    if record.get('config_sha256') != config_sha:
        problems.append('launch record names another config')
    if record.get('mode') != mode:
        problems.append('launch record names another mode')
    flags = startup['flags']
    for name in ('no_site', 'isolated', 'ignore_environment'):
        if flags.get(name):
            problems.append('interpreter flag %s is on: normal site is the ruled start' % name)
    if not flags.get('dont_write_bytecode'):
        problems.append('interpreter was started without -B')
    if os.path.normcase(os.path.realpath(startup['executable'])) != os.path.normcase(str(record.get('interpreter_realpath'))):
        problems.append('interpreter %s differs from the launcher record' % startup['executable'])
    orig = startup.get('orig_argv')
    if orig is not None:  # Python 3.10+; the server reads 3.10.22 (CL92 L5).  Without it only the flags above can speak.
        expected = list(record.get('interpreter_args') or [])
        if orig[1:1 + len(expected)] != expected or (len(orig) > 1 + len(expected) and orig[1 + len(expected)].startswith('-')):
            problems.append('interpreter arguments %s differ from the launcher record %s' % (orig[1:3], expected))
    recorded = record.get('required_process_env') or {}
    if set(recorded) != set(required_env):
        problems.append('launcher handled %s, the config requires %s' % (sorted(recorded), sorted(required_env)))
    for name, value in sorted(required_env.items()):
        seen = startup['env'].get(name, {})
        if seen.get('value') != value:
            problems.append('required variable %s differs at the first line' % name)
        if (recorded.get(name) or {}).get('value') != value:
            problems.append('required variable %s differs from the launcher record' % name)
    if problems:
        raise LauncherMismatch(problems)
    return record


def _sha_or_none(path):
    try:
        digest = hashlib.sha256()
        with open(path, 'rb') as handle:
            for block in iter(lambda: handle.read(1 << 20), b''):
                digest.update(block)
        return digest.hexdigest()
    except OSError:
        return None


def _metadata_version(distribution):
    try:
        return importlib.metadata.version(distribution)
    except importlib.metadata.PackageNotFoundError:
        return None


def import_report(modules, bound_files, purelib, unitraj_root, torch=None, cuda_device=False):
    """Section 4.9, read after the heavy imports.  `conflicts` and `missing` are reported whole; `sha_problems` stop the run."""
    report = {'interpreter': sys.executable, 'version': sys.version, 'modules': {}, 'pth_modules': {}, 'files': {},
              'runtime_api': {}, 'conflicts': [], 'missing': [], 'sha_problems': []}
    for name, distribution in sorted(KEY_MODULES.items()):
        module = modules.get(name)
        metadata = _metadata_version(distribution)
        if module is None:
            report['modules'][name] = {'state': 'not_loaded', 'metadata_version': metadata}
            continue
        path = getattr(module, '__file__', None)
        attribute = getattr(module, '__version__', None)
        attribute = str(attribute) if attribute is not None else None
        report['modules'][name] = {'state': 'loaded', 'file': path, 'sha256': _sha_or_none(path) if path else None,
                                   'version_attribute': attribute, 'metadata_version': metadata}
        if attribute is None or metadata is None:
            report['missing'].append('%s: version attribute %r, metadata %r' % (name, attribute, metadata))
        elif attribute != metadata:
            report['conflicts'].append('%s: version attribute %s, metadata %s' % (name, attribute, metadata))
        if path and purelib and not os.path.normcase(os.path.abspath(path)).startswith(os.path.normcase(os.path.abspath(purelib)) + os.sep):
            report['conflicts'].append('%s: loaded from %s, outside the bound purelib' % (name, path))
    for name in PTH_MODULES:
        module = modules.get(name)
        report['pth_modules'][name] = {'state': 'not_loaded'} if module is None else {
            'state': 'loaded', 'file': getattr(module, '__file__', None)}
    unitraj = modules.get('unitraj')
    report['modules']['unitraj'] = {'state': 'not_loaded'} if unitraj is None else {'state': 'loaded', 'file': getattr(unitraj, '__file__', None)}
    if unitraj is not None and unitraj_root and not os.path.normcase(os.path.abspath(str(getattr(unitraj, '__file__', '')))).startswith(
            os.path.normcase(os.path.abspath(unitraj_root)) + os.sep):
        report['conflicts'].append('unitraj: loaded from %s, outside unitraj_root' % getattr(unitraj, '__file__', None))
    for rel, want in sorted((bound_files or {}).items()):
        path = os.path.join(purelib, rel) if purelib else rel
        got = _sha_or_none(path)
        report['files'][rel] = {'path': path, 'sha256': got, 'bound_sha256': want}
        if got != want:
            report['sha_problems'].append('%s: bound %s, found %s' % (rel, want, got))
    if torch is not None:
        report['runtime_api']['torch.version.cuda'] = getattr(getattr(torch, 'version', None), 'cuda', None)
        if cuda_device:  # only when the run really is on a GPU: these calls initialize the runtime
            report['runtime_api']['cudnn.version'] = torch.backends.cudnn.version()
            report['runtime_api']['cuda.is_available'] = torch.cuda.is_available()
        else:
            report['runtime_api']['device_api'] = 'not read: accelerator is not gpu'
    h5py = modules.get('h5py')
    if h5py is not None:
        report['runtime_api']['hdf5_version'] = getattr(getattr(h5py, 'version', None), 'hdf5_version', None)
    return report
