"""CL v0.73 §3.1 local read-only count.  Reads Task A's frozen outputs (never writes them) and writes one JSON here.
For the 69,149 anchors of train_anchors_stride_02s_cap500.csv.gz: is 'ego' in the A target list; if not, the ego
row of target_exclusions_2s.csv.gz (A stores moving_distance_m only for excluded tracks).  Counts the band
[1.8, 2.2] m where a value exists.  Batch 8's 3,617 anchors (C conversion_binding) are counted separately."""
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

A = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final')
BINDING8 = Path(r'D:\Codex\2026-10-23\task-5\readonly_h5_inputs_and_filelock_20261026\originals\runtime'
                r'\task_D_batch6_recovery_v0_5_attempt1\train-s02-batch-0008\scenes\index\conversion_binding.json')
EXPECT = {'train_anchors_stride_02s_cap500.csv.gz': '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3',
          'target_exclusions_2s.csv.gz': 'c68bc38adb8e844ee04bb832f89be732d2ce6dc0a5406f6b3ff5e36824748efe',
          'eligibility_cache_2s.csv.gz': '1e9633eabed49845488e8869474bd33ed528039715a57bb2166affc7d455c2f1'}
BINDING8_SHA = '8210ade23c5d018e32ec98461d1d22ad57d4f552db6f0a179b6e34447bd14e8f'
ANCHOR = ('2021.05.26.17.38.48_veh-47', 1622065746000411)
LO, HI = 1.8, 2.2


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()


def rows(path):
    with gzip.open(path, 'rt', encoding='utf-8', newline='') as f:
        yield from csv.DictReader(f)


def band(values):
    return {'n_with_value': len(values),
            'in_band_1_8_to_2_2': sum(LO <= v <= HI for v in values),
            'in_1_8_to_lt_2_0': sum(LO <= v < 2.0 for v in values),
            'in_2_0_to_2_2': sum(2.0 <= v <= HI for v in values),
            'lt_1_8': sum(v < LO for v in values), 'gt_2_2': sum(v > HI for v in values)}


def main():
    hashes = {n: sha(A / n) for n in EXPECT}
    assert hashes == EXPECT, hashes
    assert sha(BINDING8) == BINDING8_SHA
    listed = {}
    for r in rows(A / 'train_anchors_stride_02s_cap500.csv.gz'):
        listed[(r['recording_id'], int(r['actual_anchor_timestamp_us']))] = 'ego' in json.loads(r['eligible_vehicle_track_ids_json'])
    assert len(listed) == 69149
    ego_rows = {}
    for r in rows(A / 'target_exclusions_2s.csv.gz'):
        if r['track_id'] == 'ego':
            key = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
            if key in listed:
                assert key not in ego_rows
                ego_rows[key] = {'reasons': json.loads(r['all_reasons_json']), 'moving_distance_m': r['moving_distance_m'],
                                 'valid_length': int(r['valid_length']), 'track_length': int(r['track_length']),
                                 'anchor_valid': int(r['anchor_valid'])}
    b8 = json.loads(BINDING8.read_text(encoding='utf-8'))['rows']
    b8_keys = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in b8]
    assert len(b8_keys) == 3617 and all(k in listed for k in b8_keys)

    def summarize(keys):
        keys = list(keys)
        inc = [k for k in keys if listed[k]]
        exc = [k for k in keys if not listed[k]]
        missing = [k for k in exc if k not in ego_rows]
        both = [k for k in inc if k in ego_rows]
        vals = [float(ego_rows[k]['moving_distance_m']) for k in exc if k in ego_rows]
        reasons = {}
        for k in exc:
            if k in ego_rows:
                r = json.dumps(ego_rows[k]['reasons'])
                reasons[r] = reasons.get(r, 0) + 1
        return {'anchors': len(keys), 'ego_in_A_targets': len(inc), 'ego_not_in_A_targets': len(exc),
                'ego_not_in_A_without_exclusion_row': len(missing), 'ego_in_A_but_has_exclusion_row': len(both),
                'excluded_ego_reason_counts': reasons, 'excluded_ego_moving_distance': band(vals),
                'excluded_ego_min_max': [min(vals), max(vals)] if vals else None}
    out = {'schema': 'cl73-ego-exposure-v1', 'inputs_sha256': {**hashes, 'batch8_conversion_binding.json': BINDING8_SHA},
           'band_m': [LO, HI], 'train_69149': summarize(listed), 'batch8_3617': summarize(b8_keys),
           'anchor': {'key': list(ANCHOR), 'ego_in_A_targets': listed[ANCHOR], 'exclusion_row': ego_rows.get(ANCHOR)},
           'note': 'A stores moving_distance_m only for excluded tracks; included egos have no stored value'}
    text = json.dumps(out, indent=1, sort_keys=True)
    (Path(__file__).resolve().parent / 'ego_exposure_count.json').write_text(text + '\n', encoding='utf-8')
    print(text)


if __name__ == '__main__':
    sys.exit(main())
