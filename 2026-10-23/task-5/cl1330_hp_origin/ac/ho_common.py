"""Bindings, sealed packages and small file helpers of the held-out multi-object analysis (dispatch CL1183).

Every module of the registered analysis is loaded from its own server folder and checked by digest first: code_r3 (the
blind-final-fit apply code), bound (the registered two bands), inputs (three-level means, effect statistics).  The
digest tables are those of the registered join entry (join_entry.COVERAGE_RECEIPT_CANDIDATE.py), copied by
check/make_tables.py into ho_tables.json; this file holds no table of its own.
"""
import ctypes
import hashlib
import importlib
import importlib.util
import json
import math
import os
import resource
import sys
import time
from pathlib import Path

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEMS = (20261006, 20261007, 20261008)
PRELABEL_FILES = ('cl1005_core.py', 'ho_child.py', 'ho_common.py', 'ho_core.py', 'ho_pool.py', 'ho_prelabel.py', 'ho_sandbox.sh', 'ho_tables.json', 'join_labels.py')
LABEL_FILES = ('config30.py','supply.py','supplement30.py','gain20.py','tables21.py','q6.py', 'scene.py', 'provider.py', 'audit.py', 'isolation.py', 'history.py', 'site_entry.py',
               'cl1005_core.py', 'ho_child.py', 'ho_common.py', 'ho_core.py', 'ho_label.py', 'ho_pool.py', 'ho_reader.py', 'ho_sandbox.sh', 'ho_tables.json', 'join_labels.py')


class Refused(RuntimeError):
    """Stop before any label access."""


class CheckStop(RuntimeError):
    """A comparison that had to be equal is not."""


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def need(cond, why):
    if not cond:
        raise Refused(why)


