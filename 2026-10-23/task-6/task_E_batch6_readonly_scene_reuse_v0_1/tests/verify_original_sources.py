"""Read-only source checks; writes only its new local evidence JSON."""
import ast
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DELIVERY = Path('D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23')
OLD_E = DELIVERY / 'task_E/v0_13_external_approval'
CANDIDATE = DELIVERY / 'task_D_production_recovery_approval_candidate_v0_1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def function(path, name):
    return next(n for n in ast.parse(path.read_text(encoding='utf-8-sig')).body
                if isinstance(n, ast.FunctionDef) and n.name == name)


def main():
    rows = []
    bindings = json.loads((ROOT / 'upstream/SOURCE_BINDINGS.json').read_text(encoding='utf-8'))
    for row in bindings['files']:
        p = DELIVERY / row['relative_path']
        rows.append({'path': str(p), 'expected_sha256': row['sha256'], 'actual_sha256': sha(p),
                     'unchanged': sha(p) == row['sha256']})
    original = json.loads((OLD_E / 'HANDOFF.json').read_text(encoding='utf-8'))
    for name, digest in original['code_sha256'].items():
        p = OLD_E / 'code' / name
        rows.append({'path': str(p), 'expected_sha256': digest, 'actual_sha256': sha(p),
                     'unchanged': sha(p) == digest})
    manifest = json.loads((CANDIDATE / 'FILES_SHA256.json').read_text(encoding='utf-8'))
    used = {'MACHINE_PLAN_CANDIDATE.json', 'PENDING_APPROVAL.json', 'FROZEN_BATCH_BINDINGS.json',
            'SOURCE_213_RISK.md', 'CODE_CONFIG_ENVIRONMENT_BINDINGS.json', 'BUDGET_RECOMPUTATION.json'}
    for row in manifest['files']:
        if row['relative_path'] in used:
            p = CANDIDATE / row['relative_path']
            rows.append({'path': str(p), 'expected_sha256': row['sha256'], 'actual_sha256': sha(p),
                         'unchanged': sha(p) == row['sha256']})
    before = OLD_E / 'code/external_approval_contract.py'
    after = ROOT / 'code/external_approval_contract.py'
    checks = {name: ast.dump(function(before, name)) == ast.dump(function(after, name))
              for name in ('realpath', 'read_bound', 'load_bound', 'same', 'under', 'validate_boundary')}
    ordinary = copy.deepcopy(function(after, 'authorize'))
    ordinary.body = [n for n in ordinary.body if not (isinstance(n, ast.If)
        and isinstance(n.test, ast.Call) and isinstance(n.test.func, ast.Name)
        and n.test.func.id == 'recovery_profile')]
    checks['original_authorize_predicates_exact_AST_before_added_profile_hook'] = (
        ast.dump(ordinary) == ast.dump(function(before, 'authorize')))
    pending = json.loads((CANDIDATE / 'PENDING_APPROVAL.json').read_text(encoding='utf-8'))
    result = {'schema': 'local-original-source-immutability-v1', 'files': rows, 'AST_checks': checks,
        'real_pending_approved': pending['approved'],
        'new_code_sha256': {p.name: sha(p) for p in sorted((ROOT / 'code').glob('*.py'))},
        'production_action': False}
    result['pass'] = all(r['unchanged'] for r in rows) and all(checks.values()) and pending['approved'] is False
    out = ROOT / 'outputs/ORIGINAL_SOURCES_AND_AST.json'
    if out.exists():
        raise RuntimeError('source result already exists; refusing overwrite')
    out.write_text(json.dumps(result, indent=2, ensure_ascii=True) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
