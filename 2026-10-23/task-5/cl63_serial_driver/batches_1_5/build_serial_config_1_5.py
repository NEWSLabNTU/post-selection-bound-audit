"""CL v0.66: SERIAL_CONFIG_TEMPLATE_1_5.json -- order 7..20, dev, 2..5, 1 (local only).

Batches 7-20 and dev: the CL63 builder's train_entry / dev_entry, unchanged.
Batches 2-5: the read-only retrieved copies (task_D_recovery_readonly_bindings_v0_1) of each batch's ACCEPTED_BATCH.json,
E receipt (autobot.result.json), dispatch.result.json, scene_manifest.json and conversion_binding.json, every copy checked
against the SHA that ACCEPTED_BATCH.json / dispatch.result.json binds; recording/index tokens cross-checked with the CL v0.51
REBINDING_REGISTRY.json; A targets recomputed from the conversion binding and A 355221cd.  The sample file_list.pkl SHA is
not in any local record -> PREFLIGHT_REQUIRED (the driver refuses until finalize_config binds it).
Batch 1: no sample-gate H5 (section_1_1_not_applicable), scene manifest = batch1_scene_manifest.json, start tokens =
the cbound, commit token = the one scenes reservation 3d00322a... (8 recordings + batch index, no separate index token),
checked COMMITTED with its recorded task_id / stage / output_root."""
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / 'config'))
import build_serial_config as B  # noqa: E402  (CL63 builder: constants, train_entry, dev_entry, a_counts)

NEWSLAB = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
RET = NEWSLAB / r'task_D_recovery_readonly_bindings_v0_1\retrieved\runtime'
REGISTRY = NEWSLAB / r'task_CL_v0_51_recovery_prep\REBINDING_REGISTRY.json'
REGISTRY_SHA = '6c361059de4d3da138b5c733d6bcacc9695a2dfa81d9ff1edb4f963d192cb778'
B1_RECORDS = {'scenes.reserve.json': B.T5 / r'task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\results\scenes.reserve.json',
              'MORNING_READBACK.json': B.T5 / r'task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\MORNING_READBACK.json',
              'FIRST_BATCH_PLAN.json': RET / r'task_D_train_s02_batch_0001_v0_7_attempt2\package\config\FIRST_BATCH_PLAN.json'}
B1_TOKEN = '3d00322a14e8425dafb207b91c030547'
P = B.P


def sha(b): return hashlib.sha256(b).hexdigest()


def entry_2_5(n, counts, registry, s1):
    bid = 'train-s02-batch-%04d' % n
    base = RET / 'task_D_train_s02_continuation_v0_27' / bid
    accepted = json.loads((base / 'ACCEPTED_BATCH.json').read_text(encoding='utf-8'))
    assert accepted['status'] == 'PASS' and accepted['batch_id'] == bid
    e_raw, d_raw = (base / 'autobot.result.json').read_bytes(), (base / 'dispatch.result.json').read_bytes()
    assert sha(e_raw) == accepted['autobot_receipt']['sha256'] and sha(d_raw) == accepted['scene_receipt']['sha256']
    e, d = json.loads(e_raw), json.loads(d_raw)
    assert e['status'] == 'PASS' and d['status'] == 'PASS' and e['batch_id'] == d['batch_id'] == bid
    assert d['scene_manifest'] == accepted['manifest']
    sm_raw = (base / 'scenes/index/scene_manifest.json').read_bytes()
    cb_raw = (base / 'scenes/index/conversion_binding.json').read_bytes()
    assert sha(sm_raw) == accepted['manifest']['sha256'] and sha(cb_raw) == d['conversion_binding']['sha256']
    checker = e['native_e_receipt']['checker']
    table = checker['identity_count_table']
    assert checker['status'] == 'PASS' and checker['targets_actual'] == len(table) and all(r['actual'] == r['expected'] == 1 for r in table)
    h5 = e['target_artifact']
    assert h5['format'] == 'native_h5' and h5['path'].endswith('/autobot_sample/0.h5')
    rows = json.loads(cb_raw)['rows']
    assert len(json.loads(sm_raw)['scenes']) == len(rows)
    targets = sum(counts[(r['recording_id'], int(r['actual_anchor_timestamp_us']))] for r in rows)
    rec_tokens, idx_tokens = [r['token'] for r in d['recordings']], [r['token'] for r in d['index_reservations']]
    reg = [x for x in registry['entries'] if x['batch_id'] == bid]
    reg_index = next(x for x in registry['batch_indexes'] if x['batch_id'] == bid)
    assert sorted(x['token'] for x in reg) == sorted(rec_tokens), 'recording tokens differ from REBINDING_REGISTRY'
    assert reg_index['state'] == ['COMMITTED'] and reg_index['root'] == d['scenario_root']
    assert len(idx_tokens) == 1 and d['index_reservations'][0]['output_root'] == d['scenario_root']
    return {
        'batch_id': bid, 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': len(rows), 'targets': targets,
        'task_id': 'cl63-%s-autobot-full' % bid, 'component': 'cl63_full_autobot_h5',
        'output_root': P + '/data/h5/%s-autobot-full' % bid, 'a_targets': s1['a_targets'],
        'scene_manifest': d['scene_manifest'], 'conversion_binding': d['conversion_binding'],
        'dataset_mapping': d['dataset_mapping'], 'scenario_root': d['scenario_root'], 'start_tokens': None,
        'commit_tokens': {'source': accepted['scene_receipt'], 'recordings': rec_tokens, 'index': idx_tokens},
        'sample': {'h5': {'path': h5['path'], 'sha256': h5['sha256']},
                   'file_list': {'path': h5['path'].rsplit('/', 1)[0] + '/file_list.pkl', 'sha256': B.PREFLIGHT},
                   'compare': True, 'targets': checker['targets_actual'], 'e_receipt': accepted['autobot_receipt']},
        'note': 'first recording of the batch has the CL v0.51 category-2 .runtime 8,192 B tree difference; '
                'the allow-list is the scene SHA (writer checks every scene file), no whole-tree check',
        'local_sources': {'ACCEPTED_BATCH.json': sha((base / 'ACCEPTED_BATCH.json').read_bytes()), 'autobot.result.json': sha(e_raw),
                          'dispatch.result.json': sha(d_raw), 'scene_manifest.json': sha(sm_raw), 'conversion_binding.json': sha(cb_raw),
                          'REBINDING_REGISTRY.json': REGISTRY_SHA},
        'e_sample_commit_bytes': e['native_e_receipt']['commit']['committed_bytes'],
    }


