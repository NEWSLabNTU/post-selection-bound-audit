#!/usr/bin/env python3
"""CL133 import test on 241 (no scene read, no H5 write).

Runs the exact import path of run_cl133_b1.py (CL61 entry load_writer + load_provenance_base, then the imports
native_write makes) with the guard in RECORD mode, then reports:
  - __file__ of every loaded metadrive* / scenarionet* / unitraj* module and whether it lies under an allowed root
    (the /home/thsxw/cl133/src copies, the bound UniTraj tree, the CL133 provenance copy);
  - every network / write / process event the guard saw (allowed write root: the import-test work dir only);
  - a before/after stat snapshot of the source copies (any created / changed / removed file = write into a package dir).
Usage: import_test_241.py PLAN.json PLAN_SHA256 WORK_DIR
"""
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def snapshot(roots):
    out = {}
    for r in roots:
        for d, dirs, files in os.walk(r):
            for n in dirs + files:
                p = os.path.join(d, n)
                st = os.lstat(p)
                out[p] = (st.st_size, st.st_mtime_ns, st.st_mode)
    return out


def main(argv):
    plan_path, plan_sha, work = argv[1], argv[2], Path(argv[3])
    if sha_file(plan_path) != plan_sha:
        raise SystemExit('plan SHA mismatch')
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    for sub in ('tmp', 'mpl', 'cache', 'numba'):
        (work / sub).mkdir(parents=True, exist_ok=True)
    if sha_file(plan['guard']['path']) != plan['guard']['sha256']:
        raise SystemExit('guard SHA mismatch')
    gspec = importlib.util.spec_from_file_location('cl133_guard', plan['guard']['path'])
    G = importlib.util.module_from_spec(gspec)
    gspec.loader.exec_module(G)
    before = snapshot(plan['source_roots'])
    events = G.install([str(work)], strict=False)
    for item in plan['source_roots']:
        sys.path.insert(0, item)
    if sha_file(plan['cl61_entry']['path']) != plan['cl61_entry']['sha256']:
        raise SystemExit('entry SHA mismatch')
    spec = importlib.util.spec_from_file_location('cl61_full_entry', plan['cl61_entry']['path'])
    F = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(F)
    W = F.load_writer(plan)
    F.load_provenance_base(plan)
    from unitraj.datasets.autobot_dataset import AutoBotDataset  # noqa: F401  (as native_write)
    from omegaconf import OmegaConf  # noqa: F401
    import h5py  # noqa: F401
    from metadrive.scenario.scenario_description import MetaDriveType  # noqa: F401
    from scenarionet.common_utils import read_scenario  # noqa: F401
    after = snapshot(plan['source_roots'])
    allowed = tuple(plan['source_roots']) + (plan['unitraj_root'], str(Path(plan['provenance_base_dataset']['path']).parent))
    mods = {}
    for name, m in sorted(sys.modules.items()):
        if name.split('.')[0] in ('metadrive', 'scenarionet', 'unitraj'):
            f = getattr(m, '__file__', None)
            mods[name] = {'file': f, 'allowed': bool(f) and str(f).startswith(allowed),
                          'namespace_stub': f is None}
    changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    out = {'python': sys.executable, 'env': {k: os.environ.get(k) for k in (
               'CUDA_VISIBLE_DEVICES', 'MPLCONFIGDIR', 'XDG_CACHE_HOME', 'TMPDIR', 'NUMBA_CACHE_DIR', 'PYTHONDONTWRITEBYTECODE')},
           'writer_config_equals_read_config': json.loads(Path(plan['read_config']['path']).read_text()) == W.CONFIG,
           'modules': mods,
           'modules_outside_allowed': [n for n, v in mods.items() if not v['allowed'] and not v['namespace_stub']],
           'namespace_stubs': [n for n, v in mods.items() if v['namespace_stub']],
           'guard_events': [list(map(str, e)) for e in events],
           'source_tree_changes': changed, 'source_tree_entries': len(after)}
    out['refused_events'] = [list(map(str, e)) for e in events if e[0] == 'REFUSED']
    out['status'] = 'PASS' if not out['modules_outside_allowed'] and not out['refused_events'] and not changed \
        and out['writer_config_equals_read_config'] else 'FAIL'
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
