"""Check the two CL965 negative cases against saved rehearsal evidence."""

import json
import re
import sys
from pathlib import Path


RECEIPT_FIELDS = {'R2_START_UTC', 'R2_END_UTC', 'R2_RC', 'R2_PASS'}


def receipt_only(lines):
    pairs = [line.split(maxsplit=1) for line in lines]
    if (len(pairs) != len(RECEIPT_FIELDS) or any(len(pair) != 2 for pair in pairs)
            or {pair[0] for pair in pairs} != RECEIPT_FIELDS):
        return False
    data = dict(pairs)
    return (all(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', data[name])
                for name in ('R2_START_UTC', 'R2_END_UTC'))
            and (data['R2_PASS'], data['R2_RC']) in (('1', '0'), ('0', '2'), ('0', '3')))


def p6(path):
    lines = path.read_text(encoding='utf-8').splitlines()
    if not receipt_only(lines) or receipt_only(lines + ['member_count 2']):
        raise ValueError('prelabel public output boundary')
    return {'observed_fields': sorted(line.split(maxsplit=1)[0] for line in lines),
            'expected_fields': sorted(RECEIPT_FIELDS), 'public_member_count': 'REFUSED'}


def p2(root):
    import numpy as np
    from handoff import load

    acceptable, differences = 0, 0
    receipts = json.loads((root / 'input/receipts.json').read_bytes())
    for system, receipt in receipts.items():
        handoff, _, _ = load((root / f'input/handoff_{system}.bin').read_bytes(), receipt['handoff_sha256'])
        with np.load(root / 'private' / 'one_recording_per_day' / f'system_{system}.npz', allow_pickle=False) as package:
            actions = json.loads(package['metadata'].tobytes())['actions']
            for name, field in (('N6', 'n6.tau'), ('S', 's.tau')):
                record = actions[name]
                scores = package[record['score']['array']]
                actual = package[record['acted']['array']]
                valid = np.isfinite(scores)
                expected = valid & (scores > handoff[field][0])
                if not np.array_equal(expected, actual):
                    raise ValueError('saved rehearsal gate differs from bound threshold')
                acceptable += 1
                if valid.any():
                    mutant = valid & (scores > np.quantile(scores[valid], .5, method='linear'))
                    differences += not np.array_equal(expected, mutant)
    if not differences:
        raise ValueError('the synthetic gate mutation failed to distinguish the implementations')
    return {'frozen_gate_cases_matching': acceptable, 'expected_frozen_gate_cases': 2 * len(receipts),
            'median_gate_mutation': 'REFUSED'}


if __name__ == '__main__':
    operation = {'p2': p2, 'p6': p6}[sys.argv[1]]
    print(json.dumps(operation(Path(sys.argv[2])), sort_keys=True))
