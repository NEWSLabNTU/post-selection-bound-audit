"""CL999G supplement 01 section 2: label-free recomputation of v0 and numeric L, sealed before the label join.

For every scoring-eligible window of the a1 run it recomputes the anchor ego speed v0 (m/s, cache field
ego_speed_t0_mps) and the numeric L (cache field L_w), with the code root and configuration a1 used, under the same
conditions: python -I -B, private standard streams, the bound driver's code check, configuration stage, Landlock read
restriction (with the denied probe) and loaded-module checks.  The launch runs it under strace like a1.

It reuses the functions of the bound driver apply_heldout_r3.py (digest below) unchanged, by importing that file from
the code root: verify_code, fix_import_path, load_config, load_receipt, read_entry, load_heldout_system,
eligibility_from_safe_keys, check_loaded_modules.  It never opens a handoff, never applies a policy, never imports
h5py or a label-side module (the bound FORBIDDEN_MODULES check runs before and after).

Reconciliation, all must hold or nothing is sealed:
  * the a1 seal manifest hashes to the bound value and every file it lists hashes to the listed digest;
  * the three systems give the same window keys, the same v0 bytes and the same L;
  * the keys equal the a1 common.npz keys, in the same order;
  * for each system, the band of L by the registered cut (actions.quintiles: replaceable windows L > 0,
    searchsorted([26, 52], L, side='left'), otherwise -1) equals that system's sealed a1 cells.L_band, window by window.
Output in PRIVATE_DIR: v0_L.npz (prejoin.write_package format), evidence.json, v0L_manifest.json (digests of both),
PUBLIC.json {exit_status, windows, band_mismatch_windows, manifest_sha256}.  Nothing is printed.
usage: python -I -B restage_v0L.py CODE_ROOT CONFIG CONFIG_SHA256 A1_ROOT PRIVATE_DIR
exit: 0 sealed; 2 band reconciliation failed (no v0_L.npz); 3 refused or failed (traceback only in PRIVATE_DIR).
"""

import hashlib
import importlib.util
import json
import os
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVER_SHA256 = '93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824'
A1_MANIFEST_SHA256 = '5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'
BAND_CUTS = (26, 52)
PUBLIC_FIELDS = ('band_mismatch_windows', 'exit_status', 'manifest_sha256', 'windows')
SCHEMA = 'cl999g-v0-L-v1'


class Refused(Exception):
    """A binding, digest or reconciliation refusal."""


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


