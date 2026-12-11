"""Bind the planned reference-smoke continuation to A's complete epoch-1 checkpoint."""

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write('\n')
    return {'path': str(path), 'sha256': sha(path)}


def main():
    receipt = json.loads((ROOT / 'control/reference_smoke_prepare.json').read_bytes())
    binding = receipt['configs']['a']
    source = Path(binding['path'])
    if sha(source) != binding['sha256']:
        raise ValueError('Independent start A config changed')
    document = json.loads(source.read_bytes())
    parent = ROOT / 'runs/cl829-reference-smoke-a'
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
    values['run_identity']['value'] = 'cl829-reference-smoke-c'
    values['output_dir']['value'] = str(ROOT / 'runs/cl829-reference-smoke-c')
    values['parent_roots']['value'] = [{'root_id': previous['root_id'], 'path': str(parent), 'lineage_sha256': sha(lineage)}]
    values['verification_roots']['value'] = []
    values['approved_verification_rule_version']['value'] = 'cl94-crossroot-v1'
    reason = write(ROOT / 'control/reference_smoke_restart_c.json', {
        'identity': 'cl829-reference-smoke-118', 'attempt_id': 'cl829-reference-smoke-c',
        'basis': 'planned_smoke_boundary', 'training_curve_used': False,
        'evidence': {'checkpoint_sha256': previous['checkpoint_sha256'], 'completed_epoch': 1,
                     'plan_sha256': receipt['plan_sha256']}})
    document['mtr']['restart'] = reason
    document['mtr']['mount_status_path'] = str(ROOT / 'control/reference_mount_c.json')
    replica = Path('/home/thsxw/labdrive_home/mtr_formal/reference_smoke_c')
    replica.mkdir()
    document['mtr']['replica']['path'] = str(replica)
    sys.path.insert(0, str(ROOT / 'entry'))
    import entry_config
    core = {key: value for key, value in document.items() if key != 'mtr'}
    resolved = entry_config.resolve(core, 'resume')
    entry_config.check_flow(resolved, 'resume', 'resume')
    receipt['configs']['c'] = write(ROOT / 'reference_smoke_c.json', document)
    receipt['resume'] = {'checkpoint': str(checkpoint), 'sha256': previous['checkpoint_sha256'],
                         'run_id': previous['run_id'], 'root_id': previous['root_id']}
    write(ROOT / 'control/reference_smoke_resume.json', receipt)
    print('REFERENCE_RESUME_PREPARED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
