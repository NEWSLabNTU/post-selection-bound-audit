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
import ntpath
import os
import posixpath
import re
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


# The six kinds of environment issue.  A kind names what was observed; it says nothing about compatibility.
VERSION_ATTRIBUTE_MISSING, METADATA_MISSING, VERSION_CONFLICT = 'version_attribute_missing', 'metadata_missing', 'version_conflict'
OUTSIDE_PURELIB, OUTSIDE_UNITRAJ_ROOT, EARLY_HEAVY_IMPORT = 'outside_purelib', 'outside_unitraj_root', 'early_heavy_import'
VERSION_KINDS = (VERSION_ATTRIBUTE_MISSING, METADATA_MISSING, VERSION_CONFLICT)
ISSUE_KINDS = VERSION_KINDS + (OUTSIDE_PURELIB, OUTSIDE_UNITRAJ_ROOT, EARLY_HEAVY_IMPORT)
MATCH_FIELDS = ('kind', 'module', 'real_path', 'sha256')
VERSION_MATCH_FIELDS = ('version_attribute', 'metadata_version')
SHA_RE = re.compile(r'^[0-9a-f]{64}$')
MODULE_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_.]*$')
WILDCARD_RE = re.compile(r'[*?\[\]]')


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


def _inside(base, path):
    return os.path.normcase(os.path.abspath(path)).startswith(os.path.normcase(os.path.abspath(base)) + os.sep)


def _really_inside(base, path):
    """Both the path as loaded and what it resolves to: a link in the root that leads out is outside."""
    return _inside(base, path) and _inside(os.path.realpath(base), os.path.realpath(path))


def _search_path(module):
    path = getattr(module, '__path__', None)
    return None if path is None else [str(p) for p in path]


def _same_directory(a, b):
    """As written and as resolved: a link that leads elsewhere is not the same directory."""
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b)) and os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def package_path_problem(module, directory):
    """A package with no initialization file of its own: its search path must be exactly the one named directory.  No __file__ is expected and none is made up."""
    if getattr(module, '__file__', None):
        return 'has the file %s, expected no initialization file' % module.__file__
    entries = _search_path(module)
    if not entries:
        return 'has an empty search path'
    if len(entries) != 1:
        return 'has several search paths: %s' % entries
    if not _same_directory(entries[0], directory):
        return 'search path %s is not the bound %s' % (entries[0], directory)
    return None


def unitraj_package_problem(module, unitraj_root):
    """The bound tree has no unitraj/__init__.py, so `unitraj` is a namespace package; an empty __file__ alone says nothing either way."""
    directory = os.path.join(unitraj_root, 'unitraj')
    if os.path.lexists(os.path.join(directory, '__init__.py')):
        return 'an initialization file appeared in the bound %s' % directory
    if not _really_inside(unitraj_root, directory):
        return 'search path %s is not the bound %s: it leads out of the root' % (directory, directory)
    return package_path_problem(module, directory)


def make_issue(kind, name, module, version_attribute=None, metadata_version=None):
    """One observation with its evidence.  A value that could not be had stays an explicit null."""
    raw = getattr(module, '__file__', None)
    real = os.path.realpath(raw) if raw else None
    return {'kind': kind, 'module': name, 'raw_path': raw, 'real_path': real, 'sha256': _sha_or_none(real) if real else None,
            'version_attribute': version_attribute, 'metadata_version': metadata_version}


def import_report(modules, bound_files, purelib, unitraj_root, torch=None, cuda_device=False, early_heavy=(), extra_purelib=()):
    """Section 4.9, read after the heavy imports.  `issues` holds every environment observation, structured; `conflicts` and `missing`
    are the same observations as text.  `sha_problems` stop the run on their own and no approval table reaches them."""
    report = {'interpreter': sys.executable, 'version': sys.version, 'modules': {}, 'pth_modules': {}, 'files': {},
              'runtime_api': {}, 'conflicts': [], 'missing': [], 'sha_problems': [], 'issues': []}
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
            if attribute is None:
                report['issues'].append(make_issue(VERSION_ATTRIBUTE_MISSING, name, module, attribute, metadata))
            if metadata is None:
                report['issues'].append(make_issue(METADATA_MISSING, name, module, attribute, metadata))
        elif attribute != metadata:
            report['conflicts'].append('%s: version attribute %s, metadata %s' % (name, attribute, metadata))
            report['issues'].append(make_issue(VERSION_CONFLICT, name, module, attribute, metadata))
        if path and purelib and not any(_really_inside(p, path) for p in (purelib, *extra_purelib)):
            report['conflicts'].append('%s: loaded from %s, outside the bound purelib' % (name, path))
            report['issues'].append(make_issue(OUTSIDE_PURELIB, name, module, attribute, metadata))
    for name in PTH_MODULES:
        module = modules.get(name)
        report['pth_modules'][name] = {'state': 'not_loaded'} if module is None else {
            'state': 'loaded', 'file': getattr(module, '__file__', None)}
    unitraj = modules.get('unitraj')
    report['modules']['unitraj'] = {'state': 'not_loaded'} if unitraj is None else {'state': 'loaded', 'file': getattr(unitraj, '__file__', None), 'search_path': _search_path(unitraj)}
    problem = unitraj_package_problem(unitraj, unitraj_root) if unitraj is not None and unitraj_root else None
    if problem:
        report['conflicts'].append('unitraj: %s' % problem)
        report['issues'].append(make_issue(OUTSIDE_UNITRAJ_ROOT, 'unitraj', unitraj))
    for name in early_heavy:
        report['issues'].append(make_issue(EARLY_HEAVY_IMPORT, name, modules.get(name)))
    for rel, want in sorted((bound_files or {}).items()):
        path = next((os.path.join(p, rel) for p in (purelib, *extra_purelib) if p and os.path.isfile(os.path.join(p, rel))), rel)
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


