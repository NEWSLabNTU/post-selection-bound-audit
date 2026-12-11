"""Serialize only D's already-registered four anchors; no selection or conversion."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path

SOURCE_SHA = '0d5ae773555cb97b2939fcc0bdb65bc98979e0203e2cb6f623a26c390b69b096'
A_SHA = '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
CONFIG_SHA = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
ROOT = Path(__file__).resolve().parents[1]

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for data in iter(lambda: f.read(1 << 20), b''):
            h.update(data)
    return h.hexdigest()

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, sort_keys=True, indent=2, ensure_ascii=False)
        handle.write('\n')
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path)}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--a-list', type=Path, required=True)
    args = parser.parse_args()
    if sha(args.source) != SOURCE_SHA or sha(args.a_list) != A_SHA:
        raise ValueError('registered source/A hash mismatch')
    batches = json.loads(args.source.read_text(encoding='utf-8'))
    keys = {(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for b in batches for r in b['anchors']}
    matched = {}
    with gzip.open(args.a_list, 'rt', encoding='utf-8-sig', newline='') as handle:
        for row in csv.DictReader(handle):
            key = (row['recording_id'], int(row['actual_anchor_timestamp_us']))
            if key in keys:
                if key in matched:
                    raise ValueError('duplicate registered identity in A')
                matched[key] = row
    if len(matched) != 4 or len(keys) != 4:
        raise ValueError('registered four anchors absent or duplicated')
    registry = {'schema': 'task-e-registered-tiny-bindings-v1', 'source_sha256': SOURCE_SHA,
                'a_sha256': A_SHA, 'read_config_sha256': CONFIG_SHA, 'batches': []}
    for item in batches:
        bid = item['test_batch_id']
        rows, triples, identities = [], [], []
        for original in item['anchors']:
            row = dict(original)
            key = (row['recording_id'], int(row['actual_anchor_timestamp_us']))
            a = matched[key]
            targets = json.loads(a['eligible_vehicle_track_ids_json'])
            if (json.loads(row['eligible_vehicle_track_ids_json']) != targets
                or row['actual_anchor_token'] != a['actual_anchor_token']
                or int(row['expected_target_count']) != int(a['eligible_vehicle_target_count'])):
                raise ValueError('tiny original differs from A')
            row['model_timestamps_sha256'] = a['model_timestamps_sha256']
            rows.append(row)
            identities.append(list(key))
            triples.extend([key[0], key[1], str(t)] for t in targets)
        if len(triples) != item['expected_targets_per_model']:
            raise ValueError('tiny target count mismatch')
        directory = ROOT / 'config/registered_tiny' / bid
        sample = write(directory / 'sample.json', {'batch_id': bid, 'a_sha256': A_SHA,
                       'registered_tiny_source_sha256': SOURCE_SHA, 'anchors': rows})
        ids = write(directory / 'identities.json', identities)
        table = write(directory / 'autobot_expected.json', {
            'model': 'autobot', 'batch_id': bid, 'a_sha256': A_SHA,
            'sample_sha256': sample['sha256'], 'read_config_sha256': CONFIG_SHA,
            'expected_target_count': len(triples), 'expected_training_triplets': sorted(triples),
            'expected_ego_training_targets': sum(t[2] == 'ego' for t in triples),
            'expected_scene_sdc_mappings': len(rows)})
        registry['batches'].append({'batch_id': bid, 'sample': sample, 'identities': ids,
                                   'models': {'autobot': table}, 'targets': len(triples),
                                   'request_identity_sha256': item['request_identity_sha256']})
    result = write(ROOT / 'config/registered_tiny/REGISTRY.json', registry)
    print(json.dumps(result, sort_keys=True))

if __name__ == '__main__':
    main()
