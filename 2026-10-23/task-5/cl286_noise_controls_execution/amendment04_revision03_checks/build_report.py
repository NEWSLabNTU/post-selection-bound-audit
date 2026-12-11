from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib
import json
import re

CHECKS = Path(__file__).resolve().parent
TASK = CHECKS.parent
WORK = TASK.parent
FIXTURE = TASK / 'amendment04_work' / 'revision03_fixture'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def cell(value):
    return str(value).replace('|', '\\|').replace('\r', '').replace('\n', '<br>')

before = read_json(CHECKS / 'INPUT_HASHES_BEFORE.json')
after = read_json(CHECKS / 'INPUT_HASHES_AFTER.json')
members = read_json(CHECKS / 'AMENDMENT04_BEFORE.json')
scope = read_json(CHECKS / 'SCOPE_PROOF.json')
results_path = FIXTURE / 'results.json'
results = read_json(results_path)
inventory_path = CHECKS / 'PENDING_RESIDUE_INVENTORY.json'
inventory = read_json(inventory_path)
cleanup_path = CHECKS / 'PENDING_RESIDUE_CLEANUP.json'
cleanup = read_json(cleanup_path)
procedure = TASK / 'RELEASE_PROCEDURE_AMENDMENT_04.md'
section_path = CHECKS / 'RUNTIME_SECTION.md'
section_bytes = section_path.read_bytes()
old_procedure = (CHECKS / 'RELEASE_PROCEDURE_BEFORE.md').read_bytes()
new_procedure = procedure.read_bytes()
test_path = TASK / 'amendment04' / 'tests' / 'revision03_runtime_root.py'
diff_path = CHECKS / 'RELEASE_PROCEDURE.diff'

assert len(before) == len(after) == 8
for relative, digest in after.items():
    assert sha(TASK / relative) == digest, relative
    if relative.startswith('amendment04/'):
        assert before[relative] == digest, relative
assert hashlib.sha256(old_procedure).hexdigest() == before[procedure.name]
assert new_procedure.count(section_bytes + b'\n') == 1
assert new_procedure.replace(section_bytes + b'\n', b'', 1) == old_procedure
current_members = {p.relative_to(TASK / 'amendment04').as_posix(): sha(p)
                   for p in (TASK / 'amendment04').rglob('*') if p.is_file()}
assert len(members) == scope['existing_amendment04_members'] == 65
assert all(current_members.get(k) == v for k, v in members.items())
assert sorted(set(current_members) - set(members)) == ['tests/revision03_runtime_root.py']
assert scope['all_existing_members_byte_identical']
assert scope['procedure_only_one_section_inserted']
assert scope['procedure_sha256'] == sha(procedure) == results['procedure_sha256']
assert scope['test_sha256'] == sha(test_path) == results['test_sha256']
assert scope['test_results_sha256'] == sha(results_path)
assert results['passed'] and len(results['assertions']) == 83
assert not results['exceptions']
assert all(a['passed'] and a['actual'] == a['expected'] for a in results['assertions'])
for flag in ('real_log_read', 'real_pending_writes', 'inherited_tests_run',
             'release_builder_or_verifier_run'):
    assert results[flag] is False
assert sha(inventory_path) == cleanup['inventory_sha256']
assert inventory['totals'] == dict(directories=4377, files=4394, bytes=11900547)
assert inventory['totals'] == inventory['reference_totals']
assert all(v == 0 for v in inventory['differences'].values())
assert len(inventory['files']) == 4394 and len(inventory['directories']) == 4377
assert sum(item['size'] for item in inventory['files']) == 11900547
assert inventory['canonical_formal_log_key'] == 'bab5f9d644f49b8a'
assert set(inventory['protected_keys_absent']) == {'bab5f9d644f49b8a', '59d4f7776ca865f2'}
assert cleanup['deleted_files'] == 4394 and cleanup['deleted_directories'] == 4377
assert cleanup['root_retained'] and cleanup['root_empty'] and cleanup['formal_log_unchanged']
assert cleanup['protected_keys_absent_before']
assert inventory['formal_log_sha256_before'] == cleanup['formal_log_sha256_before'] == cleanup['formal_log_sha256_after']
pending = TASK / 'access_log_pending'
assert pending.is_dir() and not list(pending.iterdir())

