"""Label-free inputs, bindings and small file helpers shared by the label-free stage and the label process."""
import hashlib
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = (20261006, 20261007, 20261008)
FILES = ('wmo_child.py', 'wmo_pool.py', 'wmo_common.py', 'wmo_core.py', 'wmo_free.py', 'wmo_gate.py', 'wmo_label.py', 'wmo_sandbox.sh',
         'cl1005_core.py')


class Refused(RuntimeError):
    """Stop before any label access."""


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def put(path, data, mode=0o600):
    """Create a new file (never overwrite), private to the user, durable."""
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def put_json(path, obj):
    put(path, (json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8'))


def append_line(path, obj):
    """Durable append of one JSON line, read back afterwards."""
    line = json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)
    fd = os.open(path, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'ab') as f:
        f.write((line + '\n').encode('utf-8'))
        f.flush()
        os.fsync(f.fileno())
    with open(path, encoding='utf-8') as f:
        if f.read().splitlines()[-1] != line:
            raise OSError('line not read back')


def load_config(path, want):
    if sha_file(path) != want:
        raise Refused('config digest')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def check_code(cfg):
    for f in FILES:
        if sha_file(os.path.join(HERE, f)) != cfg['code'][f]:
            raise Refused('code digest: %s' % f)
    from womdr import release as REL
    import womdr
    pkg = os.path.dirname(os.path.dirname(os.path.abspath(womdr.__file__)))
    if os.path.realpath(pkg) != os.path.realpath(cfg['reader_pkg']):
        raise Refused('another reader package is on the path')
    tree = REL.code_tree(pkg)
    if hashlib.sha256(json.dumps(tree, sort_keys=True).encode()).hexdigest() != cfg['reader_tree_sha256']:
        raise Refused('registered reader tree')
    from cl162 import core as PC
    if sha_file(PC.__file__) != cfg['cl162_core_sha256']:
        raise Refused('cl162 core')
    if np.__version__ != cfg['numpy'] or sys.version.split()[0] != cfg['python']:
        raise Refused('interpreter or numpy version')


def bound(spec):
    p, want = spec
    if sha_file(p) != want:
        raise Refused('digest: %s' % os.path.basename(p))
    return p


class Inputs:
    """Everything that needs no label: cache index and metadata, three ledgers, folds and lexical ordinals."""

    def __init__(self, cfg, log):
        from womdr import census as CS, inputs as IN
        self.cfg = cfg
        self.cache = IN.Cache(cfg['cache'])
        stage0 = IN.read_jsonl(bound(cfg['stage0']))
        excl = IN.read_jsonl(bound(cfg['excluded']))
        self.mapping = CS.prepare_mapping(stage0, self.cache, excl, IN.load_table_csv(cfg['folds'], 'folds'))
        self.metas = {w: self.cache.load(i, arrays=False)[0] for i, w in enumerate(self.cache.ids)}
        self.ledgers = {s: IN.Ledger(dict(cfg['ledgers'][str(s)], cache_index_sha256=cfg['cache']['index_sha256']), self.cache, s)
                        for s in SEEDS}
        log('inputs: %d cached scenes, %d prenative' % (len(self.cache.ids), len(self.mapping['prenative'])))

    def actions(self, seed, w):
        """Ledger arrays of one scene with the action order of the registered reader checked."""
        meta = self.metas[w]
        arrays, count = self.ledgers[seed].load(w)
        L, n_occ = int(meta['L_w']), int(meta['n_occ'])
        kind = np.asarray(arrays['a_type']).astype(np.int64)
        o, i = np.asarray(arrays['o_slot']).astype(np.int64), np.asarray(arrays['i_index']).astype(np.int64)
        sw = kind == 2
        if count != 1 + n_occ + 14 * L + n_occ or len(kind) != 1 + n_occ + 14 * L or kind[0] != 0 or \
                not np.array_equal(kind, np.r_[0, np.ones(n_occ, int), 2 * np.ones(14 * L, int)]) or \
                not np.array_equal(o[1:1 + n_occ], np.arange(1, n_occ + 1)) or (L and n_occ != 14) or \
                not np.array_equal(o[sw], np.repeat(np.arange(1, 15), L)) or not np.array_equal(i[sw], np.tile(np.arange(L), 14)):
            raise Refused('ledger action order')
        return arrays, kind


def child_configs(cfg, work, mode, test=None):
    """Write the two child configs (GPU first, CPU as fallback) and return their commands.  They name no label path;
    `deny` lists label locations only so that the child's own guard can refuse them."""
    out = []
    for dev, launch in (('cuda:0', 'gpu:%s' % cfg['gpu']), ('cpu', 'cpu')):
        if dev == 'cuda:0' and cfg['gpu'] is None:
            continue
        c = dict(cfg['child'], device=dev, mode=mode, deny=cfg['deny'])
        if test:
            c['test'] = test
        p = os.path.join(work, 'child_%s.json' % ('gpu' if dev != 'cpu' else 'cpu'))
        put_json(p, c)
        out.append(['/bin/bash', os.path.join(HERE, 'wmo_sandbox.sh'), launch, p])
    return out
