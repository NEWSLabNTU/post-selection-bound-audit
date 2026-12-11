"""CL v0.83 (pending ruling #9): who imports unitraj common_utils.py, from where, and what binds it.  Local, static,
read-only: every file is read by its local copy whose SHA equals the bound one; each import is located by AST (line
number + source text), each stubbed-package site by its `__path__` assignment.  Prints the evidence JSON."""
import ast
import hashlib
import json
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
D41 = T5 / 'cl83_driver_v4_1'
V4 = T5 / 'cl75_driver_v4'
S0 = T5 / 'cl61_h5_contract/stage0/code'
R2 = T5 / 'cl61_h5_contract/stage1r2/code'
E = T5 / 'task_D_batch6_index_gate_native_v0_6/package/E'
SRC = T5 / 'task_D_v0_48_streaming_feasibility/sources'
FILES = {  # role: (local copy, bound SHA or None)
    'code/d_parent.py': (S0 / 'd_parent.py', '1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03'),
    'code/run_full_autobot_h5.py': (S0 / 'run_full_autobot_h5.py', 'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f'),
    'code/base_dataset_provenance.py': (S0 / 'base_dataset_provenance.py', '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'),
    'code/shared_budget.py': (S0 / 'shared_budget.py', '69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4'),
    'code/ledger_client.py': (S0 / 'ledger_client.py', 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'),
    'code/supervisor.py': (R2 / 'supervisor.py', '4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f'),
    'code/verify_full_h5.py': (V4 / 'verify_full_h5.py', 'a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd'),
    'code/serial_driver.py (v4.1)': (D41 / 'serial_driver.py', None),
    'code/dev_filter_confirm.py': (V4 / 'dev_filter_confirm.py', 'c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0'),
    'code/expected_set.py': (V4 / 'expected_set.py', '99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568'),
    'code/v4_rules.py': (V4 / 'v4_rules.py', 'a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b'),
    'E/run_dynamic_autobot_sample.py': (E / 'run_dynamic_autobot_sample.py', '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'),
    'unitraj/datasets/base_dataset.py': (SRC / 'unitraj/datasets/base_dataset.py', 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
    'unitraj/datasets/autobot_dataset.py': (SRC / 'unitraj/datasets/autobot_dataset.py', '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41'),
    'B-0 supplement_committed.py (fa3c6266)': (T5 / 'cl81_b0_supplement/supplement_committed.py', 'fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e'),
    'dev confirm shell draft (8d8eecf1)': (T5 / 'cl81_dev_v1/tools/dev_confirm_standalone_draft.py', '8d8eecf10c26ac9ad21c311ec45d759f0ee0c795d274baf2e63f3dafca74bb2d')}
COMMON_UTILS = {'local_upstream_LF': SRC / 'unitraj/datasets/common_utils.py', 'sha256': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'}
SERVER_READ_RECORD = T5 / 'task_D_v0_48_streaming_feasibility/helper_sources_INDEX.json'
INTEREST = ('common_utils', 'base_dataset', 'autobot_dataset', 'unitraj', 'dev_filter_confirm', 'serial_driver')


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def scan(path):
    src = Path(path).read_text(encoding='utf-8')
    lines = src.splitlines()
    tree = ast.parse(src)
    imports, stubs, specs = [], [], []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            mod = getattr(node, 'module', None) or ''
            text = ' '.join([mod] + names)
            if any(k in text for k in INTEREST) or (isinstance(node, ast.ImportFrom) and node.level):
                imports.append({'line': node.lineno, 'source': lines[node.lineno - 1].strip()})
        elif isinstance(node, ast.Assign) and any(isinstance(t, ast.Tuple) and any(isinstance(e, ast.Attribute) and e.attr == '__path__' for e in t.elts) for t in node.targets):
            stubs.append({'line': node.lineno, 'source': lines[node.lineno - 1].strip()})
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'spec_from_file_location':
            specs.append({'line': node.lineno, 'source': lines[node.lineno - 1].strip()})
    return {'imports': sorted(imports, key=lambda r: r['line']), 'package_stub_path_sites': stubs, 'spec_from_file_location': specs}


def main():
    files = {}
    for role, (path, want) in FILES.items():
        got = sha(path)
        files[role] = {'local_copy': str(path), 'sha256': got, 'bound_sha256': want, 'sha_ok': want is None or got == want, **scan(path)}
    rec = json.loads(SERVER_READ_RECORD.read_text(encoding='utf-8'))
    row = next(s for s in rec['sources'] if s['relative_path'] == 'unitraj/datasets/common_utils.py')
    out = {
        'files': files,
        'common_utils_local': {'path': str(COMMON_UTILS['local_upstream_LF']), 'sha256': sha(COMMON_UTILS['local_upstream_LF']),
                               'bytes': COMMON_UTILS['local_upstream_LF'].stat().st_size},
        'historical_server_read': {'record': str(SERVER_READ_RECORD), 'record_sha256': sha(SERVER_READ_RECORD),
                                   'record_mtime_local': '2026-10-25 10:45:41 +0800 (local file time; Task D v0.48)', 'row': row,
                                   'note': 'a past remote read of the exact unitraj_root path; not a read of the present state'},
        'chains': [
            'WRITE: run_full_autobot_h5.load_provenance_base stubs unitraj / unitraj.datasets with __path__ = unitraj_root/... '
            '(package_stub_path_sites), checks only unitraj_source_sha256 entries (base_dataset c190bd89, autobot_dataset 620f04d3), '
            'execs base_dataset_provenance.py (8eb457b6) whose `from unitraj.datasets import common_utils` resolves under unitraj_root',
            'EXPECT / ACCEPT_EXPECT / SUPP_EXPECT: expected_set.py -> dev_filter_confirm.native_instance -> stub -> '
            '`import unitraj.datasets.base_dataset` (c190bd89 under unitraj_root) -> its common_utils import',
            'DEVFILTER (incl. the CL81 dev confirm shell draft, which builds serial_driver.devfilter_plan for the same worker): '
            'dev_filter_confirm.native_instance -> same',
            'VERIFY / ACCEPT_VERIFY: verify_full_h5.native_dataset -> stub -> autobot_dataset -> `.base_dataset` -> common_utils; '
            'only base_dataset c190bd89 is SHA-checked there',
            'driver / d_parent / supervisor / shared_budget / ledger_client / v4_rules: no unitraj import'],
        'binding_conclusion': {
            'v4': 'common_utils.py is bound nowhere (not in code_sha256, not in unitraj_source_sha256)',
            'resolution': 'the stub package unitraj.datasets has __path__ = [unitraj_root/unitraj/datasets]; a copy in code_dir '
                          'would never be imported',
            'v4.1': "code_sha256['unitraj/datasets/common_utils.py'] = f26f3866..., checked by check_code under unitraj_root at "
                    "driver start (run / accept-residual); the workers' own checks are unchanged",
            'not_covered': 'supplement tool fa3c6266 and its config, and the dev confirm draft, keep their own bindings (unchanged)'}}
    out['all_bound_sha_ok'] = all(f['sha_ok'] for f in files.values())
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out['all_bound_sha_ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
