"""Verify Phase C Step 0 against the sent gate and the fetched Phase B evidence."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE = HERE / 'GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md'
CLAIMS = HERE / 'CLAIMS_GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2_2.txt'
FETCHED = HERE / 'records/phase_b_20261129/fetched'
GATE_SHA = '461bfe24a05f2922d3ca9024bce4e2c9f11b392efeaf704346d76e05ce1a515e'


def main():
    gate_bytes = GATE.read_bytes()
    digest = hashlib.sha256(gate_bytes).hexdigest()
    claims = CLAIMS.read_text(encoding='utf-8').splitlines()
    print('GATE_SHA', 'observed=' + digest, 'expected=' + GATE_SHA)
    print('CLAIMS_LAST', claims[-1], 'expected=RESULT: PASS')
    assert digest == GATE_SHA and claims[-1] == 'RESULT: PASS'
    assert claims[1] == 'draft sha256 after fill: ' + digest
    gate = gate_bytes.decode('utf-8')
    for logical, label, regex in (
        ('R2', 'trial_r2r5', r'peak need measured near ([0-9.]+) GiB'),
        ('R3', 'trial_r3r5', r'\(([0-9.]+) GiB allocated\)'),
    ):
        result = json.loads((FETCHED / label / 'trial_result.json').read_bytes())
        reported = float(re.search(regex, gate)[1])
        size = result['peak_allocated_bytes']
        actual = size / 2**30
        print(f'{logical}_PEAK_BYTES {size} | raw={size / 2**20:.4f} MiB = {actual:.4f} GiB'
              f' | gate={reported:.1f} GiB | rounds_to_gate={round(actual, 1) == reported}')

    previous = json.loads((FETCHED / 'trial_r3r5/r7_wayformer_timing.json').read_bytes())
    following = json.loads((FETCHED / 'trial_r4/r7_wayformer_timing.json').read_bytes())
    previous_count = previous['during']['steps']
    next_count = following['during']['steps']
    gap = previous_count
    old = next_count - gap
    print(f'R7_MINIMUM_WAIT_COUNTEREXAMPLE previous_window={previous_count} steps'
          f' | gap_at_prescribed_minimum={gap} steps | next_window={next_count} steps'
          f' | next_preceding_rows_at_or_before_previous_end={old}')
    assert old > 0
    print('CL722_PHASE_C_STEP0_CONTRADICTIONS_RECORDED')


if __name__ == '__main__':
    main()
