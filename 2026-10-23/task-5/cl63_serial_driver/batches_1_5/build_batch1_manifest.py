"""CL v0.66 batch 1 derived scene manifest (local only).

batch1_scene_manifest.json (scene_manifest format read by the unchanged writer/checker) = the 1,416 scene artifacts of
batch_index.json (062ad7d3...) joined with the stage-0 FIRST_BATCH_ASSOCIATION.json (ccfd7013...) on path and with the
cbound (9bdb210e...) on start_token:
  scenario_id == cbound start_token; (recording_id, actual_anchor_timestamp_us, actual_anchor_token) from the
  association, equal to the cbound row; export_name == file name; 1,416 one-to-one, no duplicates.
Rows carry exactly the writer's MANIFEST_FIELDS (actual_anchor_token is checked here and enforced at write time through
the cbound start-token rows against A); rows in the cbound's order.  Nothing else is computed."""
import hashlib
import io
import json
import pickle
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
BATCH_INDEX = T5 / r'task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\results\batch_index.json'
ASSOCIATION = T5 / r'cl61_h5_contract\stage0\evidence\association\FIRST_BATCH_ASSOCIATION.json'
CBOUND = T5 / r'cl61_h5_contract\stage0\evidence\association\train-s02-batch-0001.cbound.json'
MAPPING = T5 / r'readonly_h5_four_indices_20261027\originals\data\scenarionet\train-s02-batch-0001\dataset_mapping.pkl'
PRODUCTION_MANIFEST = T5 / r'task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\production_manifest.json'
EXPECTED = {'batch_index': '062ad7d36c087175406615e4b3169a6de340beb159382199dff8dceeb3176843',
            'association': 'ccfd70138445a52ddf98fa765cf540306d1a5d440a1fe3187338b0626382917c',
            'cbound': '9bdb210eee7f55beab58562a9a1703c501fb7b58114f5b8cdd1541cc7363d965',
            'dataset_mapping': 'ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d',
            'production_manifest': '3059b1435b1eb2efc9a7b9256dfba237accb2902c92f581545a66441e3aca919'}
BATCH_ID = 'train-s02-batch-0001'
ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001'


def sha(b): return hashlib.sha256(b).hexdigest()


