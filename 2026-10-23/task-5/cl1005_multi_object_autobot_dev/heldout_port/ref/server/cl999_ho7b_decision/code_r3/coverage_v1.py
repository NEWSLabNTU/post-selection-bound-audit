"""Independent multiset coverage check and development positive control."""

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

from anchor_keys_v1 import key

VERSION = 'cl965-coverage-v1'


def compare(expected, observed):
    a, b = Counter(expected), Counter(observed)
    return {'expected_rows': sum(a.values()), 'observed_rows': sum(b.values()),
            'expected_duplicates': sum(v - 1 for v in a.values()),
            'observed_duplicates': sum(v - 1 for v in b.values()),
            'missing': len(a.keys() - b.keys()), 'unexpected': len(b.keys() - a.keys())}


def complete(counts):
    return not any(counts[k] for k in ('expected_duplicates', 'observed_duplicates', 'missing', 'unexpected'))


def cbound_control(path, expected_sha, selection, enumerated, track):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha:
        raise ValueError('dev positive-control digest mismatch')
    chosen = set(selection)
    expected = [key(row['recording_id'], row['actual_anchor_timestamp_us'], track)
                for row in json.loads(raw)['rows'] if row['recording_id'] in chosen]
    observed = [row['key'] for row in enumerated]
    counts = compare(expected, observed)
    counts['ordered_equal'] = expected == observed
    counts['recordings'] = len(chosen)
    return counts


if __name__ == '__main__':
    cbound, digest, manifest, result, grid = sys.argv[1:]
    config = json.loads(Path(grid).read_bytes())
    inputs = json.loads(Path(manifest).read_bytes())
    rows = json.loads(Path(result).read_bytes())['anchors']
    counts = cbound_control(Path(cbound), digest, inputs, rows, config['converted_sdc_identity'])
    print(json.dumps(counts, sort_keys=True))
    raise SystemExit(0 if complete(counts) and counts['ordered_equal'] else 1)