references = {
    'cl411_gate_heldout_confirmation_cl286_resolution02/PROMPT_CL286_AMENDMENT_04_REVISION_03.md': '27c3e577d75b1e22d4cb38889b4a6ebc70df31fed60128c77172da76002f7da3',
    'cl409_gate_three_deliveries_1524/RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md': 'dc8c38f5705a74d5e3169e4ed29dfaa35110fc6eb3dfbdb5a4e87886c68a13a4',
    'cl402_gate_womd_v0_13/RULINGS_2026-11-20_1242_two_items.md': '27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a',
    'cl410_rulings_1539_freeze_exposure/RULINGS_2026-11-20_1539_three_items.md': 'c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e',
}
for relative, digest in references.items():
    assert sha(WORK / relative) == digest, relative

negative_rows = []
for mode in ('attach', 'continue'):
    data = read_json(FIXTURE / mode / (mode + '.alternate.json'))
    assert data['error']['type'] == 'UnicodeDecodeError'
    assert not data['external_metadata_calls']
    assert data['additional_role_opens'] == data['actual_subprocesses'] == 0
    negative_rows.append('| --{} | {} | {} | {} | {} |'.format(
        mode, cell(data['error']['type']), cell(data['error']['text']),
        len(data['external_metadata_calls']), data['additional_role_opens']))

artifact_paths = [CHECKS / name for name in (
    'INPUT_HASHES_BEFORE.json', 'INPUT_HASHES_AFTER.json', 'AMENDMENT04_BEFORE.json',
    'SCOPE_PROOF.json', 'RELEASE_PROCEDURE_BEFORE.md', 'RUNTIME_SECTION.md',
    'RELEASE_PROCEDURE.diff', 'PENDING_RESIDUE_INVENTORY.json',
    'PENDING_RESIDUE_BLOCKED.json', 'PENDING_RESIDUE_CLEANUP.json')]
artifact_paths += [test_path, results_path]
for mode in ('attach', 'continue'):
    artifact_paths += [FIXTURE / mode / (mode + '.' + copy + '.json')
                       for copy in ('alternate', 'installed')]

replacements = {
    'TIME': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
    'REFERENCES': '\n'.join('| `{}` | `{}` | PASS |'.format(k, v) for k, v in references.items()),
    'INPUT_HASHES': '\n'.join('| `{}` | `{}` | `{}` | {} |'.format(
        k, before[k], after[k], 'UNCHANGED' if before[k] == after[k] else 'SECTION INSERTED') for k in before),
    'MEMBER_COUNT': str(len(members)),
    'PROCEDURE_SHA': sha(procedure),
    'DIFF_PATH': str(diff_path),
    'DIFF_SHA': sha(diff_path),
    'SECTION': section_bytes.decode('utf-8').rstrip(),
    'DIFF': diff_path.read_text(encoding='utf-8').rstrip(),
    'TEST_PATH': str(test_path),
    'TEST_SHA': sha(test_path),
    'RESULT_PATH': str(results_path),
    'RESULT_SHA': sha(results_path),
    'NEGATIVE_CASES': '\n'.join(negative_rows),
    'ASSERTIONS': '\n'.join('| {} | {} | {} | PASS |'.format(
        i, cell(a['case']), cell(a['assertion'])) for i, a in enumerate(results['assertions'], 1)),
    'INVENTORY_PATH': str(inventory_path),
    'INVENTORY_SHA': sha(inventory_path),
    'LOG_BEFORE': cleanup['formal_log_sha256_before'],
    'LOG_AFTER': cleanup['formal_log_sha256_after'],
    'CLEANUP_PATH': str(cleanup_path),
    'CLEANUP_SHA': sha(cleanup_path),
    'ARTIFACTS': '\n'.join('| `{}` | `{}` |'.format(p, sha(p)) for p in artifact_paths),
}
template = (CHECKS / 'REPORT_TEMPLATE.md').read_text(encoding='utf-8')
assert set(re.findall(r'%%([A-Z_]+)%%', template)) == set(replacements)
report_text = re.sub(r'%%([A-Z_]+)%%', lambda m: replacements[m.group(1)], template)
assert not re.search(r'%%[A-Z_]+%%', report_text)
assert '\\u005c' not in report_text and '\ufffd' not in report_text
report_path = TASK / 'REPORT_CL286_AMENDMENT_04_REVISION_03.md'
report_path.write_bytes(report_text.encode('utf-8'))
output = dict(report=str(report_path), sha256=sha(report_path),
              procedure_sha256=sha(procedure), results_sha256=sha(results_path),
              inventory_sha256=sha(inventory_path), cleanup_sha256=sha(cleanup_path))
(CHECKS / 'REPORT_SHA256.json').write_bytes((json.dumps(output, indent=2) + '\n').encode('utf-8'))
print(json.dumps(output))
