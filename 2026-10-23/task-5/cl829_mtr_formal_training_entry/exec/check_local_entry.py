"""Local engineering checks for the generated entry and its safety-critical helpers."""

import json
import sys
from pathlib import Path

import numpy as np
import torch

import mtr_ordered_data
import mtr_runtime


def test_state_digest():
    state = {'state_dict': {'value': torch.tensor([1.0, 2.0])}, 'optimizer_states': [{'moment': torch.zeros(2)}],
             'lr_schedulers': [{'last_epoch': 1}], 'cl89_rng': {'numpy': np.ones(3, dtype=np.uint32)},
             'epoch': 1, 'global_step': 2}
    actual = mtr_runtime.component_digests(state, torch, np)
    duplicate = mtr_runtime.component_digests(state, torch, np)
    state['state_dict']['value'][1] = 3
    modified = mtr_runtime.component_digests(state, torch, np)
    return {'identical': actual == duplicate, 'reject_single_element': actual != modified}


def test_order_prefix():
    first = {'scenario_id': 'a', 'center_objects_id': '1'}
    second = {'scenario_id': 'a', 'center_objects_id': '2'}
    expected = [first, second]
    mtr_ordered_data.check_prefix(expected, expected)
    try:
        mtr_ordered_data.check_prefix([second, first], expected)
    except ValueError:
        return {'identical': True, 'reject_adjacent_swap': True}
    return {'identical': True, 'reject_adjacent_swap': False}


def main():
    bundle = Path(sys.argv[1])
    inventory = json.loads((bundle / 'entry_derivation.json').read_bytes())
    compiled = {}
    for row in inventory:
        path = bundle / row['file']
        compile(path.read_bytes(), str(path), 'exec')
        compiled[row['file']] = mtr_runtime.file_sha256(path) == row['entry_sha256']
    checks = {'compiled_and_bound': compiled, 'tensor_digest': test_state_digest(), 'ordered_prefix': test_order_prefix()}
    print(json.dumps(checks, sort_keys=True))
    return int(not all(all(group.values()) for group in checks.values()))


if __name__ == '__main__':
    raise SystemExit(main())
