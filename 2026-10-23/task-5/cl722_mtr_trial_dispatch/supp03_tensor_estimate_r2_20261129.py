"""Derive numeric tensor sizes and reconcile the existing training key counts."""

import hashlib
import json
import math
import re
from pathlib import Path


T5 = Path(__file__).resolve().parent.parent
SHAPES = 'cl131_post_seed2_tools/phase_b/ssh_log/3103_10.4.42.243/stdout.txt'
MTR_CONFIG = 'cl680_cl678_mtr_pilot_build_exec/code/mtr_read_config.json'
BUILD = 'cl680_cl678_mtr_pilot_build_exec/fetched_r2/a/out/build_receipt.json'
PILOT = 'cl680_cl678_mtr_pilot_build_exec/fetched_r2/a/checks_r2/p1_stdout.txt'
WOMD_REPORT = 'cl211_womd_train_repilot/REPORT_CL211.md'
WOMD_DESIGN = 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md'
NUPLAN_BUILD = 'cl447_wayformer_train_h5_build/REPORT_CL447_FINAL20_20261123_1255.md'
MANIFEST142 = 'cl447_wayformer_train_h5_build/remote/ssh142_log/0162_10.2.15.142/stdout.txt'
MANIFEST241 = 'cl250_womd_eval_ledger_forward/phase_b/ssh_log/0151_10.4.42.241/stdout.txt'


def read(relative):
    raw = (T5 / relative).read_bytes()
    print('TENSOR_SOURCE', relative, hashlib.sha256(raw).hexdigest())
    return raw.decode('utf-8').replace('\r\n', '\n')


def table(past, future, objects, polylines, points):
    # Agent channels are 6 kinematic, 5 role/type, past+1 time, 2 heading, 2 velocity and 2 acceleration.
    return {
        'obj_trajs': ((objects, past, past + 18), 'float32'),
        'obj_trajs_mask': ((objects, past), 'bool'),
        'obj_trajs_pos': ((objects, past, 3), 'float32'),
        'obj_trajs_last_pos': ((objects, 3), 'float32'),
        'obj_trajs_future_state': ((objects, future, 4), 'float32'),
        'obj_trajs_future_mask': ((objects, future), 'bool'),
        'center_gt_trajs': ((future, 4), 'float32'),
        'center_gt_trajs_mask': ((future,), 'float32'),
        'center_gt_trajs_src': ((past + future, 10), 'float32'),
        'center_gt_final_valid_idx': ((), 'float32'),
        'center_objects_world': ((10,), 'float32'),
        'center_objects_type': ((), 'int64'),
        'track_index_to_predict': ((), 'int64'),
        'trajectory_type': ((), 'int64'),
        'kalman_difficulty': ((3,), 'float64'),
        'map_center': ((3,), 'float32'),
        'map_polylines': ((polylines, points, 29), 'float32'),
        'map_polylines_mask': ((polylines, points), 'bool'),
        'map_polylines_center': ((polylines, 3), 'float32'),
    }


TYPE_WIDTH = {'float32': 4, 'int64': 8, 'float64': 8, 'bool': 1}


def field_bytes(layout):
    return {field: math.prod(shape) * TYPE_WIDTH[dtype] for field, (shape, dtype) in layout.items() if field != 'center_objects_type'}


def tagged(text, field):
    return json.loads(re.search(r'^' + field + r' (\{.+\})$', text, re.M)[1])