def put(path, data, mode=0o600):
    """Create a new file (never overwrite), private to the user, durable."""
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def plain(v):
    """JSON-able copy; a non-finite number becomes text, as in the registered files."""
    if isinstance(v, dict):
        return {str(k): plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [plain(x) for x in v]
    if isinstance(v, np.ndarray):
        return plain(v.tolist())
    if isinstance(v, np.generic):
        return plain(v.item())
    if isinstance(v, float) and not math.isfinite(v):
        return 'NaN' if math.isnan(v) else ('Infinity' if v > 0 else '-Infinity')
    return v


def put_json(path, obj):
    put(path, (json.dumps(plain(obj), indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8'))


def append_line(path, obj):
    """Durable append of one JSON line, read back afterwards."""
    line = json.dumps(plain(obj), sort_keys=True, ensure_ascii=False, allow_nan=False)
    fd = os.open(path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'ab') as f:
        f.write((line + '\n').encode('utf-8'))
        f.flush()
        os.fsync(f.fileno())
    with open(path, encoding='utf-8') as f:
        if f.read().splitlines()[-1] != line:
            raise OSError('line not read back')


def load_config(path, want):
    need(sha_file(path) == want, 'config digest')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def bound(spec):
    need(sha_file(spec[0]) == spec[1], 'digest: %s' % os.path.basename(spec[0]))
    return spec[0]


def harden():
    """No core file, no reading of this process's memory by other processes of the user."""
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    libc = ctypes.CDLL(None, use_errno=True)
    need(libc.prctl(4, 0, 0, 0, 0) == 0 and libc.prctl(3, 0, 0, 0, 0) == 0, 'process could not be made non-dumpable')


# ---------------------------------------------------------------------------------------------------- modules
class Modules:
    pass


def load_modules(cfg, label_side):
    """Check every bound file, import, and check again what was really imported.  label_side False: the pre-label
    program loads neither the bands nor the statistics nor the reader."""
    for f in LABEL_FILES if label_side else PRELABEL_FILES:
        need(sha_file(os.path.join(HERE, f)) == cfg['code'][f], 'code digest: %s' % f)
    need(np.__version__ == cfg['numpy'] and sys.version.split()[0] == cfg['python'], 'interpreter or numpy version')
    need(all(os.environ.get(k) == '4' for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')), 'thread settings')
    with open(os.path.join(HERE, 'ho_tables.json'), encoding='utf-8') as f:
        tables = json.load(f)
    roots = {'CODE_R3': cfg['code_r3']}
    if label_side:
        roots.update(BOUND=cfg['bound_dir'], INPUTS=cfg['inputs_dir'])
    allowed = {}
    for name, root in roots.items():
        for rel, want in tables[name].items():
            p = os.path.join(root, rel)
            need(sha_file(p) == want, 'bound module: %s/%s' % (name, rel))
            allowed[os.path.realpath(p)] = want
    sys.path[:0] = [HERE] + ([cfg['bound_dir']] if label_side else []) + [cfg['code_r3']]
    m = Modules()
    names = {'C': 'cl240_core', 'P': 'cl243_core', 'Q': 'cl244_core', 'K9': 'cl259_core', 'ACT': 'actions', 'HO': 'handoff', 'LH': 'load_heldout',
             'FV': 'cl162.features_v1', 'PC': 'cl162.core', 'LED': 'cl131.ledger', 'CB': 'cl131.cache_build', 'SEM': 'cl131.semantics',
             'COM': 'cl131.common', 'JL': 'join_labels', 'M': 'cl1005_core', 'W': 'ho_core'}
    if label_side:
        names.update(DB='day_bands', PA='postlabel_analysis', READER='ho_reader')
    for k, v in names.items():
        setattr(m, k, importlib.import_module(v))
    if label_side:                                            # as the registered entry: the second cl162 under its own name
        inputs = Path(cfg['inputs_dir'])
        spec = importlib.util.spec_from_file_location('cl162reg', inputs / 'cl162' / '__init__.py', submodule_search_locations=[str(inputs / 'cl162')])
        pkg = importlib.util.module_from_spec(spec)
        sys.modules['cl162reg'] = pkg
        spec.loader.exec_module(pkg)
        report = importlib.import_module('cl162reg.report')
        m.AGG, m.SI = importlib.import_module('cl162reg.core'), report.load_stat_inference(str(inputs / 'stat_inference.py'))
    else:
        need('h5py' not in sys.modules and 'ho_reader' not in sys.modules, 'a label-side module is loaded')
    watched = [os.path.realpath(r) + os.sep for r in roots.values()]
    for name, mod in list(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if f and any(os.path.realpath(f).startswith(w) for w in watched):
            need(os.path.realpath(f) in allowed, 'a loaded module is not a bound file: %s' % name)
    return m


# ---------------------------------------------------------------------------------------------------- sealed packages
def check_a1(cfg, proof=None):
    """Three-way check of the sealed policy package, as the registered entry does it."""
    root, want = cfg['a1']['root'], cfg['a1']
    raw = open(os.path.join(root, 'seal_manifest.json'), 'rb').read()
    need(sha_bytes(raw) == want['seal_manifest_sha256'], 'a1 seal manifest')
    man = json.loads(raw)
    table = dict(man['shared'])
    for s, e in man['systems'].items():
        table['system_%s.npz' % s], table['displacement/%s.json' % s] = e['system_npz'], e['displacement_json']
    need(len(table) == 10 and sorted(man['systems']) == [str(s) for s in SYSTEMS], 'a1 manifest file list')
    for rel, d in table.items():
        need(sha_file(os.path.join(root, rel)) == d, 'a1 sealed file: %s' % rel)
    need(sha_file(os.path.join(root, 'PUBLIC.json')) == want['public_sha256'] and sha_file(os.path.join(root, 'read.trace')) == want['trace_sha256'], 'a1 public file or trace')
    if proof is not None: proof['table']=table
    return want['seal_manifest_sha256']


def population(cfg, m, proof=None):
    """(pop, {system: sealed package}) after the a1 and v0/L checks."""
    a1 = check_a1(cfg,proof)
    common = m.JL.read_package(os.path.join(cfg['a1']['root'], 'common.npz'))
    systems = {s: m.JL.read_package(os.path.join(cfg['a1']['root'], 'system_%d.npz' % s)) for s in SYSTEMS}
    root = cfg['v0L']['root']
    raw = open(os.path.join(root, 'v0L_manifest.json'), 'rb').read()
    need(sha_bytes(raw) == cfg['v0L']['manifest_sha256'], 'v0/L manifest')
    listed = json.loads(raw)
    need(set(listed) == {'v0_L.npz', 'evidence.json'} and all(sha_file(os.path.join(root, r)) == d for r, d in listed.items()), 'v0/L sealed files')
    body = m.JL.read_package(os.path.join(root, 'v0_L.npz'))
    need(body['schema'] == 'cl999g-v0-L-v1' and body['a1_seal_manifest_sha256'] == a1 and list(body['keys']) == list(common['keys']), 'v0/L binding or keys')
    pop = m.JL.Pop(common, body['v0_mps'], body['L'])
    need(pop.n == cfg['windows'], 'window count')
    return pop, systems


def keys_sha(keys):
    return sha_bytes('\n'.join(keys).encode('utf-8'))


# ---------------------------------------------------------------------------------------------------- forward child
def child_configs(cfg, work, mode, test=None):
    """The two child configs (GPU first, CPU as fallback) and their commands.  `deny`: locations the child's own guard refuses."""
    out = []
    for dev, launch in (('cuda:0', 'gpu:0'),):
        c = dict(cfg['child'], device=dev, mode=mode, deny=cfg['deny'])
        if test:
            c['test'] = test
        p = os.path.join(work, 'child_%s.json' % ('gpu' if dev != 'cpu' else 'cpu'))
        put_json(p, c)
        out.append(['/bin/bash', os.path.join(HERE, 'ho_sandbox.sh'), launch, p])
    return out
