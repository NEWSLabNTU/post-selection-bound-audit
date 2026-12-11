"""Build SERIAL_CONFIG_TEMPLATE.json (local only) for serial_driver.py.

Common values: the stage-1 config (stage1_config.json) and the stage-0 CODE_MANIFEST.  Batches 7-20: the read-only
10/26 snapshot of each batch's ACCEPTED_BATCH.json, autobot.result.json (E receipt) and dispatch.result.json, every
local copy checked against the SHA that ACCEPTED_BATCH.json binds; A targets recomputed from the local conversion
bindings and A 355221cd and compared with FUTURE_OBLIGATIONS.json.  Dev: the derived inputs (dev_inputs/DEV_INPUTS.json).
The one thing no local record holds -- each sample's file_list.pkl SHA -- stays PREFLIGHT_REQUIRED; serial_driver.py
refuses to start until finalize_config.py binds it from a read-only preflight."""
import csv
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
T5 = ROOT.parent
S0 = T5 / 'cl61_h5_contract' / 'stage0'
S1 = T5 / 'cl61_h5_contract' / 'stage1'
SNAP = T5 / r'task_D_recovery_morning_snapshot_20261026\evidence\files\runtime\task_D_batch6_recovery_v0_5_attempt1'
ORIG = T5 / r'readonly_h5_inputs_and_filelock_20261026\originals\runtime\task_D_batch6_recovery_v0_5_attempt1'
A_LOCAL = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final'
               r'\train_anchors_stride_02s_cap500.csv.gz')
DEV_RECORD = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D\config\dev_conversion.actual.json')
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
CODE_DIR = P + '/code/task_CL63_h5_serial'
PREFLIGHT = 'PREFLIGHT_REQUIRED'
S0_FILES = ('supervisor.py', 'd_parent.py', 'run_full_autobot_h5.py', 'verify_full_h5.py', 'base_dataset_provenance.py',
            'shared_budget.py', 'ledger_client.py')
DEV_TOKEN = '1ee9399285ba49c193dea19226950b7d'


def sha(b): return hashlib.sha256(b).hexdigest()


def sha_path(p): return sha(Path(p).read_bytes())


