"""Derived input for §3.3 class I (contract revision v0.74): one row per 2-second-list anchor whose ego is not an A
target, with the ego's row of Task A's target_exclusions_2s.csv.gz (all_reasons_json and moving_distance_m, copied
as stored).  Read-only on the frozen Task A outputs (SHA-checked); deterministic output (sorted rows, sorted keys)."""
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

A = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final')
LIST = ('train_anchors_stride_02s_cap500.csv.gz', '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3')
EXCL = ('target_exclusions_2s.csv.gz', 'c68bc38adb8e844ee04bb832f89be732d2ce6dc0a5406f6b3ff5e36824748efe')
OUT = Path(__file__).resolve().parent / 'a_ego_exclusions.json'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    for name, digest in (LIST, EXCL):
        assert sha(A / name) == digest, name
    ego_out = set()
    with gzip.open(A / LIST[0], 'rt', encoding='utf-8', newline='') as f:
        n = 0
        for r in csv.DictReader(f):
            n += 1
            if 'ego' not in json.loads(r['eligible_vehicle_track_ids_json']):
                ego_out.add((r['recording_id'], int(r['actual_anchor_timestamp_us'])))
    assert n == 69149
    rows = {}
    with gzip.open(A / EXCL[0], 'rt', encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['track_id'] != 'ego':
                continue
            key = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
            if key in ego_out:
                assert key not in rows, key
                rows[key] = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                             'all_reasons': json.loads(r['all_reasons_json']), 'moving_distance_m': r['moving_distance_m']}
    assert set(rows) == ego_out, (len(rows), len(ego_out))
    doc = {'schema': 'cl75-a-ego-exclusions-v1', 'source': {'a_list': {'name': LIST[0], 'sha256': LIST[1]},
                                                           'target_exclusions': {'name': EXCL[0], 'sha256': EXCL[1]}},
           'anchors_in_list': n, 'rows': [rows[k] for k in sorted(rows)]}
    raw = json.dumps(doc, sort_keys=True, separators=(',', ':')).encode('utf-8')
    OUT.write_bytes(raw)
    print(json.dumps({'rows': len(rows), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
                      'reason_sets': sorted({json.dumps(r['all_reasons']) for r in rows.values()})}, indent=1))


if __name__ == '__main__':
    sys.exit(main())