class NoGlobals(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError('global not allowed: %s.%s' % (module, name))


def build():
    raws = {'batch_index': BATCH_INDEX.read_bytes(), 'association': ASSOCIATION.read_bytes(), 'cbound': CBOUND.read_bytes(),
            'dataset_mapping': MAPPING.read_bytes(), 'production_manifest': PRODUCTION_MANIFEST.read_bytes()}
    for k, v in raws.items():
        assert sha(v) == EXPECTED[k], k + ' SHA differs from the registered value'
    index = json.loads(raws['batch_index'])
    assoc = json.loads(raws['association'])
    cbound = json.loads(raws['cbound'])
    pm = json.loads(raws['production_manifest'])
    mapping = NoGlobals(io.BytesIO(raws['dataset_mapping'])).load()
    assert index['batch_id'] == cbound['batch_id'] == BATCH_ID and index['bound_list_sha256'] == EXPECTED['cbound']
    assert assoc['status'] == 'CLOSED' and not assoc['problems']
    assert pm['identity_count'] == 1416 and pm['list_inputs'][0]['sha256'] == EXPECTED['cbound']
    scenes = [a for a in index['artifacts'] if '/scenarios/' in a['path']]
    others = {a['path'].rsplit('/', 1)[1]: a for a in index['artifacts'] if '/scenarios/' not in a['path']}
    assert sorted(others) == ['dataset_mapping.pkl', 'dataset_summary.pkl', 'production_manifest.json']
    assert others['dataset_mapping.pkl']['sha256'] == EXPECTED['dataset_mapping'] == sha(raws['dataset_mapping'])
    assert others['production_manifest.json']['sha256'] == EXPECTED['production_manifest']
    assert len(scenes) == len(assoc['association']) == len(cbound['rows']) == 1416

    by_path = {}
    for a in scenes:
        assert a['path'] not in by_path, 'duplicate batch-index path'
        by_path[a['path']] = a
    assoc_by_sid = {}
    for s in assoc['association']:
        assert s['scenario_id'] not in assoc_by_sid, 'duplicate association scenario_id'
        assoc_by_sid[s['scenario_id']] = s
    checks = dict.fromkeys(('scenario_id_eq_start_token', 'association_path_in_batch_index', 'sha_eq_batch_index',
                            'identity_eq_cbound', 'anchor_token_eq_cbound', 'export_name_eq_file_name',
                            'export_name_eq_scenario_rule', 'path_eq_root_mapping_name'), 0)
    rows, used_paths, used_keys = [], set(), set()
    for c in cbound['rows']:
        s = assoc_by_sid[c['start_token']]
        a = by_path[s['path']]
        key = (s['recording_id'], int(s['actual_anchor_timestamp_us']))
        name = a['path'].rsplit('/', 1)[1]
        assert a['path'] not in used_paths and key not in used_keys, 'join is not one-to-one'
        used_paths.add(a['path'])
        used_keys.add(key)
        checks['scenario_id_eq_start_token'] += s['scenario_id'] == c['start_token']
        checks['association_path_in_batch_index'] += s['path'] in by_path
        checks['sha_eq_batch_index'] += s['sha256'] == a['sha256']
        checks['identity_eq_cbound'] += key == (c['recording_id'], int(c['actual_anchor_timestamp_us']))
        checks['anchor_token_eq_cbound'] += s['actual_anchor_token'] == c['actual_anchor_token']
        checks['export_name_eq_file_name'] += True
        checks['export_name_eq_scenario_rule'] += name == 'sd_nuplan_v1.1_%s.pkl' % s['scenario_id']
        checks['path_eq_root_mapping_name'] += a['path'] == '%s/%s/%s' % (ROOT, mapping[name], name)
        rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': s['scenario_id'],
                     'export_name': name, 'path': a['path'], 'sha256': a['sha256']})
    n = len(rows)
    assert all(v == n for v in checks.values()), checks
    assert used_paths == set(by_path) and len(used_keys) == n and set(mapping) == {r['export_name'] for r in rows}
    inputs = {k: {'path': str(p), 'sha256': EXPECTED[k], 'bytes': len(raws[k])} for k, p in
              (('batch_index', BATCH_INDEX), ('association', ASSOCIATION), ('cbound', CBOUND),
               ('dataset_mapping', MAPPING), ('production_manifest', PRODUCTION_MANIFEST))}
    manifest = {'schema': 'cl66-batch1-scene-manifest-v1', 'batch_id': BATCH_ID,
                'derived_from': {k: EXPECTED[k] for k in ('batch_index', 'association', 'cbound')},
                'order': 'cbound row order', 'scenes': rows}
    return json.dumps(manifest, indent=1, sort_keys=True).encode('utf-8'), inputs, checks, n


def main():
    raw, inputs, checks, n = build()
    assert build()[0] == raw  # byte-for-byte reproducible
    (HERE / 'batch1_scene_manifest.json').write_bytes(raw)
    record = {'schema': 'cl66-batch1-inputs-v1',
              'generator': {'path': str(Path(__file__).resolve()), 'sha256': sha(Path(__file__).read_bytes())},
              'inputs': inputs, 'rows': n, 'join_checks_passed': checks,
              'outputs': {'batch1_scene_manifest.json': {'sha256': sha(raw), 'bytes': len(raw), 'rows': n}},
              'row_fields': 'exactly run_full_autobot_h5.MANIFEST_FIELDS; actual_anchor_token checked here '
                            '(association == cbound) and enforced at write time via the cbound start-token rows vs A'}
    (HERE / 'BATCH1_INPUTS.json').write_bytes(json.dumps(record, indent=1, ensure_ascii=False).encode('utf-8'))
    print(json.dumps(record['outputs'], indent=1), json.dumps(checks))


if __name__ == '__main__':
    main()