def approved_entry_problem(table):
    """Shape of the approval table, which ships empty.  Each entry states one exact observation; there is no wildcard, no whole-kind or
    whole-module form, and no key that means ignore.  Why an entry is right is decided by a person, on real readings."""
    if not isinstance(table, list):
        return 'must be a list of exact entries; an empty list means none are approved'
    seen = []
    for entry in table:
        if not isinstance(entry, dict) or entry.get('kind') not in ISSUE_KINDS:
            return 'each entry needs one of the kinds %s' % (ISSUE_KINDS,)
        version = entry['kind'] in VERSION_KINDS
        if set(entry) != set(MATCH_FIELDS) | (set(VERSION_MATCH_FIELDS) if version else set()):
            return '%s entry needs exactly %s' % (entry['kind'], sorted(set(MATCH_FIELDS) | (set(VERSION_MATCH_FIELDS) if version else set())))
        module, path, sha = entry['module'], entry['real_path'], entry['sha256']
        if not isinstance(module, str) or not MODULE_RE.match(module) or module not in KEY_MODULES and module not in HEAVY_MODULES and module != 'unitraj':
            return 'module %r is not one exact watched module' % (module,)
        if not isinstance(path, str) or WILDCARD_RE.search(path) or not (posixpath.isabs(path) or ntpath.isabs(path)):
            return 'real_path %r must be one exact absolute path' % (path,)
        if not isinstance(sha, str) or not SHA_RE.match(sha):
            return 'sha256 must be a full SHA-256'
        if version:
            attribute, metadata = entry['version_attribute'], entry['metadata_version']
            if any(v is not None and (not isinstance(v, str) or not v or WILDCARD_RE.search(v)) for v in (attribute, metadata)):
                return 'version fields must be an exact string or an explicit null'
            if entry['kind'] == VERSION_ATTRIBUTE_MISSING and attribute is not None or entry['kind'] == METADATA_MISSING and metadata is not None \
                    or entry['kind'] == VERSION_CONFLICT and (attribute is None or metadata is None or attribute == metadata):
                return '%s entry has version fields that kind cannot have' % entry['kind']
        if entry in seen:
            return 'an entry repeats'
        seen.append(entry)
    return None


def _match_values(row):
    fields = MATCH_FIELDS + (VERSION_MATCH_FIELDS if row['kind'] in VERSION_KINDS else ())
    return tuple(row.get(f) for f in fields)


def evidence_gaps(issue):
    return [f for f in ('real_path', 'sha256') if issue.get(f) is None]


def evaluate_environment(issues, table):
    """Raw issues stay whole.  An issue passes only on an exact entry and with its evidence present.  An entry nothing matched is listed
    apart and offsets nothing.  This proves no compatibility, repeatability or training correctness."""
    entries = {_match_values(entry): entry for entry in table}
    matched, unmatched, used = [], [], set()
    for issue in issues:
        gaps = evidence_gaps(issue)
        key = _match_values(issue)
        if gaps:
            unmatched.append(dict(issue, unmatched_because='evidence missing: %s' % gaps))
        elif key in entries:
            used.add(key)
            matched.append(dict(issue, approved_entry=entries[key]))
        else:
            unmatched.append(dict(issue, unmatched_because='no exact approved entry'))
    return {'raw_issues': list(issues), 'matched': matched, 'unmatched': unmatched,
            'unused_approved_entries': [e for k, e in entries.items() if k not in used]}
