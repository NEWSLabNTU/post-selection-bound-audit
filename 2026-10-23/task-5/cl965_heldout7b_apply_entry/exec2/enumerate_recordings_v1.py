"""Reproduce the bound Task B anchor rule on explicit recording/shard inputs.

The dev CSV, cbound, converted scenes and H5 are outside this entry's interface.
The bound producer's source checks run in memory. Outputs contain only identities.
"""

import hashlib
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from anchor_keys_v1 import key

VERSION = 'cl965-db-anchor-enumeration-v1'


def checked(path, expected):
    observed = hashlib.sha256(path.read_bytes()).hexdigest()
    if observed != expected:
        raise ValueError('source digest differs from the grid binding')


def producer_module(path):
    spec = importlib.util.spec_from_file_location('bound_task_b', path)
    producer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(producer)
    return producer


def enumerate_batch(dbroot, recordings, grid, producer):
    if (producer.STRIDE_US, producer.MAX_MAP_DELTA_US, producer.NATIVE_INTERVAL_US, producer.CAP) != (
        grid['stride_us'], grid['inclusive_tolerance_us'], grid['native_interval_us'], grid['cap_per_recording'],
    ):
        raise ValueError('producer constants differ from the bound grid')
    paths = []
    for members in recordings.values():
        for member in members:
            path = PurePosixPath(member)
            if path.suffix != '.db' or path.is_absolute() or '..' in path.parts or dbroot not in (dbroot / path).resolve().parents:
                raise ValueError('a recording source must be an in-root DB shard')
            paths.append(member)
    if len(set(paths)) != len(paths) or not paths:
        raise ValueError('duplicate or empty recording members')

    result = []
    for recording in sorted(recordings, key=str.encode):
        shards = [producer.load_shard(dbroot, {'member_path': name}) for name in sorted(recordings[recording], key=str.encode)]
        timestamps = sorted({ts for shard in shards for ts in shard['timestamps']})
        stride = grid['stride_us']
        rows = {}
        if not timestamps:
            continue
        for nominal in range((timestamps[0] + stride - 1) // stride * stride, timestamps[-1] + 1, stride):
            actual = producer.nearest(timestamps, nominal)
            if abs(actual - nominal) > grid['inclusive_tolerance_us']:
                continue
            joint = []
            for shard in shards:
                for i in shard['by_timestamp'].get(actual, ()):
                    occurrence = producer.inspect_occurrence(shard, i)
                    if occurrence['source_minus2_plus6'] and occurrence['ego_minus2_plus3_valid']:
                        joint.append(occurrence)
            if not joint:
                continue
            checks = ('source_native_window_sha256', 'ego_minus2_plus3_sha256', 'sampled_81_timestamps_sha256')
            if len({tuple(row[name] for name in checks) for row in joint}) != 1:
                raise ValueError('overlapping source shards disagree')
            canonical = min(joint, key=lambda row: tuple(row[name].encode('utf-8') for name in (
                'member_path', 'source_scene_token', 'actual_anchor_token',
            )))
            rows[actual] = {'key': key(recording, actual, grid['converted_sdc_identity']),
                            'start_token': canonical['start_token'], 'start_timestamp_us': canonical['start_timestamp_us']}
        ordered = [rows[ts] for ts in sorted(rows)]
        result.extend(ordered[i] for i in producer.cap_indices(len(ordered)))
    return result


def main(dbroot, manifest, grid_path, source, config, output):
    grid = json.loads(grid_path.read_bytes())
    checked(source, grid['task_b_source_sha256'])
    checked(config, grid['task_b_config_sha256'])
    bindings = json.loads(config.read_bytes())
    if (bindings['grid']['stride_us'], bindings['grid']['inclusive_tolerance_us'], bindings['cap_per_recording']) != (
        grid['stride_us'], grid['inclusive_tolerance_us'], grid['cap_per_recording'],
    ):
        raise ValueError('grid differs from the Task B config')
    recordings = json.loads(manifest.read_bytes())
    producer = producer_module(source)
    rows = enumerate_batch(dbroot.resolve(), recordings, grid, producer)
    done = datetime.now(timezone.utc).isoformat(timespec='seconds')
    with output.open('x', encoding='utf-8') as handle:
        json.dump({'version': VERSION, 'anchors': rows, 'db_read_complete_utc': done}, handle, sort_keys=True)
    projection = json.dumps([[r['key'], r['start_token'], r['start_timestamp_us']] for r in rows],
                            ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    print(json.dumps({'recordings': len(recordings), 'shards': sum(map(len, recordings.values())),
                      'keys': len(rows), 'identity_sha256': hashlib.sha256(projection).hexdigest(),
                      'db_read_complete_utc': done}, sort_keys=True))


if __name__ == '__main__':
    main(*(Path(value) for value in sys.argv[1:]))