def entry_1(counts, s1, b1_inputs):
    raws = {k: p.read_bytes() for k, p in B1_RECORDS.items()}
    reserve, readback = json.loads(raws['scenes.reserve.json']), json.loads(raws['MORNING_READBACK.json'])
    plan = json.loads(raws['FIRST_BATCH_PLAN.json'])
    out_root = P + '/data/scenarionet/train-s02-batch-0001'
    assert reserve['token'] == readback['batch']['scene_reservation_token'] == B1_TOKEN
    assert reserve['stage'] == 'scenes' and reserve['task_id'] == 'task-d-train-s02-batch-0001'
    assert readback['batch']['scene_state'] == 'COMMITTED' and readback['batch']['actual_converted_scenarios'] == 1416
    assert plan['scope']['output_root'] == out_root and plan['scope']['recordings'] == 8 and plan['scope']['anchors'] == 1416
    manifest = json.loads((HERE / 'batch1_scene_manifest.json').read_bytes())
    targets = sum(counts[(r['recording_id'], r['actual_anchor_timestamp_us'])] for r in manifest['scenes'])
    assert targets == plan['scope']['eligible_targets'] == readback['batch']['expected_eligible_targets'] == 15772
    return {
        'batch_id': 'train-s02-batch-0001', 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': 1416, 'targets': targets,
        'task_id': 'cl63-train-s02-batch-0001-autobot-full', 'component': 'cl63_full_autobot_h5',
        'output_root': P + '/data/h5/train-s02-batch-0001-autobot-full', 'a_targets': s1['a_targets'],
        'scene_manifest': {'path': B.CODE_DIR + '/inputs/batch1_scene_manifest.json',
                           'sha256': b1_inputs['outputs']['batch1_scene_manifest.json']['sha256']},
        'conversion_binding': None,
        'start_tokens': {'path': P + '/runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/train-s02-batch-0001.cbound.json',
                         'sha256': b1_inputs['inputs']['cbound']['sha256']},
        'dataset_mapping': {'path': out_root + '/dataset_mapping.pkl', 'sha256': b1_inputs['inputs']['dataset_mapping']['sha256']},
        'scenario_root': out_root,
        'commit_tokens': {'source': None, 'recordings': [B1_TOKEN], 'index': [],
                          'structure': 'one scenes reservation covers the 8 recordings and the batch index; no separate index token',
                          'expected_ledger': {B1_TOKEN: {'task_id': 'task-d-train-s02-batch-0001', 'stage': 'scenes',
                                                         'output_root': out_root}},
                          'local_record': {k: {'file': str(p), 'sha256_local': sha(raws[k])} for k, p in B1_RECORDS.items()}},
        'sample': None, 'section_1_1': 'NOT_APPLICABLE',
        'note': 'old 1 GiB HELD 973eb53b (output root .../train-s02-batch-0001-autobot-sample-gate, absent) is not a sample H5',
    }


