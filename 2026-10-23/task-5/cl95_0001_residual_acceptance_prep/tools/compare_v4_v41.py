#!/usr/bin/env python3
"""CL v0.95 approval note point 5: compare the acceptance path between driver v4 (567968a6, precedent B-3) and v4.1
(4ef75682) by AST source slices, and the two configs for the fields the path reads.  Parses only; imports neither driver."""
import ast
import difflib
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(r'D:\Codex\2026-10-23\task-5')
CL95 = ROOT / 'cl95_0001_residual_acceptance_prep'
V4 = ROOT / r'cl75_driver_v4\serial_driver.py'
V41 = ROOT / r'cl83_driver_v4_1\serial_driver.py'
CFG4 = ROOT / r'cl75_driver_v4\stage_b3\evidence\files\serial_config_v4.json'
DRAFT = CL95 / 'SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json'
NAMES = ['accept_residual', 'StatusOnly', 'load_config', 'unbound', 'check_code', 'imports', 'step_of', 'product_identity',
         'batch_cfg', 'shell_section', 'expect_plan', 'make_launcher', 'make_proof', 'judge_expected', 'a_rows_for',
         'bound_bytes_path', 'ego_exclusion_map', 'receipt_clean', 'compact_run', 'bound_bytes', 'load_json', 'write_new',
         'detach', 'launch', 'main']
CONSTS = ['SCHEMA', 'DRIVER_VERSION', 'CHECKER_SHA', 'BASE_SHA', 'RECEIPT_NAME', 'EXPECTED_CONFIG', 'CODE_FILES',
          'BATCH_COMMON', 'BATCH_OWN', 'STATUS_ORDER', 'UNITRAJ_ROOT_FILES']


def slices(path):
    src = path.read_text(encoding='utf-8')
    tree = ast.parse(src)
    defs, consts = {}, {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            defs[node.name] = (node.lineno, node.end_lineno, ast.get_source_segment(src, node))
        elif isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            consts[node.targets[0].id] = ast.get_source_segment(src, node)
    return defs, consts


def main():
    d4, c4 = slices(V4)
    d41, c41 = slices(V41)
    rows, diffs = [], []
    for n in NAMES:
        a, b = d4.get(n), d41.get(n)
        same = bool(a and b and a[2] == b[2])
        rows.append({'name': n, 'v4_lines': a and [a[0], a[1]], 'v41_lines': b and [b[0], b[1]], 'identical_source': same,
                     'v4_sha256': a and hashlib.sha256(a[2].encode()).hexdigest(), 'v41_sha256': b and hashlib.sha256(b[2].encode()).hexdigest()})
        if a and b and not same:
            diffs.append(''.join(difflib.unified_diff(a[2].splitlines(True), b[2].splitlines(True), 'v4:' + n, 'v4.1:' + n, n=2)))
    const_rows = [{'name': n, 'identical_source': c4.get(n) == c41.get(n), 'v4': (c4.get(n) or '')[:200], 'v41': (c41.get(n) or '')[:200]} for n in CONSTS]

    cfg4, draft = json.loads(CFG4.read_text(encoding='utf-8')), json.loads(DRAFT.read_text(encoding='utf-8'))
    common = ('code_dir', 'c_dir', 'endpoint', 'project_root', 'python', 'e_dir', 'e_sha256', 'unitraj_root', 'unitraj_source_sha256',
              'provenance_base_dataset', 'read_config', 'tmpfs_bytes', 'rlimit_as_bytes', 'wall_seconds', 'memory_max_bytes',
              'checker_timeout_seconds', 'devfilter_rlimit_fsize_bytes', 'code_sha256', 'metadrive_sha256', 'a_ego_exclusions',
              'control_dir', 'cross_stage_ledger_sha256', 'signature_reference_batch6_sample', 'approved_contract_sha256',
              'rule_version', 'checker_sha256', 'section_1_1_not_applicable')
    cfg_rows = [{'key': k, 'same': cfg4.get(k) == draft.get(k), 'v4': json.dumps(cfg4.get(k), ensure_ascii=False)[:160],
                 'draft': json.dumps(draft.get(k), ensure_ascii=False)[:160]} for k in common]
    code_changed = sorted(k for k in set(cfg4['code_sha256']) | set(draft['code_sha256']) if cfg4['code_sha256'].get(k) != draft['code_sha256'].get(k))
    e4 = {e['batch_id']: e for e in cfg4['sequence']}
    ed = {e['batch_id']: e for e in draft['sequence']}
    keys01 = sorted(k for k in set(e4['train-s02-batch-0001']) | set(ed['train-s02-batch-0001']) if e4['train-s02-batch-0001'].get(k) != ed['train-s02-batch-0001'].get(k))
    keys08 = sorted(k for k in set(e4['train-s02-batch-0008']) | set(ed['train-s02-batch-0008']) if e4['train-s02-batch-0008'].get(k) != ed['train-s02-batch-0008'].get(k))
    out = {'functions': rows, 'constants': const_rows, 'config_common': cfg_rows, 'code_sha256_changed': code_changed,
           'sequence_0001_differs_keys': keys01, 'sequence_0008_differs_keys': keys08,
           'acceptance_0008_same_as_v4_config': cfg4['acceptance'][0] == draft['acceptance'][0],
           'accept_args_0008_scene_manifest': ed['train-s02-batch-0008']['scene_manifest']['sha256']}
    (CL95 / 'evidence' / 'compare_v4_v41.json').write_bytes(json.dumps(out, ensure_ascii=False, indent=1).encode('utf-8'))
    (CL95 / 'evidence' / 'compare_v4_v41_function_diffs.diff').write_bytes('\n'.join(diffs).encode('utf-8'))
    print('functions differ:', [r['name'] for r in rows if not r['identical_source']])
    print('accept_residual identical:', next(r for r in rows if r['name'] == 'accept_residual')['identical_source'], next(r for r in rows if r['name'] == 'accept_residual')['v41_sha256'])
    print('constants differ:', [r['name'] for r in const_rows if not r['identical_source']])
    print('config common differ:', [r['key'] for r in cfg_rows if not r['same']])
    print('code_sha256 changed:', code_changed)
    print('seq 0001 differ:', keys01, ' seq 0008 differ:', keys08, ' acc0 same:', out['acceptance_0008_same_as_v4_config'])
    print('---'); print('\n'.join(diffs)[:6000])


if __name__ == '__main__':
    main()
