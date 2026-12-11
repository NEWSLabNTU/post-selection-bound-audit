"""Bind the planned reference-smoke continuation to A's complete epoch-1 checkpoint."""

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write('\n')
    return {'path': str(path), 'sha256': sha(path)}


def main():
    receipt = {'plan_sha256': '2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd', 'configs': {}}
    binding = {'path': str(ROOT / 'reference_a_launch.json'),
               'sha256': '9988dad3aae68f4573e6a437d02966baa74e845b75482a266911d0fd7fc4c336'}
    source = Path(binding['path'])
    if sha(source) != binding['sha256']:
        raise ValueError('Independent start A config changed')
    document = json.loads(source.read_bytes())
    parent = ROOT / 'reference_a'
    lineage = parent / 'RUN_LINEAGE.jsonl'
    records = [json.loads(row) for row in lineage.read_text().splitlines()]
    boundaries = [row for row in records if row['kind'] == 'checkpoint_complete' and row['epoch'] == 1]
    if len(boundaries) != 1 or boundaries[0]['global_step'] != 2:
        raise ValueError('Expected exactly A epoch-1 complete boundary at optimizer step 2')
    previous = boundaries[0]
    checkpoint = Path(previous['checkpoint_path'])
    if not checkpoint.is_relative_to(parent) or sha(checkpoint) != previous['checkpoint_sha256']:
        raise ValueError('Planned resume checkpoint differs')
    values = document['fields']
    values['run_identity']['value'] = 'cl829-womd-241-reference-c'
    values['output_dir']['value'] = str(ROOT / 'reference_c')
    values['parent_roots']['value'] = [{'root_id': previous['root_id'], 'path': str(parent), 'lineage_sha256': sha(lineage)}]
    values['verification_roots']['value'] = []
    values['approved_verification_rule_version']['value'] = 'cl94-crossroot-v1'
    reason = write(ROOT / 'reference_restart_c.json', {
        'identity': 'cl829-womd-241-reference', 'attempt_id': 'cl829-womd-241-reference-c',
        'basis': 'planned_smoke_boundary', 'training_curve_used': False,
        'evidence': {'checkpoint_sha256': previous['checkpoint_sha256'], 'completed_epoch': 1,
                     'plan_sha256': receipt['plan_sha256']}})
    document['mtr']['restart'] = reason
    document['mtr']['mount_status_path'] = str(ROOT / 'reference_mount_c.json')
    sys.path.insert(0, str(ROOT / 'archive_entry_r2'))
    import entry_config
    core = {key: value for key, value in document.items() if key != 'mtr'}
    resolved = entry_config.resolve(core, 'resume')
    entry_config.check_flow(resolved, 'resume', 'resume')
    receipt['configs']['c'] = write(ROOT / 'reference_c.json', document)
    receipt['resume'] = {'checkpoint': str(checkpoint), 'sha256': previous['checkpoint_sha256'],
                         'run_id': previous['run_id'], 'root_id': previous['root_id']}
    write(ROOT / 'reference_resume.json', receipt)
    print('REFERENCE_RESUME_PREPARED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
