"""CL965 synthetic producer, matching, donor and prelabel acceptance properties."""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

from actions import Batch, donor_map, matching, quintiles
from handoff import digest
from prejoin import validate_m2, windows_for


ENTRY = Path(__file__).resolve().parent


def save(path, obj):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(obj, handle, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return {'path': str(path), 'sha256': digest(path.read_bytes())}


def producer(root, eligibility):
    result = []
    model_step = 100_000
    grid = {'frame_interval_us': model_step, 'history_frames_before_anchor': 20, 'scoring_frames': 30,
            'anchor_cadence_us': 2 * model_step}
    recordings, emitted = [], []
    for r in range(2):
        rid = f'synthetic_recording_{r}'
        begin = r * 9_000_000
        times = [begin + i * model_step for i in range(53)]
        valid = [1] * 53
        if r == 1:
            valid[-1] = 0
        recordings.append({'recording_id': rid, 'timestamps_us': times, 'track_id': 'ego', 'track_type': 'VEHICLE',
                           'anchor_origin_us': begin, 'valid': valid})
        # Intentionally explicit surrogate writer rows, independent of enumerate_anchors().
        emitted.extend([{'recording_id': rid, 'anchor_timestamp_us': begin + 2_000_000, 'track_id': 'ego',
                         'scoring_mask': [1] * 30},
                        {'recording_id': rid, 'anchor_timestamp_us': begin + 2_200_000, 'track_id': 'ego',
                         'scoring_mask': [1] * 29 + [1 - r]}])
    source = ENTRY / 'protected_builder.py'
    source_binding = {'path': str(source), 'sha256': digest(source.read_bytes())}
    binding = {'mode': 'synthetic', 'enumerator': source_binding, 'key_serializer': source_binding,
               'coverage_comparator': source_binding, 'grid': save(root / 'grid.json', grid),
               'recordings': save(root / 'recordings.json', recordings),
               'eligibility': {'path': str(eligibility), 'sha256': digest(eligibility.read_bytes())}}
    for name, writer_rows, want in [('pass', emitted, 0), ('unexpected', emitted + [{**emitted[0], 'track_id': 'extra'}], 1),
                                    ('missing', emitted[1:], 1)]:
        binding['writer_rows'] = save(root / f'writer_{name}.json', writer_rows)
        sidecar = save(root / f'binding_{name}.json', binding)
        receipt = root / f'producer_{name}.json'
        attempt = subprocess.run([sys.executable, '-B', str(source), sidecar['path'], sidecar['sha256'], str(receipt)],
                                 capture_output=True, text=True)
        result.append({'case': name, 'observed_status': attempt.returncode, 'expected_status': want,
                       'stderr': attempt.stderr.splitlines()[-1:]})
        if attempt.returncode != want or (want == 1 and 'bidirectional coverage mismatch' not in attempt.stderr):
            raise ValueError(result)
        if name == 'pass':
            observed = json.loads(receipt.read_bytes())
            expected = {'expected': 4, 'observed': 4, 'partial_excluded': 1, 'qualified': 3}
            result[-1].update(observed_projection=observed['coverage'], expected_projection=expected)
            if observed['coverage'] != expected or any(set(row) != {'key', 'qualified'} for row in observed['rows']):
                raise ValueError(result)
    return result


def matching_fixture():
    keys = ('a', 'z', 'é', 'β', 'ж')
    batch = Batch(keys, ('r1', 'r1', 'r1', 'r2', 'r2'), ('d1', 'd1', 'd1', 'd2', 'd2'), ('c',) * 5,
                  ('v',) * 5, ('date1',) * 3 + ('date2',) * 2, np.ones(5), np.array([1, 26, 27, 52, 53]))
    acted = np.array([False, False, True, False, True])
    scores = np.array([np.nan, 7, 7, np.nan, 9])
    pools = matching(batch, scores, np.ones(5, dtype=bool), acted)
    same_by_day = matching(Batch(keys, batch.day, batch.day, batch.city, batch.vehicle, batch.date, batch.speed, batch.excess),
                           scores, np.ones(5, dtype=bool), acted)
    observed = [pools['system']['selected'].tolist(), pools['recordings']['r1']['selected'].tolist(),
                pools['recordings']['r2']['selected'].tolist(), same_by_day['recordings']['d1']['selected'].tolist(),
                same_by_day['recordings']['d2']['selected'].tolist(), quintiles(scores, batch.excess)['quintile'].tolist()]
    expected = [[4, 1], [1], [4], [1], [4], [-1, 1, 1, -1, 5]]
    if observed != expected:
        raise ValueError({'observed': observed, 'expected': expected})
    return batch, {'observed': observed, 'expected': expected, 'reversed_tie_rejected': [4, 2] != expected[0],
                   'nonfinite_candidate_rejected': 0 not in pools['pool'] and 3 not in pools['pool']}


def verify_local(root, eligibility, frozen, displacement_root):
    sys.path[:0] = [str(frozen / 'frozen/cl259'), str(displacement_root)]
    import cl259_core as core
    from displacement import Windows
    from prelabel import _weight_check

    coverage = producer(root, eligibility)
    batch, matching_result = matching_fixture()
    field = np.ones((5, 30, 2))
    field[2, 0, 0] = np.nan
    mapping, mapping_sha, _ = donor_map(core.first_donor, batch, np.ones(5, dtype=int), field)
    expected = [3, 3, 3, 1, 1]
    if mapping.tolist() != expected:
        raise ValueError({'observed': mapping.tolist(), 'expected': expected})
    same_day = mapping.copy()
    same_day[1] = 0
    if not any(batch.day[i] == batch.day[j] for i, j in enumerate(same_day)):
        raise ValueError('same-day donor mutation survived')
    windows = windows_for(batch, Windows)
    observed = windows.alpha.tolist()
    expected_weights = [1/6] * 3 + [1/4] * 2
    candidate = Windows(windows.keys, np.full(5, 1/5), windows.recording, windows.day, windows.city, windows.vehicle, windows.date)
    if observed != expected_weights or not _weight_check(windows)['passed'] or _weight_check(candidate)['passed']:
        raise ValueError('three-level weights or negative case')
    validate_m2({'M2': {'mapping': mapping, 'map_sha256': mapping_sha}})
    try:
        validate_m2({'M2': {'mapping': mapping}})
    except KeyError:
        mutation = 'REFUSED'
    else:
        raise ValueError('missing M2 digest was accepted')
    return {'P4': {'observed': mapping.tolist(), 'expected': expected, 'same_day_mutation': 'REFUSED'},
            'P5': matching_result, 'P6': {'observed': observed, 'expected': expected_weights, 'flat_case': 'REFUSED'},
            'P7': coverage, 'P8_M2_digest_mutation': mutation}


if __name__ == '__main__':
    print(json.dumps(verify_local(*(Path(value).resolve() for value in sys.argv[1:])), ensure_ascii=False, sort_keys=True))
