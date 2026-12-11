"""CL v0.72: SERIAL_CONFIG_TEMPLATE_v0_72.json = SERIAL_CONFIG_TEMPLATE_1_5.json (v0.66) with
  * code dir P/code/task_CL72_h5_serial and control dir P/runtime/task_CL72_h5_serial (the deploy paths of the dev and
    batch-1 derived inputs move with the code dir);
  * code_sha256 for verify_full_h5.py v2.1 (this directory's parent), supervisor.py v2 (stage1r2, 4c741ed7), the v3 driver;
every other value unchanged (same entry builders: reservation by contract §3, FSIZE = reservation, <= 16 files,
MemoryMax 12 GiB, swap 0, tmpfs 2 GiB, 6 h per shell, external in-flight 42,422,243,329 B).  Local only."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(ROOT / 'batches_1_5'), str(ROOT / 'config')]
import build_serial_config_1_5 as B15  # noqa: E402  (v0.66 entry builders, unchanged)

B = B15.B
P = B.P
CODE_DIR = P + '/code/task_CL72_h5_serial'
CONTROL_DIR = P + '/runtime/task_CL72_h5_serial'
S1R2 = B.T5 / r'cl61_h5_contract\stage1r2'
SUPERVISOR_V2 = '4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f'
VERIFY_V2 = 'cb95728f4dbb733953e082ed13703fa27eff5fb05e37554839496814200c307e'
S0_UNCHANGED = ('d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py')
SOURCES = {**{n: B.S0 / 'code' / n for n in S0_UNCHANGED}, 'supervisor.py': S1R2 / 'code/supervisor.py',
           'verify_full_h5.py': ROOT / 'verify_full_h5.py', 'serial_driver.py': ROOT / 'serial_driver.py',
           'dev_filter_confirm.py': ROOT / 'dev_filter_confirm.py'}
INPUTS = {'dev_scene_manifest.json': ROOT / 'dev_inputs/dev_scene_manifest.json',
          'dev_targets_ego.csv.gz': ROOT / 'dev_inputs/dev_targets_ego.csv.gz',
          'batch1_scene_manifest.json': ROOT / 'batches_1_5/batch1_scene_manifest.json'}


def sha(b): return hashlib.sha256(b).hexdigest()


def main():
    B.CODE_DIR = CODE_DIR  # dev_entry / entry_1 read it at call time (deploy path of the derived inputs)
    s1 = json.loads((B.S1 / 'evidence/config/stage1_config.json').read_text(encoding='utf-8'))
    manifest = {r['path']: r['sha256'] for r in json.loads((B.S0 / 'evidence/CODE_MANIFEST.json').read_text(encoding='utf-8'))['files']}
    code_sha = {n: B.sha_path(p) for n, p in SOURCES.items()}
    assert all(code_sha[n] == manifest[n] for n in S0_UNCHANGED), 'stage-0 code changed'
    assert code_sha['supervisor.py'] == SUPERVISOR_V2
    v2_text = (S1R2 / 'code/verify_full_h5.py').read_bytes()
    assert sha(v2_text) == VERIFY_V2 and code_sha['verify_full_h5.py'] != VERIFY_V2
    future_doc = json.loads((B.S1 / 'evidence/config/FUTURE_OBLIGATIONS.json').read_text(encoding='utf-8'))
    dev_inputs = json.loads((ROOT / 'dev_inputs/DEV_INPUTS.json').read_text(encoding='utf-8'))
    b1_inputs = json.loads((ROOT / 'batches_1_5/BATCH1_INPUTS.json').read_text(encoding='utf-8'))
    reg_raw = B15.REGISTRY.read_bytes()
    assert sha(reg_raw) == B15.REGISTRY_SHA
    registry = json.loads(reg_raw)
    counts = B.a_counts()
    sequence = ([B.train_entry(n, counts, future_doc, s1) for n in range(7, 21)] + [B.dev_entry(dev_inputs)]
                + [B15.entry_2_5(n, counts, registry, s1) for n in range(2, 6)] + [B15.entry_1(counts, s1, b1_inputs)])
    preflight = ['$.sequence[%d].sample.file_list.sha256' % i for i, e in enumerate(sequence) if e['sample']]
    cfg = {
        'schema': 'cl63-serial-config-v1', 'status': 'TEMPLATE_PREFLIGHT_BINDINGS_REQUIRED',
        'revision': 'CL v0.72 (7-20, dev, 2-5, 1; verify v2.1, supervisor v2, driver cl63-serial-v3)',
        'preflight_required': {'items': preflight, 'what': 'SHA-256 of each batch sample file_list.pkl, read-only, before launch'},
        'section_1_1_not_applicable': ['train-s02-batch-0001'],
        'code_dir': CODE_DIR, 'code_sha256': code_sha, 'c_dir': s1['c_dir'],
        'cross_stage_ledger_sha256': s1['cross_stage_ledger_sha256'], 'endpoint': s1['endpoint'], 'project_root': P,
        'python': s1['python'], 'control_dir': CONTROL_DIR,
        'e_dir': s1['e_dir'], 'e_sha256': s1['e_sha256'], 'unitraj_root': s1['unitraj_root'],
        'unitraj_source_sha256': s1['unitraj_source_sha256'],
        'provenance_base_dataset': {'path': CODE_DIR + '/base_dataset_provenance.py', 'sha256': code_sha['base_dataset_provenance.py']},
        'read_config': s1['read_config'], 'tmpfs_bytes': s1['tmpfs_bytes'], 'rlimit_as_bytes': s1['rlimit_as_bytes'],
        'wall_seconds': s1['wall_seconds'], 'memory_max_bytes': s1['memory_max_bytes'],
        'checker_timeout_seconds': s1['checker_timeout_seconds'], 'devfilter_rlimit_fsize_bytes': 64 * 1024 * 1024,
        'external_inflight_bytes': 42_422_243_329,
        'external_inflight_basis': 'v0.60 raw total of isolation-ledger ACTIVE+HELD reservations, not deduplicated (stage-1 condition 1)',
        'signature_reference_batch6_sample': {'h5': s1['sample']['h5'], 'file_list': s1['sample']['file_list']},
        'inputs_deploy': {n: CODE_DIR + '/inputs/' + n for n in INPUTS},
        'sources': {'stage1_config.json': B.sha_path(B.S1 / 'evidence/config/stage1_config.json'),
                    'FUTURE_OBLIGATIONS.json': B.sha_path(B.S1 / 'evidence/config/FUTURE_OBLIGATIONS.json'),
                    'CODE_MANIFEST.json': B.sha_path(B.S0 / 'evidence/CODE_MANIFEST.json'),
                    'DEV_INPUTS.json': B.sha_path(ROOT / 'dev_inputs/DEV_INPUTS.json'),
                    'BATCH1_INPUTS.json': B.sha_path(ROOT / 'batches_1_5/BATCH1_INPUTS.json'),
                    'REBINDING_REGISTRY.json': B15.REGISTRY_SHA,
                    'SERIAL_CONFIG_TEMPLATE_1_5.json (v0.66, superseded)': B.sha_path(ROOT / 'batches_1_5/SERIAL_CONFIG_TEMPLATE_1_5.json')},
        'sequence': sequence,
    }
    for e in sequence:  # deployed inputs must be exactly the local derived files
        for key in ('scene_manifest', 'a_targets'):
            if e[key]['path'].startswith(CODE_DIR + '/inputs/'):
                assert B.sha_path(INPUTS[e[key]['path'].rsplit('/', 1)[1]]) == e[key]['sha256'], (e['batch_id'], key)
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    (HERE / 'SERIAL_CONFIG_TEMPLATE_v0_72.json').write_bytes(raw)
    print('SERIAL_CONFIG_TEMPLATE_v0_72.json', sha(raw), 'preflight items', len(preflight))
    print(json.dumps(code_sha, indent=1))


if __name__ == '__main__':
    main()