# ---- pure parts (synthetic self-tests call these directly) -------------------------------------------------------
def load_driver(code_root):
    path = Path(code_root) / 'apply_heldout_r3.py'
    if sha_file(path) != DRIVER_SHA256:
        raise Refused('bound driver digest differs')
    spec = importlib.util.spec_from_file_location('apply_heldout_r3', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules['apply_heldout_r3'] = module
    spec.loader.exec_module(module)
    return module


def verify_a1(a1_root, manifest_sha256):
    """The a1 seal manifest by digest, then every file it lists by its listed digest; returns the file table."""
    root = Path(a1_root)
    raw = (root / 'seal_manifest.json').read_bytes()
    if sha_bytes(raw) != manifest_sha256:
        raise Refused('a1 seal manifest digest differs from the bound value')
    manifest = json.loads(raw)
    table = dict(manifest['shared'])
    for system, entry in manifest['systems'].items():
        table[f'system_{system}.npz'] = entry['system_npz']
        table[f'displacement/{system}.json'] = entry['displacement_json']
    for rel, want in sorted(table.items()):
        if sha_file(root / rel) != want:
            raise Refused('a1 sealed file differs from the manifest')
    return table, sorted(manifest['systems'])


def package_value(path, route):
    """One value of a prejoin.write_package file: follow route through the metadata; an {'array': key} leaf is loaded."""
    import numpy as np
    with np.load(path, allow_pickle=False) as z:
        node = json.loads(bytes(z['metadata']).decode('utf-8'))
        for step in route:
            node = node[step]
        if isinstance(node, dict) and set(node) == {'array'}:
            return np.array(z[node['array']])
        return node


def bands(excess):
    import numpy as np
    excess = np.asarray(excess)
    return np.where(excess > 0, np.searchsorted(list(BAND_CUTS), excess, side='left'), -1)


def reconcile(per_system, a1_keys, a1_bands):
    """per_system: {sid: (keys, v0, L)}; a1_bands: {sid: sealed L_band}.  Returns (keys, v0, L, mismatch count)."""
    import numpy as np
    sids = sorted(per_system)
    if sids != sorted(a1_bands):
        raise Refused('systems differ from the a1 package')
    keys0, v00, L0 = per_system[sids[0]]
    for sid in sids[1:]:
        keys, v0, L = per_system[sid]
        if tuple(keys) != tuple(keys0):
            raise Refused('window keys differ between systems')
        if v0.dtype != v00.dtype or v0.shape != v00.shape or v0.tobytes() != v00.tobytes():
            raise Refused('v0 differs between systems')
        if not np.array_equal(L, L0):
            raise Refused('L differs between systems')
    if list(keys0) != list(a1_keys):
        raise Refused('window keys or their order differ from a1')
    want = bands(L0)
    mismatch = np.zeros(len(L0), dtype=bool)
    for sid in sids:
        sealed = np.asarray(a1_bands[sid])
        if sealed.shape != want.shape:
            raise Refused('a1 L_band length differs')
        mismatch |= sealed.astype(np.int64) != want.astype(np.int64)
    return tuple(keys0), v00, L0, int(mismatch.sum())


def write_outputs(private_root, write_package, keys, v0, L, evidence, mismatch):
    """v0_L.npz only when every band matched; evidence.json always; manifest and public summary last."""
    root = Path(private_root)
    artifacts = {}
    if mismatch == 0:
        body = {'schema': SCHEMA, 'keys': keys, 'v0_mps': v0, 'L': L,
                'a1_seal_manifest_sha256': evidence['a1_seal_manifest_sha256']}
        artifacts['v0_L.npz'] = write_package(root / 'v0_L.npz', body)
    with (root / 'evidence.json').open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    artifacts['evidence.json'] = sha_file(root / 'evidence.json')
    with (root / 'v0L_manifest.json').open('x', encoding='utf-8') as handle:
        json.dump(artifacts, handle, sort_keys=True, separators=(',', ':'))
    manifest_sha = sha_file(root / 'v0L_manifest.json')
    status = 0 if mismatch == 0 else 2
    write_public(root, status, len(keys), mismatch, manifest_sha)
    return status


def write_public(root, status, windows, mismatch, manifest_sha):
    body = {'exit_status': status, 'windows': windows, 'band_mismatch_windows': mismatch,
            'manifest_sha256': manifest_sha}
    if tuple(sorted(body)) != PUBLIC_FIELDS:
        raise Refused('public summary fields')
    with (Path(root) / 'PUBLIC.json').open('x', encoding='utf-8') as handle:
        json.dump(body, handle, sort_keys=True, separators=(',', ':'))


# ---- the run -----------------------------------------------------------------------------------------------------
def run(code_root, config_path, config_sha, a1_root, private_root):
    fds = {n: os.readlink(f'/proc/self/fd/{n}') for n in ('0', '1', '2') if os.path.exists(f'/proc/self/fd/{n}')}
    if any(target != '/dev/null' for target in fds.values()):
        raise Refused('the script requires private standard streams')
    own_sha = sha_file(__file__)
    A = load_driver(code_root)
    if A.CODE != Path(code_root).resolve():
        raise Refused('driver code root differs from the given code root')
    code_digests = A.verify_code(A.CODE)
    dropped_paths = A.fix_import_path()
    import load_heldout as LH
    config, declared, roots, allowed_splits = A.load_config(config_path, config_sha, LH)
    a1_table, a1_systems = verify_a1(a1_root, A1_MANIFEST_SHA256)
    if a1_systems != [str(s) for s in A.SYSTEMS]:
        raise Refused('a1 systems')

    # the same module set as the a1 run, imported before the read boundary
    import numpy as np
    import torch  # noqa: F401
    import cl240_core
    import cl244_core
    import cl259_core  # noqa: F401
    import displacement  # noqa: F401
    import prelabel  # noqa: F401
    from actions import Batch
    from anchor_keys_v1 import key as anchor_key
    import coverage_v1 as coverage
    from cl131 import cache_build, common, ledger, semantics
    from cl162 import core as pc, features_v1
    from cl449 import inputs as tools
    import first_round_refs  # noqa: F401
    import handoff  # noqa: F401
    from prejoin import write_package
    from read_isolation_retry import restrict

    mods = A.Modules()
    mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.common, mods.tools, mods.Batch = (
        pc, features_v1, ledger, cache_build, common, tools, Batch)
    mods.semantics, mods.C, mods.Q, mods.LH = semantics, cl240_core, cl244_core, LH
    loaded_before = A.check_loaded_modules(A.REQUIRED_FROM_CODE)

    runtime = [Path(sys.prefix), Path(sys.base_prefix), Path('/usr/lib'), Path('/lib'), Path('/dev/urandom'),
               Path('/etc/ld.so.cache')]
    abi = restrict([A.CODE, HERE, Path(config_path), *declared, *roots, Path(a1_root), *runtime],
                   Path(private_root), Path(private_root) / 'runtime')
    pc.setup_torch(pc.Config(device='cpu', threads=4))
    opened = set()

    def read_audit(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes)):
            opened.add(str(args[0]))

    sys.addaudithook(read_audit)
    try:
        Path(config['denied_probe']).read_bytes()
    except PermissionError:
        pass
    else:
        raise Refused('the denied probe path was readable')

    mode = config['handoff_mode']
    per_system, common_batch, counts = {}, None, None
    for system in A.SYSTEMS:
        sid = str(system)
        entry = config['systems'][sid]
        receipt = A.load_receipt(entry['receipt'], system, mode == 'real')
        binding_raw = A.read_entry(entry['binding'])
        batch, _, _, _ = A.load_heldout_system(system, binding_raw, receipt, roots, mods, config, allowed_splits)
        if common_batch is None:
            _, counts = A.eligibility_from_safe_keys(config, batch.keys, common.window_id, anchor_key, coverage)
        elif (batch.keys, batch.recording, batch.day, batch.city) != (
                common_batch.keys, common_batch.recording, common_batch.day, common_batch.city):
            raise Refused('system grouping differs')
        common_batch = batch
        per_system[sid] = (batch.keys, np.asarray(batch.speed, dtype=np.float64).copy(),
                           np.asarray(batch.excess, dtype=np.int64).copy())

    root = Path(a1_root)
    a1_keys = package_value(root / 'common.npz', ('keys',))
    a1_bands = {sid: package_value(root / f'system_{sid}.npz', ('actions', 'cells', 'L_band')) for sid in per_system}
    keys, v0, L, mismatch = reconcile(per_system, a1_keys, a1_bands)

    loaded_after = A.check_loaded_modules(A.REQUIRED_FROM_CODE)
    if A.verify_code(A.CODE) != code_digests or sha_file(__file__) != own_sha:
        raise Refused('code changed during the run')
    evidence = {'schema': SCHEMA + '-evidence', 'restage_sha256': own_sha, 'driver_sha256': DRIVER_SHA256,
                'code_sha256': code_digests, 'config_sha256': config_sha, 'input_mode': config['input_mode'],
                'handoff_mode': mode, 'allowed_splits': list(allowed_splits), 'landlock_abi': abi,
                'denied_probe': 'EACCES', 'a1_seal_manifest_sha256': A1_MANIFEST_SHA256, 'a1_files': a1_table,
                'decision_coverage': counts, 'band_cuts': list(BAND_CUTS), 'band_mismatch_windows': mismatch,
                'modules_before_boundary': loaded_before, 'modules_from_code_root': loaded_after,
                'import_paths_dropped': dropped_paths, 'python_open_attempts': sorted(opened),
                'handoff_opened': False, 'label_join_count': 0}
    return write_outputs(private_root, write_package, keys, v0, L, evidence, mismatch)


def main(argv):
    if len(argv) != 6:
        return 3
    private = Path(argv[5])
    try:
        return run(Path(argv[1]), Path(argv[2]), argv[3], Path(argv[4]), private)
    except Exception:
        with (private / 'restage_error.txt').open('x', encoding='utf-8') as handle:
            traceback.print_exc(file=handle)
        try:
            write_public(private, 3, 0, 0, None)
        except Exception:
            pass
        return 3


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
