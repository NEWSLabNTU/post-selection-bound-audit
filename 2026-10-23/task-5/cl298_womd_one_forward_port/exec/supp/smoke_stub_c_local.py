"""Local smoke test of stub_c_v3.py (harness debugging only; not a rehearsal result).

Runs on this machine's Python 3.9: modules from the code directory are compiled with the `annotations` future flag (the
files are not changed; analysis_core.py uses a 3.10 annotation).  The WOMD inputs (cache, stand-in truth, selection,
ledger pass) are replaced by small synthetic fakes through stub_c_v3.PREPARE; the stub core and the driver run as on 241.

  python smoke_stub_c_local.py ROOT        runs full / timing / guards / cover as subprocesses under ROOT
  python smoke_stub_c_local.py --step ...  one harness step in this process (used by the above)
"""
import __future__
import hashlib
import importlib.abc
import importlib.util
import json
import os
import subprocess
import sys
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.realpath(os.environ.get('SMOKE_CODE') or os.path.join(HERE, '..', 'code'))
T5 = os.path.realpath(os.path.join(HERE, '..', '..', '..'))
EXTRA = [os.path.join(T5, 'cl131_post_seed2_tools', 'tools'), os.path.join(T5, 'cl224_policy_label_variants', 'v1_2', 'code')]


class _Loader(importlib.abc.SourceLoader):
    def __init__(self, path):
        self.path = path

    def get_filename(self, fullname):
        return self.path

    def get_data(self, path):
        with open(path, 'rb') as f:
            return f.read()

    def source_to_code(self, data, path, *, _optimize=-1):
        return compile(data, path, 'exec', flags=__future__.annotations.compiler_flag, dont_inherit=True)


class _Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if '.' in name:
            return None
        p = os.path.join(CODE, name + '.py')
        if os.path.isfile(p):
            return importlib.util.spec_from_file_location(name, p, loader=_Loader(p))
        return None


def fake_prepare(D, SI, AD):
    n_all, n = 45, 40
    rng = np.random.Generator(np.random.PCG64(7))
    ids = ['scn%03d' % i for i in range(n_all)]
    cache = SimpleNamespace(ids=ids, indices=np.arange(1000, 1000 + n_all))
    keep_ids = ids[:n]
    v0 = np.concatenate([rng.uniform(0.0, 0.4, 8), rng.uniform(0.6, 20.0, n - 8)])
    repl = np.ones(n, dtype=bool); repl[[0, 5, 9, 17]] = False
    dev = SimpleNamespace(n=n, window_id=list(keep_ids), fold=np.arange(n) % 5, day=np.arange(n) // 2, rec=np.arange(n),
                          v0=v0, repl=repl, L=np.full(n, 3), superset_index=cache.indices[:n].copy())
    offsets = np.arange(n_all) * 42
    pos = np.arange(n)
    truth = {w: rng.normal(0, 1, (30, 2)) for w in keep_ids}
    seeds = {}

    def load_seed(SI_, AD_, cfg, cache_, dev_, pos_, offsets_, common, ctx, seed, truth_):
        if seed not in seeds:
            r = np.random.Generator(np.random.PCG64(seed % 1000))
            Y0 = r.normal(0, 1, (n, 30, 2)); y = np.stack([truth_[w] for w in dev_.window_id])
            acts = {int(i): {'Y': r.normal(0, 1, (5, 30, 2)), 'kind': np.zeros(5, dtype=np.int64), 'M6': r.normal(0, 1, (6, 30, 2)),
                             'k0': 0, 'row_offset': int(offsets_[p])} for i, p in enumerate(pos_) if dev_.repl[i]}
            E = Y0 - y
            seeds[seed] = (r.normal(0, 1, (n, 36)), Y0, E, np.sqrt((E ** 2).sum(-1)).mean(-1) * 1000.0, acts, 5 * len(acts))
        return seeds[seed]
    AD.WomdCache = lambda: cache
    SI.stand_in_truth = lambda cache_, requested: {w: truth[w] for w in keep_ids}
    AD.select_womd_history = lambda path, cache_, final: (SimpleNamespace(**{k: (v.copy() if isinstance(v, np.ndarray) else list(v) if isinstance(v, list) else v) for k, v in vars(dev).items()}), None, None, pos, offsets)
    D.load_seed = load_seed


def write_config(root):
    os.makedirs(root, exist_ok=True)
    with open(os.path.join(CODE, 'config_c.json'), encoding='utf-8') as f:
        cfg = json.load(f)
    files = {}
    for name in cfg['womd_files']:
        p = os.path.join(root, 'fake_' + name)
        with open(p, 'w', encoding='utf-8') as f:
            f.write('fake %s\n' % name)
        files[name] = [p, hashlib.sha256(open(p, 'rb').read()).hexdigest()]
    cfg['womd_files'] = files
    cfg['womd_feature_dir'] = root
    cfg['workers'] = 1
    p = os.path.join(root, 'config_smoke.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(cfg, f, indent=1, sort_keys=True)
    return p


def step(argv):
    sys.meta_path.insert(0, _Finder())
    sys.path[:0] = [CODE] + EXTRA
    sys.path.insert(0, HERE)
    import stub_c_v3 as H
    H.PREPARE = fake_prepare
    return H.main(argv)


def run_all(root):
    if os.path.exists(root):
        raise SystemExit('%s exists' % root)
    cfg = write_config(root)
    me = os.path.abspath(__file__)
    rcs = {}
    for nm in ('full', 'timing', 'guards'):
        cmd = [sys.executable, me, '--step', nm, '--code', CODE, '--config', cfg, '--out', os.path.join(root, nm),
               '--trace', os.path.join(root, 'trace_%s.json' % nm)]
        with open(os.path.join(root, nm + '.stderr'), 'w', encoding='utf-8') as e:
            rcs[nm] = subprocess.call(cmd, stderr=e)
    cmd = [sys.executable, me, '--step', 'cover', '--code', CODE, '--out', os.path.join(root, 'COVERAGE.json'), '--trace'] + \
          ['%s=%s' % (nm, os.path.join(root, 'trace_%s.json' % nm)) for nm in ('full', 'timing', 'guards')]
    rcs['cover'] = subprocess.call(cmd)
    print(json.dumps(rcs))


if __name__ == '__main__':
    if sys.argv[1] == '--step':
        sys.exit(step(sys.argv[2:]))
    run_all(sys.argv[1])
