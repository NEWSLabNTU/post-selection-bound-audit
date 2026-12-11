"""Specified negative controls for the independent source and two-sided coverage."""

import json
from pathlib import Path
from types import SimpleNamespace

import coverage_v1 as coverage
from enumerate_recordings_v1 import enumerate_batch


def main():
    grid = {'stride_us': 15, 'inclusive_tolerance_us': 25, 'native_interval_us': 50, 'cap_per_recording': 20}
    producer = SimpleNamespace(STRIDE_US=15, MAX_MAP_DELTA_US=25, NATIVE_INTERVAL_US=50, CAP=20)
    try:
        enumerate_batch(Path.cwd(), {'synthetic': ['data.h5']}, grid, producer)
    except ValueError as exc:
        if str(exc) != 'a recording source must be an in-root DB shard':
            raise
        p1 = 'REFUSED'
    else:
        raise AssertionError('H5 path passed the DB interface')
    comparisons = []
    for expected, observed, want in [(['x', 'y'], ['y', 'x'], (0, 0, 0, 0)),
                                     (['x'], ['x', 'y'], (0, 1, 0, 0)),
                                     (['x', 'y'], ['x'], (1, 0, 0, 0)),
                                     (['x', 'x'], ['x'], (0, 0, 1, 0)),
                                     (['x'], ['x', 'x'], (0, 0, 0, 1))]:
        result = coverage.compare(expected, observed)
        seen = tuple(result[k] for k in ('missing', 'unexpected', 'expected_duplicates', 'observed_duplicates'))
        if seen != want or coverage.complete(result) != (not any(want)):
            raise AssertionError('coverage contract')
        comparisons.append({'expected': want, 'observed': seen})
    print(json.dumps({'P1_H5': p1, 'P2': comparisons}))


if __name__ == '__main__':
    main()