def reservation(targets):
    return ((((targets * 684254 * 5 + 3) // 4) + 4095) // 4096) * 4096 + 512 * 1024 * 1024


def a_counts():
    assert sha_path(A_LOCAL) == '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
    out = {}
    with gzip.open(A_LOCAL, 'rt', encoding='utf-8-sig', newline='') as handle:
        for x in csv.DictReader(handle):
            out[(x['recording_id'], int(x['actual_anchor_timestamp_us']))] = int(x['eligible_vehicle_target_count'])
    return out


def train_entry(n, counts, future_doc, s1):
    bid = 'train-s02-batch-%04d' % n
    base = SNAP / bid
    accepted = json.loads((base / 'ACCEPTED_BATCH.json').read_text(encoding='utf-8'))
    assert accepted['status'] == 'PASS' and accepted['batch_id'] == bid
    e_raw, d_raw = (base / 'autobot.result.json').read_bytes(), (base / 'dispatch.result.json').read_bytes()
    assert sha(e_raw) == accepted['autobot_receipt']['sha256'] and sha(d_raw) == accepted['scene_receipt']['sha256']
    e, d = json.loads(e_raw), json.loads(d_raw)
    assert e['status'] == 'PASS' and d['status'] == 'PASS' and e['batch_id'] == d['batch_id'] == bid
    assert d['scene_manifest'] == accepted['manifest'] == e['scene_manifest_binding']
    checker = e['native_e_receipt']['checker']
    table = checker['identity_count_table']
    assert checker['status'] == 'PASS' and checker['targets_actual'] == len(table) and all(r['actual'] == r['expected'] == 1 for r in table)
    assert e['target_artifact']['format'] == 'native_h5' and e['target_artifact']['path'].endswith('/autobot_sample/0.h5')
    cb_path = ORIG / bid / 'scenes' / 'index' / 'conversion_binding.json'
    cb_raw = cb_path.read_bytes()
    assert sha(cb_raw) == d['conversion_binding']['sha256']
    rows = json.loads(cb_raw)['rows']
    targets = sum(counts[(r['recording_id'], int(r['actual_anchor_timestamp_us']))] for r in rows)
    fo = next(b for b in future_doc['batches'] if b['batch_id'] == bid)
    assert (len(rows), targets, reservation(targets)) == (fo['anchors'], fo['a_targets'], fo['reservation_bytes'])
    h5 = e['target_artifact']
    return {
        'batch_id': bid, 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': len(rows), 'targets': targets,
        'task_id': 'cl63-%s-autobot-full' % bid, 'component': 'cl63_full_autobot_h5',
        'output_root': P + '/data/h5/%s-autobot-full' % bid, 'a_targets': s1['a_targets'],
        'scene_manifest': d['scene_manifest'], 'conversion_binding': d['conversion_binding'],
        'dataset_mapping': d['dataset_mapping'], 'scenario_root': d['scenario_root'], 'start_tokens': None,
        'commit_tokens': {'source': accepted['scene_receipt'], 'recordings': [r['token'] for r in d['recordings']],
                          'index': [r['token'] for r in d['index_reservations']]},
        'sample': {'h5': {'path': h5['path'], 'sha256': h5['sha256']},
                   'file_list': {'path': h5['path'].rsplit('/', 1)[0] + '/file_list.pkl', 'sha256': PREFLIGHT},
                   'compare': True, 'targets': checker['targets_actual'], 'e_receipt': accepted['autobot_receipt']},
        'local_sources': {'ACCEPTED_BATCH.json': sha_path(base / 'ACCEPTED_BATCH.json'), 'autobot.result.json': sha(e_raw),
                          'dispatch.result.json': sha(d_raw), 'conversion_binding.json': sha(cb_raw)},
    }


def dev_entry(dev_inputs):
    rec_raw = DEV_RECORD.read_bytes()
    rec = json.loads(rec_raw)
    assert rec['dev']['reservation_token'] == DEV_TOKEN and rec['dev']['ledger_state'] == 'COMMITTED'
    assert rec['dev']['successful_scenarios'] == 2915 and rec['dev']['output'] == P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1'
    out = dev_inputs['outputs']
    assert 2915 * 102 % 10 == 0
    return {
        'batch_id': 'dev-v1', 'kind': 'DEV', 'judgement': 'DEV_EGO_SUBSET', 'anchors': 2915, 'targets': 2915,
        'reservation_targets': 2915 * 102 // 10, 'reservation_basis': '2915 x 10.2 (contract §3 dev estimate)',
        'task_id': 'cl63-dev-v1-autobot-full', 'component': 'cl63_full_autobot_h5',
        'output_root': P + '/data/h5/dev-v1-autobot-full',
        'a_targets': {'path': CODE_DIR + '/inputs/dev_targets_ego.csv.gz', 'sha256': out['dev_targets_ego.csv.gz']['sha256']},
        'scene_manifest': {'path': CODE_DIR + '/inputs/dev_scene_manifest.json', 'sha256': out['dev_scene_manifest.json']['sha256']},
        'conversion_binding': None,
        'start_tokens': {'path': P + '/runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json',
                         'sha256': dev_inputs['inputs']['cbound']['sha256']},
        'dataset_mapping': {'path': P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/dataset_mapping.pkl',
                            'sha256': dev_inputs['inputs']['dataset_mapping']['sha256']},
        'scenario_root': P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1',
        'commit_tokens': {'source': None, 'recordings': [DEV_TOKEN], 'index': [],
                          'local_record': {'file': str(DEV_RECORD), 'sha256_local': sha(rec_raw)}},
        'sample': None, 'section_1_1': 'NOT_APPLICABLE',
    }


def main():
    s1 = json.loads((S1 / 'evidence/config/stage1_config.json').read_text(encoding='utf-8'))
    manifest = {r['path']: r['sha256'] for r in json.loads((S0 / 'evidence/CODE_MANIFEST.json').read_text(encoding='utf-8'))['files']}
    code_sha = {n: sha_path(S0 / 'code' / n) for n in S0_FILES}
    assert all(code_sha[n] == manifest[n] for n in S0_FILES), 'stage-0 code changed'
    code_sha['serial_driver.py'] = sha_path(ROOT / 'serial_driver.py')
    code_sha['dev_filter_confirm.py'] = sha_path(ROOT / 'dev_filter_confirm.py')
    future_doc = json.loads((S1 / 'evidence/config/FUTURE_OBLIGATIONS.json').read_text(encoding='utf-8'))
    dev_inputs = json.loads((ROOT / 'dev_inputs/DEV_INPUTS.json').read_text(encoding='utf-8'))
    counts = a_counts()
    sequence = [train_entry(n, counts, future_doc, s1) for n in range(7, 21)] + [dev_entry(dev_inputs)]
    preflight = ['$.sequence[%d].sample.file_list.sha256' % i for i in range(14)]
    cfg = {
        'schema': 'cl63-serial-config-v1', 'status': 'TEMPLATE_PREFLIGHT_BINDINGS_REQUIRED',
        'preflight_required': {'items': preflight, 'what': 'SHA-256 of each batch sample file_list.pkl, read-only, before launch'},
        'code_dir': CODE_DIR, 'code_sha256': code_sha, 'c_dir': s1['c_dir'],
        'cross_stage_ledger_sha256': s1['cross_stage_ledger_sha256'], 'endpoint': s1['endpoint'], 'project_root': P,
        'python': s1['python'], 'control_dir': P + '/runtime/task_CL63_h5_serial',
        'e_dir': s1['e_dir'], 'e_sha256': s1['e_sha256'], 'unitraj_root': s1['unitraj_root'],
        'unitraj_source_sha256': s1['unitraj_source_sha256'],
        'provenance_base_dataset': {'path': CODE_DIR + '/base_dataset_provenance.py', 'sha256': code_sha['base_dataset_provenance.py']},
        'read_config': s1['read_config'], 'tmpfs_bytes': s1['tmpfs_bytes'], 'rlimit_as_bytes': s1['rlimit_as_bytes'],
        'wall_seconds': s1['wall_seconds'], 'memory_max_bytes': s1['memory_max_bytes'],
        'checker_timeout_seconds': s1['checker_timeout_seconds'], 'devfilter_rlimit_fsize_bytes': 64 * 1024 * 1024,
        'external_inflight_bytes': 42_422_243_329,
        'external_inflight_basis': 'v0.60 raw total of isolation-ledger ACTIVE+HELD reservations, not deduplicated (stage-1 condition 1)',
        'signature_reference_batch6_sample': {'h5': s1['sample']['h5'], 'file_list': s1['sample']['file_list']},
        'dev_inputs_deploy': {'dev_scene_manifest.json': CODE_DIR + '/inputs/dev_scene_manifest.json',
                              'dev_targets_ego.csv.gz': CODE_DIR + '/inputs/dev_targets_ego.csv.gz'},
        'sources': {'stage1_config.json': sha_path(S1 / 'evidence/config/stage1_config.json'),
                    'FUTURE_OBLIGATIONS.json': sha_path(S1 / 'evidence/config/FUTURE_OBLIGATIONS.json'),
                    'CODE_MANIFEST.json': sha_path(S0 / 'evidence/CODE_MANIFEST.json'),
                    'DEV_INPUTS.json': sha_path(ROOT / 'dev_inputs/DEV_INPUTS.json')},
        'sequence': sequence,
    }
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    (HERE / 'SERIAL_CONFIG_TEMPLATE.json').write_bytes(raw)
    print('SERIAL_CONFIG_TEMPLATE.json', sha(raw))
    for e in sequence:
        print(e['batch_id'], e['anchors'], e['targets'], reservation(e.get('reservation_targets', e['targets'])),
              (e['sample'] or {}).get('targets'))


if __name__ == '__main__':
    main()
