"""CL63 dev derived inputs (local only; reviewer decision of 2026-10-27).

dev_scene_manifest.json (scene_manifest format read by the unchanged writer/checker) = DEV_ALLOWLIST.json
(9a2237f8...) joined with the dev cbound (7ac982fa...) and task_B/outputs/dev_anchors.csv (fbd23945...):
  scenario_id == cbound start_token; (recording_id, actual_anchor_timestamp_us) equal to dev_anchors;
  one-to-one, no duplicate; export_name == file name.  Rows in the cbound's locked order.
dev_targets_ego.csv.gz (A format, only the columns the unchanged writer/checker read plus copied identity columns):
  one row per anchor, eligible_vehicle_track_ids_json = [metadata.sdc_id of that scene], count = 1;
  model_timestamps_sha256 = cbound expected_timestamps_sha256 (SUBSTITUTE SOURCE, see DEV_INPUTS.json:
  task A's code needs the nuPlan DB lidar_pc timestamps, which are not local; never compared by the
  checker on the start_token path, only copied into full_sample.json).
Nothing else is computed; cache_key / cache_namespace_sha256 are not read by the writer or checker and are omitted."""
import csv
import gzip
import hashlib
import io
import json
import pickle
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
ALLOWLIST = T5 / r'cl61_h5_contract\stage0\evidence\dev_allowlist\DEV_ALLOWLIST.json'
CBOUND = T5 / r'readonly_h5_inputs_and_filelock_20261026\originals\runtime\task_D_dev_conversion_2026-10-23_v1\lists\dev2915.cbound.json'
DEV_ANCHORS = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_B\outputs\dev_anchors.csv')
MAPPING = T5 / r'readonly_h5_four_indices_20261027\originals\data\scenarionet\task_D_dev_anchors_2026-10-23_v1\dataset_mapping.pkl'
EXPECTED = {'allowlist': '9a2237f8c40574bc5b64897b10c8a2a3ef9ab8bac0ba511e8d73632148d12cb2',
            'cbound': '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d',
            'dev_anchors': 'fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890',
            'dataset_mapping': '6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048'}
BATCH_ID = 'dev-v1'
ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1'
TARGET_FIELDS = ['vehicle_day', 'recording_id', 'anchor_id', 'nominal_grid_timestamp_us', 'actual_anchor_timestamp_us',
                 'actual_anchor_token', 'member_path', 'eligible_vehicle_target_count', 'eligible_vehicle_track_ids_json',
                 'model_timestamps_sha256']


def sha(b): return hashlib.sha256(b).hexdigest()


class NoGlobals(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError('global not allowed: %s.%s' % (module, name))


def deterministic_gzip_csv(fields, rows):
    raw = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as gz:
        text = io.TextIOWrapper(gz, encoding='utf-8', newline='')
        writer = csv.DictWriter(text, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        text.flush()
        text.detach()
    return raw.getvalue()


def build():
    raws = {'allowlist': ALLOWLIST.read_bytes(), 'cbound': CBOUND.read_bytes(), 'dev_anchors': DEV_ANCHORS.read_bytes(),
            'dataset_mapping': MAPPING.read_bytes()}
    for k, v in raws.items():
        assert sha(v) == EXPECTED[k], k + ' SHA differs from the registered value'
    allow = json.loads(raws['allowlist'])
    cbound = json.loads(raws['cbound'])
    anchors = list(csv.DictReader(io.StringIO(raws['dev_anchors'].decode('utf-8'))))
    mapping = NoGlobals(io.BytesIO(raws['dataset_mapping'])).load()
    assert allow['root'] == ROOT and len(allow['rows']) == len(cbound['rows']) == len(anchors) == 2915

    by_sid = {}
    for r in allow['rows']:
        assert r['scenario_id'] not in by_sid, 'duplicate allow-list scenario_id'
        by_sid[r['scenario_id']] = r
    by_key = {}
    for a in anchors:
        key = (a['recording_id'], int(a['actual_anchor_timestamp_us']))
        assert key not in by_key, 'duplicate dev_anchors identity'
        by_key[key] = a
    checks = dict.fromkeys(('scenario_id_eq_start_token', 'identity_eq_dev_anchors', 'export_name_eq_file_name',
                            'export_name_eq_scenario_rule', 'path_name_eq_export_name', 'path_eq_root_mapping_name',
                            'start_token_eq_dev_anchors', 'anchor_token_eq_dev_anchors',
                            'timestamps_sha_eq_dev_anchors_sampled_81', 'sdc_id_present'), 0)
    scenes, targets, used_sid, used_key = [], [], set(), set()
    for c in cbound['rows']:
        key = (c['recording_id'], int(c['actual_anchor_timestamp_us']))
        al, an = by_sid[c['start_token']], by_key[key]
        assert c['start_token'] not in used_sid and key not in used_key, 'join is not one-to-one'
        used_sid.add(c['start_token'])
        used_key.add(key)
        checks['scenario_id_eq_start_token'] += al['scenario_id'] == c['start_token']
        checks['identity_eq_dev_anchors'] += (an['recording_id'], int(an['actual_anchor_timestamp_us'])) == key
        checks['export_name_eq_file_name'] += al['file'] == Path(al['path']).name
        checks['export_name_eq_scenario_rule'] += al['file'] == 'sd_nuplan_v1.1_%s.pkl' % al['scenario_id']
        checks['path_name_eq_export_name'] += al['path'].rsplit('/', 1)[1] == al['file']
        checks['path_eq_root_mapping_name'] += al['path'] == '%s/%s/%s' % (ROOT, mapping[al['file']], al['file'])
        checks['start_token_eq_dev_anchors'] += an['start_token'] == c['start_token']
        checks['anchor_token_eq_dev_anchors'] += an['canonical_actual_anchor_token'] == c['actual_anchor_token']
        checks['timestamps_sha_eq_dev_anchors_sampled_81'] += an['sampled_81_timestamps_sha256'] == c['expected_timestamps_sha256']
        sdc = al['reference_only']['sdc_id']
        checks['sdc_id_present'] += isinstance(sdc, str) and bool(sdc)
        scenes.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': al['scenario_id'],
                       'export_name': al['file'], 'path': al['path'], 'sha256': al['sha256']})
        targets.append({'vehicle_day': an['vehicle_day'], 'recording_id': key[0], 'anchor_id': an['anchor_id'],
                        'nominal_grid_timestamp_us': an['nominal_grid_timestamp_us'],
                        'actual_anchor_timestamp_us': key[1], 'actual_anchor_token': c['actual_anchor_token'],
                        'member_path': an['canonical_member_path'], 'eligible_vehicle_target_count': 1,
                        'eligible_vehicle_track_ids_json': json.dumps([sdc], separators=(',', ':')),
                        'model_timestamps_sha256': c['expected_timestamps_sha256']})
    n = len(scenes)
    assert all(v == n for v in checks.values()), checks
    assert used_sid == set(by_sid) and used_key == set(by_key) and set(mapping) == {s['export_name'] for s in scenes}

    inputs = {k: {'path': str(p), 'sha256': EXPECTED[k], 'bytes': len(raws[k])} for k, p in
              (('allowlist', ALLOWLIST), ('cbound', CBOUND), ('dev_anchors', DEV_ANCHORS), ('dataset_mapping', MAPPING))}
    manifest = {'schema': 'cl63-dev-scene-manifest-v1', 'batch_id': BATCH_ID,
                'derived_from': {k: v['sha256'] for k, v in inputs.items() if k != 'dataset_mapping'},
                'order': 'dev cbound locked order (ALL_IN_LOCKED_ORDER)', 'scenes': scenes}
    manifest_raw = json.dumps(manifest, indent=1, sort_keys=True).encode('utf-8')
    targets_raw = deterministic_gzip_csv(TARGET_FIELDS, targets)
    return manifest_raw, targets_raw, inputs, checks, n


