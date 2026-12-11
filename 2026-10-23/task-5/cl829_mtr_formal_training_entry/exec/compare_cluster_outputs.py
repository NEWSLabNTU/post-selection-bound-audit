"""Compare two independently produced training anchor files element by element."""

import argparse
import json
import pickle
from pathlib import Path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first', type=Path)
    parser.add_argument('second', type=Path)
    args = parser.parse_args()
    with args.first.open('rb') as stream:
        first = pickle.load(stream)
    with args.second.open('rb') as stream:
        second = pickle.load(stream)
    if set(first) != {'VEHICLE'} or set(second) != {'VEHICLE'}:
        raise ValueError('Expected exactly the vehicle class configured for these training datasets')
    a, b = first['VEHICLE'], second['VEHICLE']
    result = a.shape == b.shape == (64, 2) and a.dtype == b.dtype and a.tobytes() == b.tobytes()
    print(json.dumps({'class': 'VEHICLE', 'shape': list(a.shape), 'dtype': str(a.dtype),
                      'bitwise_equal': result, 'expected': True}, sort_keys=True))
    return int(not result)


if __name__ == '__main__':
    raise SystemExit(main())
