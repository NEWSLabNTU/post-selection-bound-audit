"""Build stage1_config.json (bound by SHA) from the stage-0 code manifest, the preflight observations and
FUTURE_OBLIGATIONS.json.  Local only."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parents[1]
S0_CODE = S1.parent / 'stage0' / 'code'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
CODE_DIR = P + '/code/task_CL62_h5_batch0006'
B6 = P + '/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


pre = {}
for line in (S1 / 'evidence/preflight/stdout.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    pre[row['kind']] = row
seen = {f['path']: f['sha256'] for f in pre['bindings']['files']}
plan = pre['sample_runtime_plan']
future = json.loads((HERE / 'FUTURE_OBLIGATIONS.json').read_text(encoding='utf-8'))
manifest = json.loads((S1.parent / 'stage0/evidence/CODE_MANIFEST.json').read_text(encoding='utf-8'))
s0 = {r['path']: r['sha256'] for r in manifest['files']}
code_files = {n: S0_CODE / n for n in ('supervisor.py', 'd_parent.py', 'run_full_autobot_h5.py', 'verify_full_h5.py',
                                       'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py')}
code_files['stage1_driver.py'] = S1 / 'code' / 'stage1_driver.py'
code_sha = {n: sha(p) for n, p in code_files.items()}
for n in code_files:
    if n != 'stage1_driver.py':
        assert code_sha[n] == s0[n], 'stage-0 SHA changed: ' + n


def bound(path):
    assert seen[path], path
    return {'path': path, 'sha256': seen[path]}


E = P + '/code/task_D_batch6_recovery_v0_5/E'
cfg = {
    'schema': 'cl62-stage1-config-v1', 'batch_id': 'train-s02-batch-0006', 'targets': 41600, 'expected_scene_count': 3532,
    'task_id': 'cl62-train-s02-batch-0006-autobot-full', 'component': 'cl62_full_autobot_h5',
    'output_root': P + '/data/h5/train-s02-batch-0006-autobot-full', 'control_dir': P + '/runtime/task_CL62_h5_batch0006',
    'code_dir': CODE_DIR, 'code_sha256': code_sha,
    'c_dir': P + '/code/task_C_cross_stage_ledger_v1_2',
    'cross_stage_ledger_sha256': seen[P + '/code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py'],
    'endpoint': {'kind': 'unix', 'path': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock'},
    'project_root': P, 'python': plan['python'],
    'e_dir': E, 'e_sha256': {n: seen[E + '/' + n] for n in ('run_dynamic_autobot_sample.py', 'corrected_target_gate.py',
                                                           'frozen_sample_expectations.py', 'reservation_semantics_v1.py',
                                                           'native_h5_ledger_adapter.py', 'ledger_client.py',
                                                           'external_approval_contract.py')},
    'unitraj_root': plan['unitraj']['root'], 'unitraj_source_sha256': plan['unitraj']['source_sha256'],
    'provenance_base_dataset': {'path': CODE_DIR + '/base_dataset_provenance.py', 'sha256': code_sha['base_dataset_provenance.py']},
    'read_config': bound(plan['read_config']['path']), 'a_targets': bound(plan['a_targets']['path']),
    'scene_manifest': bound(B6 + '/scenes/index/scene_manifest.json'),
    'conversion_binding': bound(B6 + '/scenes/index/conversion_binding.json'),
    'dataset_mapping': bound(B6 + '/scenes/index/dataset_mapping.pkl'), 'scenario_root': B6 + '/scenes/index',
    'start_tokens': None, 'recovered_index': bound(B6 + '/recovered_index.result.json'),
    'sample': {'h5': bound(B6 + '/autobot_sample/0.h5'), 'file_list': bound(B6 + '/autobot_sample/file_list.pkl'), 'compare': True},
    'tmpfs_bytes': 2 * 1024 ** 3, 'rlimit_as_bytes': 16 * 1024 ** 3, 'wall_seconds': 6 * 3600,
    'memory_max_bytes': 12 * 1024 ** 3, 'checker_timeout_seconds': 7200,
    'future_autobot_h5_bytes': future['future_autobot_h5_total'],
    'future_obligations_sha256': sha(HERE / 'FUTURE_OBLIGATIONS.json'),
}
assert cfg['e_sha256']['run_dynamic_autobot_sample.py'].startswith('74afc0e0')
assert cfg['e_sha256']['corrected_target_gate.py'].startswith('dee55254')
assert cfg['unitraj_source_sha256']['unitraj/datasets/base_dataset.py'].startswith('c190bd89')
assert cfg['sample']['h5']['sha256'].startswith('98aca37d') and cfg['scene_manifest']['sha256'].startswith('cef7a109')
assert cfg['recovered_index']['sha256'].startswith('81870d0b') and cfg['cross_stage_ledger_sha256'].startswith('81af7620')
raw = json.dumps(cfg, sort_keys=True, indent=1).encode('utf-8')
(HERE / 'stage1_config.json').write_bytes(raw)
print('stage1_config.json', hashlib.sha256(raw).hexdigest())
for n, d in code_sha.items():
    print(d[:16], n)
