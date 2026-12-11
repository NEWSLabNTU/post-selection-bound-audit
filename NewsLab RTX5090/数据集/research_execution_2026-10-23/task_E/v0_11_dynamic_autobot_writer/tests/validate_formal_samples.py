"""Read-only validation of all D v0.24 frozen samples; does not select/convert."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import run_dynamic_autobot_sample as writer

parser = argparse.ArgumentParser()
parser.add_argument('--formal-plan', type=Path, required=True)
parser.add_argument('--formal-plan-sha256', required=True)
args = parser.parse_args()
if writer.file_sha256(args.formal_plan) != args.formal_plan_sha256:
    raise ValueError('formal plan hash mismatch')
plan = writer.load_json(args.formal_plan)
limits = {'h5_bytes_per_target_limit': 1048576, 'h5_fixed_limit_bytes': 65536,
          'auxiliary_limit_bytes': 67108864, 'batch_logical_hard_limit_bytes': 2147483648}
rows = []
for batch in plan['batches']:
    sample, expected, members = writer.expectations(batch)
    for field, wanted in [('sample_anchors', expected['anchor_count']),
                          ('sample_targets_per_model', expected['target_count']),
                          ('sample_ego_training_targets', expected['expected_ego_training_targets']),
                          ('expected_scene_sdc_mappings', expected['scene_sdc_mappings_expected'])]:
        if batch[field] != wanted:
            raise ValueError('formal plan count mismatch: ' + field)
    rows.append({'batch_id': batch['batch_id'], 'sample_sha256': batch['sample']['sha256'],
                 'anchors': expected['anchor_count'], 'targets': expected['target_count'],
                 'ego_training_targets': expected['expected_ego_training_targets'],
                 'scene_sdc_mappings': expected['scene_sdc_mappings_expected'],
                 'limits': writer.limits_for(expected['target_count'], limits), 'status': 'PASS'})
result = {'status': 'PASS', 'formal_plan_sha256': args.formal_plan_sha256,
          'writer_sha256': writer.file_sha256(ROOT / 'code/run_dynamic_autobot_sample.py'),
          'batch_count': len(rows), 'anchors': sum(r['anchors'] for r in rows),
          'targets': sum(r['targets'] for r in rows),
          'ego_training_targets': sum(r['ego_training_targets'] for r in rows),
          'samples_selected_or_changed': False, 'native_h5_written': False,
          'limits_are_operational_ceilings_not_cost_estimates': True, 'batches': rows}
with (ROOT / 'outputs/FORMAL_SAMPLE_VALIDATION.json').open('x', encoding='utf-8') as handle:
    json.dump(result, handle, indent=2)
print(json.dumps({k: v for k, v in result.items() if k != 'batches'}))