def main():
    shape_source = read(SHAPES)
    fields, totals = (tagged(shape_source, key) for key in ('FIELDS', 'MAX_TENSOR_BYTES_PER_RECORD'))
    cfg = json.loads(read(MTR_CONFIG))
    dimensions = tuple(cfg[key] for key in ('past_len', 'future_len', 'max_num_agents'))
    points = cfg['max_points_per_lane']
    top = table(*dimensions, cfg['max_num_roads'], points)
    for name, (shape, dtype) in top.items():
        variants = fields[name]
        if [list(shape), dtype] not in variants or len({math.prod(s) * TYPE_WIDTH[t] for s, t in variants}) != 1:
            raise ValueError(f'Field differs from measured nuPlan metadata: {name}: {variants}')
    excluded = {key: value for key, value in fields.items() if key not in top}
    assert all(dtype.startswith('bytes') for entries in excluded.values() for _, dtype in entries)
    print('NUMERIC_EXCLUDED_FIELDS', sorted((*excluded, 'center_objects_type')))
    for polylines in (768, 256):
        size = field_bytes(table(*dimensions, polylines, points))
        actual = sum(size.values())
        assert actual == totals[str(polylines)]
        print('NUPLAN_TENSOR_VALIDATION', json.dumps({'polylines': polylines, 'derived_bytes': actual,
              'observed_bytes': totals[str(polylines)], 'field_bytes': size}, sort_keys=True))

    womd_text = read(WOMD_DESIGN)
    history, future = map(int, re.search(r'历史 (\d+) 帧、未来 (\d+) 帧', womd_text).groups())
    assert cfg['past_len'] == history and cfg['future_len'] == future
    print('WOMD_STORAGE_SETTINGS', json.dumps({'history': history, 'future': future,
          'target_plus_non_target_slots': cfg['max_num_agents'], 'points': points, 'polyline_candidates': [768, 256]}))

    mtr_manifest = tagged(read(MANIFEST142), 'CL722_MTR_BATCH_0001_MANIFEST')
    evidence = json.loads(read(BUILD))
    assert mtr_manifest['count'] == evidence['records'] and mtr_manifest['sha256'] == evidence['file_list_sha256']
    print('NUPLAN_EXISTING_H5_BYTES', evidence['h5_bytes'])
    p1 = read(PILOT)
    assert f"mtr={mtr_manifest['count']} wf={mtr_manifest['count']}" in p1 and 'only_mtr=0 only_wf=0' in p1
    read_nuplan = read(NUPLAN_BUILD)
    full = int(re.search(r'^TOTAL records +([0-9,]+) expected', read_nuplan, re.M)[1].replace(',', ''))
    anchors = int(re.search(r'^TOTAL A targets +([0-9,]+) expected', read_nuplan, re.M)[1].replace(',', ''))
    print('NUPLAN_COUNT_SCOPES', json.dumps({'mtr_batch_0001': mtr_manifest['count'],
          'full_wayformer_autobot_build_records': full, 'registered_pre_build_targets': anchors}))

    read_womd = read(WOMD_REPORT)
    cached = int(re.search(r'转换失败 0，样本 ([0-9,]+)', read_womd)[1].replace(',', ''))
    manifest = tagged(read(MANIFEST241), 'CL722_WOMD_IDENTITY_MANIFEST')
    assert cached == manifest['rows'] and manifest['sha256'] == manifest['expected']
    base_sha = re.search(r'冻结 base_dataset\.py SHA：([0-9a-f]{64})', read_womd)[1]
    paired = evidence['imported_sources']['unitraj.datasets.base_dataset']
    assert paired['sha256'] == base_sha
    print('WOMD_CACHED_COUNT', json.dumps({'cached_rows': cached, 'manifest_rows': manifest['rows'],
          'same_base_dataset_sha256': base_sha, 'manifest_sha256': manifest['sha256']}))
    for polylines in (768, 256):
        derived = sum(field_bytes(table(history, future, cfg['max_num_agents'], polylines, points)).values())
        print('TRAINING_NUMERIC_BUDGET', json.dumps({'polylines': polylines, 'bytes_per_row': derived,
              'womd_cached_count_bytes': derived * cached, 'nuplan_mtr_batch_0001_bytes': derived * mtr_manifest['count'],
              'nuplan_comparator_full_build_bytes': derived * full}, sort_keys=True))
    print('CL722_NUMERIC_BUDGETS_PASS')


if __name__ == '__main__':
    main()