def main():
    manifest_raw, targets_raw, inputs, checks, n = build()
    again = build()  # byte-for-byte reproducible
    assert again[0] == manifest_raw and again[1] == targets_raw
    (HERE / 'dev_scene_manifest.json').write_bytes(manifest_raw)
    (HERE / 'dev_targets_ego.csv.gz').write_bytes(targets_raw)
    record = {
        'schema': 'cl63-dev-inputs-v1', 'generator': {'path': str(Path(__file__).resolve()), 'sha256': sha(Path(__file__).read_bytes())},
        'inputs': inputs, 'rows': n, 'join_checks_passed': checks,
        'outputs': {'dev_scene_manifest.json': {'sha256': sha(manifest_raw), 'bytes': len(manifest_raw), 'rows': n},
                    'dev_targets_ego.csv.gz': {'sha256': sha(targets_raw), 'bytes': len(targets_raw), 'rows': n,
                                               'columns': TARGET_FIELDS}},
        'model_timestamps_sha256': {
            'source': 'SUBSTITUTE: dev cbound expected_timestamps_sha256 (not recomputed from the DB)',
            'basis': ['equals task_B dev_anchors sampled_81_timestamps_sha256 for %d/%d rows' % (checks['timestamps_sha_eq_dev_anchors_sampled_81'], n),
                      'task_B rule: sha256(canonical JSON of [timestamp_us for r in rows[idx-40:idx+121][::2]]), '
                      'same slice and serialization as task A scan_training_candidates_v1_0_1.enumerate_recording',
                      'train batches 6-20: C cbound expected_timestamps_sha256 == A model_timestamps_sha256 for 53283/53283 rows'],
            'why_not_task_A_code': 'task A computes it from nuPlan DB lidar_pc timestamps (MergedPointCloud), not available locally',
            'used_by': 'copied into full_sample.json only; corrected_target_gate compares it only on the conversion_binding path, which dev does not use'},
        'omitted_A_columns': {'cache_key, cache_namespace_sha256': 'not read by run_full_autobot_h5.full_sample, '
                              'frozen_sample_expectations.build_expectations or corrected_target_gate'},
        'eligible_vehicle_track_ids_json': 'reviewer definition: [metadata.sdc_id of the scene], count 1 '
                                           '(sdc_id from the stage-0 read-only pass, DEV_ALLOWLIST reference_only)',
    }
    (HERE / 'DEV_INPUTS.json').write_bytes(json.dumps(record, indent=1, ensure_ascii=False).encode('utf-8'))
    print(json.dumps(record['outputs'], indent=1))


if __name__ == '__main__':
    main()