def main():
    s1 = json.loads((B.S1 / 'evidence/config/stage1_config.json').read_text(encoding='utf-8'))
    manifest = {r['path']: r['sha256'] for r in json.loads((B.S0 / 'evidence/CODE_MANIFEST.json').read_text(encoding='utf-8'))['files']}
    code_sha = {n: B.sha_path(B.S0 / 'code' / n) for n in B.S0_FILES}
    assert all(code_sha[n] == manifest[n] for n in B.S0_FILES), 'stage-0 code changed'
    code_sha['serial_driver.py'] = B.sha_path(ROOT / 'serial_driver.py')
    code_sha['dev_filter_confirm.py'] = B.sha_path(ROOT / 'dev_filter_confirm.py')
    future_doc = json.loads((B.S1 / 'evidence/config/FUTURE_OBLIGATIONS.json').read_text(encoding='utf-8'))
    dev_inputs = json.loads((ROOT / 'dev_inputs/DEV_INPUTS.json').read_text(encoding='utf-8'))
    b1_inputs = json.loads((HERE / 'BATCH1_INPUTS.json').read_text(encoding='utf-8'))
    reg_raw = REGISTRY.read_bytes()
    assert sha(reg_raw) == REGISTRY_SHA
    registry = json.loads(reg_raw)
    counts = B.a_counts()
    sequence = ([B.train_entry(n, counts, future_doc, s1) for n in range(7, 21)] + [B.dev_entry(dev_inputs)]
                + [entry_2_5(n, counts, registry, s1) for n in range(2, 6)] + [entry_1(counts, s1, b1_inputs)])
    preflight = ['$.sequence[%d].sample.file_list.sha256' % i for i, e in enumerate(sequence) if e['sample']]
    cfg = {
        'schema': 'cl63-serial-config-v1', 'status': 'TEMPLATE_PREFLIGHT_BINDINGS_REQUIRED', 'revision': 'CL v0.66 (7-20, dev, 2-5, 1)',
        'preflight_required': {'items': preflight, 'what': 'SHA-256 of each batch sample file_list.pkl, read-only, before launch'},
        'section_1_1_not_applicable': ['train-s02-batch-0001'],
        'code_dir': B.CODE_DIR, 'code_sha256': code_sha, 'c_dir': s1['c_dir'],
        'cross_stage_ledger_sha256': s1['cross_stage_ledger_sha256'], 'endpoint': s1['endpoint'], 'project_root': P,
        'python': s1['python'], 'control_dir': P + '/runtime/task_CL63_h5_serial',
        'e_dir': s1['e_dir'], 'e_sha256': s1['e_sha256'], 'unitraj_root': s1['unitraj_root'],
        'unitraj_source_sha256': s1['unitraj_source_sha256'],
        'provenance_base_dataset': {'path': B.CODE_DIR + '/base_dataset_provenance.py', 'sha256': code_sha['base_dataset_provenance.py']},
        'read_config': s1['read_config'], 'tmpfs_bytes': s1['tmpfs_bytes'], 'rlimit_as_bytes': s1['rlimit_as_bytes'],
        'wall_seconds': s1['wall_seconds'], 'memory_max_bytes': s1['memory_max_bytes'],
        'checker_timeout_seconds': s1['checker_timeout_seconds'], 'devfilter_rlimit_fsize_bytes': 64 * 1024 * 1024,
        'external_inflight_bytes': 42_422_243_329,
        'external_inflight_basis': 'v0.60 raw total of isolation-ledger ACTIVE+HELD reservations, not deduplicated (stage-1 condition 1)',
        'signature_reference_batch6_sample': {'h5': s1['sample']['h5'], 'file_list': s1['sample']['file_list']},
        'inputs_deploy': {'dev_scene_manifest.json': B.CODE_DIR + '/inputs/dev_scene_manifest.json',
                          'dev_targets_ego.csv.gz': B.CODE_DIR + '/inputs/dev_targets_ego.csv.gz',
                          'batch1_scene_manifest.json': B.CODE_DIR + '/inputs/batch1_scene_manifest.json'},
        'sources': {'stage1_config.json': B.sha_path(B.S1 / 'evidence/config/stage1_config.json'),
                    'FUTURE_OBLIGATIONS.json': B.sha_path(B.S1 / 'evidence/config/FUTURE_OBLIGATIONS.json'),
                    'CODE_MANIFEST.json': B.sha_path(B.S0 / 'evidence/CODE_MANIFEST.json'),
                    'DEV_INPUTS.json': B.sha_path(ROOT / 'dev_inputs/DEV_INPUTS.json'),
                    'BATCH1_INPUTS.json': B.sha_path(HERE / 'BATCH1_INPUTS.json'),
                    'REBINDING_REGISTRY.json': REGISTRY_SHA},
        'sequence': sequence,
    }
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    (HERE / 'SERIAL_CONFIG_TEMPLATE_1_5.json').write_bytes(raw)
    print('SERIAL_CONFIG_TEMPLATE_1_5.json', sha(raw), 'preflight items', len(preflight))
    res = [B.reservation(e.get('reservation_targets', e['targets'])) for e in sequence]
    for i, e in enumerate(sequence):
        print(e['batch_id'], e['anchors'], e['targets'], res[i], sum(res[i + 1:]), (e['sample'] or {}).get('targets'),
              len(e['commit_tokens']['recordings']), len(e['commit_tokens']['index']))


if __name__ == '__main__':
    main()
