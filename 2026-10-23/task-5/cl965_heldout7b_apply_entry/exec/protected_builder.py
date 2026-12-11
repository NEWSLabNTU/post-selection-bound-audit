"""Protected-process qualification for the CL965 synthetic builder rehearsal."""

import hashlib
import importlib.util
import json
import sys
from pathlib import Path


ELIGIBILITY_SHA = '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'


def serialize_key(recording, anchor_us, track):
    if not isinstance(recording, str) or not recording or type(anchor_us) is not int or not isinstance(track, str) or not track:
        raise ValueError('invalid recording, timestamp or track')
    return json.dumps([recording, anchor_us, track], ensure_ascii=False, separators=(',', ':'))


def enumerate_anchors(recordings, grid):
    """Derive expected keys from recording clocks and SDC identity, independently of writer rows."""
    tick = grid['frame_interval_us']
    left, right = grid['history_frames_before_anchor'], grid['scoring_frames']
    cadence = grid['anchor_cadence_us']
    anchors = []
    for rec in recordings:
        timestamps = rec['timestamps_us']
        if not timestamps or any(b - a != tick for a, b in zip(timestamps, timestamps[1:])):
            raise ValueError('synthetic recording frame grid')
        for i in range(left, len(timestamps) - right):
            if (timestamps[i] - rec['anchor_origin_us']) % cadence == 0:
                anchors.append((serialize_key(rec['recording_id'], timestamps[i], rec['track_id']),
                                rec, i, timestamps[i-left:i+right+1]))
    return anchors


def compare_coverage(expected, observed):
    expected_set = set(expected)
    observed_set = set(observed)
    return {'expected_duplicates': len(expected) - len(expected_set),
            'observed_duplicates': len(observed) - len(observed_set),
            'missing': sorted(expected_set - observed_set, key=str.encode),
            'unexpected': sorted(observed_set - expected_set, key=str.encode)}


def project(recordings, grid, writer_rows, eligibility):
    if (grid['frame_interval_us'], grid['history_frames_before_anchor'], grid['scoring_frames']) != (
        eligibility.WINDOW_CONFIG['model_observation_interval_us'],
        eligibility.WINDOW_CONFIG['ego_eval_anchor_index'], eligibility.WINDOW_CONFIG['ego_eval_future_frames'],
    ) or grid['anchor_cadence_us'] <= 0 or grid['anchor_cadence_us'] % grid['frame_interval_us']:
        raise ValueError('unbound synthetic grid')
    anchors = enumerate_anchors(recordings, grid)
    observed = [serialize_key(row['recording_id'], row['anchor_timestamp_us'], row['track_id']) for row in writer_rows]
    coverage = compare_coverage([anchor[0] for anchor in anchors], observed)
    if any(coverage.values()):
        raise ValueError('bidirectional coverage mismatch')
    rows = dict(zip(observed, writer_rows))
    qualified = []
    partial = 0
    for key, recording, index, timestamps in anchors:
        track = recording['track_id']
        valid = recording['valid']
        if len(valid) != len(recording['timestamps_us']) or any(bit not in (0, 1) for bit in valid):
            raise ValueError('invalid eligibility mask')
        left, right = grid['history_frames_before_anchor'], grid['scoring_frames']
        scene = {'metadata': {'sdc_id': track}, 'tracks': {track: {
            'type': recording['track_type'], 'state': {'valid': valid[index-left:index+right+1]},
        }}}
        entry = eligibility.ego_evaluation_eligibility(scene, timestamps)
        bits = entry['future_scoring_mask']
        original = rows[key]['scoring_mask']
        if len(bits) != 30 or len(original) != 30 or any(bit not in (0, 1) for bit in original) or bits != original:
            raise ValueError('scoring mask mismatch')
        ok = entry['eligible'] and all(bits)
        partial += bool(entry['eligible'] and not all(bits))
        qualified.append({'key': key, 'qualified': ok})
    return {'rows': sorted(qualified, key=lambda row: row['key'].encode('utf-8')),
            'coverage': {'expected': len(anchors), 'observed': len(writer_rows), 'partial_excluded': partial,
                         'qualified': sum(row['qualified'] for row in qualified)}}


def run(binding_path, bound_sha, destination):
    raw = binding_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != bound_sha:
        raise ValueError('protected binding digest')
    binding = json.loads(raw)
    if binding['mode'] != 'synthetic':
        raise ValueError('CL965 builder rehearsal requires synthetic fixtures')

    def bound(name):
        entry = binding[name]
        path = Path(entry['path'])
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            raise ValueError(f'protected source digest {name}')
        return path

    implementation = Path(__file__)
    for name in ('enumerator', 'key_serializer', 'coverage_comparator'):
        if bound(name).resolve() != implementation.resolve():
            raise ValueError(f'protected component mismatch {name}')
    eligibility_path = bound('eligibility')
    if binding['eligibility']['sha256'] != ELIGIBILITY_SHA:
        raise ValueError('registered eligibility digest')
    spec = importlib.util.spec_from_file_location('bound_eligibility', eligibility_path)
    eligibility = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = eligibility
    spec.loader.exec_module(eligibility)
    result = project(json.loads(bound('recordings').read_bytes()), json.loads(bound('grid').read_bytes()),
                     json.loads(bound('writer_rows').read_bytes()), eligibility)
    output = {'source': 'synthetic', 'binding_sha256': bound_sha, **result}
    with destination.open('x', encoding='utf-8') as handle:
        json.dump(output, handle, ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(2)
    run(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
