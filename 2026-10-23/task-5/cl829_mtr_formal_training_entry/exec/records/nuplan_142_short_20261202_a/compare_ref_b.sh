set -eu
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a
cat > compare_ref_b.py <<'PY'
"""Compare saved CL829 short-run evidence component by component."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
import torch

from mtr_runtime import component_digests


def read_lines(path):
    with path.open(encoding='utf-8') as stream:
        return [json.loads(line) for line in stream if line.strip()]


def last_checkpoint(root, epoch):
    complete = [row for row in read_lines(root / 'RUN_LINEAGE.jsonl')
                if row['kind'] == 'checkpoint_complete' and row['epoch'] == epoch]
    if len(complete) != 1:
        raise ValueError(f'Expected one complete checkpoint for epoch {epoch} in {root}')
    path = Path(complete[0]['checkpoint_path'])
    if not path.is_relative_to(root) or path.resolve(strict=True) != path:
        raise ValueError('Completed checkpoint path leaves its acceptance run')
    return torch.load(path, map_location='cpu', weights_only=False)


def ordered_log(root, name, first_epoch):
    logs = list((root / 'runs').glob('*/' + name))
    if len(logs) != 1:
        raise ValueError(f'Expected exactly one log {name} in {root}')
    return [row for row in read_lines(logs[0]) if row['epoch'] >= first_epoch]


def file_ids(root, name):
    candidates = list((root / 'runs').glob('*/' + name))
    if len(candidates) != 1:
        raise ValueError(f'Expected one {name} in {root}')
    return candidates[0]


def prefixed_state(state):
    return component_digests({'state_dict': state, 'optimizer_states': [], 'lr_schedulers': [],
                              'cl89_rng': {}, 'epoch': 0, 'global_step': 0}, torch, np)


def first_different(left, right):
    if len(left) != len(right):
        return {'left_rows': len(left), 'right_rows': len(right)}
    for number, (a, b) in enumerate(zip(left, right), 1):
        if a != b:
            return {'row': number, 'epoch': a['epoch'], 'batch_idx': a.get('batch_idx'), 'global_step': a.get('global_step')}
    return None


def state_distance(before, after, parameter_names):
    if before.keys() != after.keys():
        raise ValueError('State dict keys differ')
    total = reference = 0.0
    if not parameter_names or len(parameter_names) != len(set(parameter_names)) or not set(parameter_names) <= before.keys():
        raise ValueError('The saved model parameter-name inventory is missing or inconsistent')
    for name in parameter_names:
        a, b = before[name], after[name]
        if a.shape != b.shape or a.dtype != b.dtype:
            raise ValueError(f'State dict field differs in shape or type: {name}')
        delta = a.double() - b.double()
        total += float(delta.square().sum())
        reference += float(a.double().square().sum())
    return {'parameter_l2': math.sqrt(total), 'parameter_tensors': len(parameter_names),
            'relative_to_first_parameter_l2': math.sqrt(total / reference) if reference else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('comparison', choices=('identical', 'resume', 'native-description'))
    parser.add_argument('left', type=Path)
    parser.add_argument('right', type=Path)
    parser.add_argument('--epoch', type=int, required=True)
    parser.add_argument('--resume-start-epoch', type=int, default=2)
    parser.add_argument('--parameter-names', type=Path)
    args = parser.parse_args()
    start = args.resume_start_epoch if args.comparison == 'resume' else 1
    left, right = args.left.resolve(strict=True), args.right.resolve(strict=True)
    first, second = [ordered_log(root, 'step_log_rank0.jsonl', start) for root in (left, right)]
    divergence = first_different(first, second)
    checkpoints = [last_checkpoint(root, args.epoch) for root in (left, right)]
    initial = None
    if args.comparison != 'resume':
        initial_a, initial_b = [torch.load(file_ids(root, 'initial_model_state.pt'), map_location='cpu', weights_only=True)
                                for root in (left, right)]
        initial = prefixed_state(initial_a) == prefixed_state(initial_b)
    report = {'mode': args.comparison, 'comparison_epoch': args.epoch, 'step_counts': [len(first), len(second)],
              'first_different_step_row': divergence, 'initial_model_equal': initial}
    if args.comparison == 'native-description':
        if args.parameter_names is None:
            raise ValueError('Native S5 comparison requires the parameter names saved from model.named_parameters()')
        parameter_names = json.loads(args.parameter_names.read_bytes())
        report.update(state_distance(checkpoints[0]['state_dict'], checkpoints[1]['state_dict'], parameter_names))
        print(json.dumps(report, sort_keys=True))
        return 0
    first_digest, second_digest = [component_digests(state, torch, np) for state in checkpoints]
    report['checkpoint_fields_differ'] = [key for key in sorted(first_digest.keys() | second_digest.keys())
                                          if first_digest.get(key) != second_digest.get(key)]
    exposures = [ordered_log(root, 'exposure_rank0.jsonl', start) for root in (left, right)]
    report['first_different_exposure_row'] = first_different(*exposures)
    report['sample_manifest_equal'] = (file_ids(left, 'sample_manifest.jsonl').read_bytes() ==
                                       file_ids(right, 'sample_manifest.jsonl').read_bytes())
    passed = (bool(first) and bool(exposures[0]) and divergence is None and initial is not False
              and not report['checkpoint_fields_differ'] and report['first_different_exposure_row'] is None
              and report['sample_manifest_equal'])
    report['result'] = 'PASS' if passed else 'FAIL'
    print(json.dumps(report, sort_keys=True))
    return int(not passed)


if __name__ == '__main__':
    raise SystemExit(main())

PY
export HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/home PYTHONPATH=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/entry CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1
/home/thsxw/cl464/venv310/bin/python -B compare_ref_b.py identical /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/runs/cl829-nuplan-142-short-ref_a-a /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_b/runs/cl829-nuplan-142-short-ref_b-a --epoch 1
/home/thsxw/cl464/venv310/bin/python -B compare_ref_b.py identical /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/runs/cl829-nuplan-142-short-ref_a-a /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_b/runs/cl829-nuplan-142-short-ref_b-a --epoch 2
