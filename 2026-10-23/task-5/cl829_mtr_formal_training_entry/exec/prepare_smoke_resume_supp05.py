"""Read back the finished smoke and prepare its registered epoch-boundary continuation."""

import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
RUN = ROOT / 'runs/cl829-smoke-118-a-supp05'
CONFIG_SHA = 'c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def main():
    config_path = ROOT / 'configs/segment_a_supp05.json'
    if os.uname().nodename != 'newslab-118-server' or sha(config_path) != CONFIG_SHA:
        raise ValueError('Wrong host or first smoke config bytes')
    document = json.loads(config_path.read_bytes())
    lineage = RUN / 'RUN_LINEAGE.jsonl'
    completed = [row for row in read_rows(lineage) if row['kind'] == 'checkpoint_complete']
    if len(completed) != 1 or completed[0]['epoch'] != 1 or completed[0]['global_step'] != 2:
        raise ValueError('The fixed smoke segment did not save one epoch after exactly two optimizer steps')
    complete = completed[0]
    checkpoint = Path(complete['checkpoint_path'])
    if not checkpoint.is_relative_to(RUN) or sha(checkpoint) != complete['checkpoint_sha256']:
        raise ValueError('Checkpoint no longer agrees with its completion record')
    digest_receipt = json.loads(Path(str(checkpoint) + '.tensor_digests.json').read_bytes())
    replica = Path(digest_receipt['replica'])
    if not replica.is_relative_to('/home/thsxw/labdrive_home/mtr_formal/smoke_v1_a'):
        raise ValueError('Replica outside assigned write scope')
    if sha(replica) != sha(checkpoint):
        raise ValueError('Smoke checkpoint replica differs')
    child_run = RUN / 'runs' / complete['run_id']
    step_rows = read_rows(child_run / 'step_log_rank0.jsonl')
    if len(step_rows) != 8 or any(row['indices_count'] != 64 for row in step_rows):
        raise ValueError('Microbatch count differs from the frozen smoke plan')
    events = read_rows(child_run / 'run_events.jsonl')
    resolved = [row for row in events if row['kind'] == 'trainer_resolved']
    print('SMOKE_EPOCH_ONE', json.dumps({'complete': complete, 'steps': len(step_rows),
          'checkpoint_bytes': checkpoint.stat().st_size, 'replica_bytes': replica.stat().st_size,
          'trainer': resolved, 'run_events': len(events), 'source_log_sha256': sha(ROOT / 'control/segment_a_supp05_stdout.txt')}, sort_keys=True))

    target = ROOT / 'configs/resume_b_supp05.json'
    fields = document['fields']
    fields['run_identity']['value'] = 'cl829-smoke-118-b'
    fields['output_dir']['value'] = str(ROOT / 'runs/cl829-smoke-118-b-supp05')
    fields['segment']['value']['max_epochs'] = 2
    fields['segment']['value']['compare_checkpoint_epochs'] = [1, 2]
    fields['parent_roots']['value'] = [{'root_id': complete['root_id'], 'path': str(RUN), 'lineage_sha256': sha(lineage)}]
    fields['verification_roots']['value'] = []
    fields['approved_verification_rule_version']['value'] = 'cl94-crossroot-v1'
    reason_path = ROOT / 'control/restart_b_supp05.json'
    with reason_path.open('x', encoding='utf-8') as handle:
        json.dump({'identity': 'cl829-smoke-118', 'attempt_id': 'cl829-smoke-118-b',
                   'basis': 'planned_smoke_boundary', 'training_curve_used': False,
                   'evidence': {'checkpoint_sha256': complete['checkpoint_sha256'], 'completed_epoch': 1}}, handle, sort_keys=True)
    document['mtr']['restart'] = {'path': str(reason_path), 'sha256': sha(reason_path)}
    document['mtr']['mount_status_path'] = str(ROOT / 'control/mount_lost_b_supp05.json')
    sys.path.insert(0, str(ROOT / 'entry'))
    import entry_config
    core = {key: value for key, value in document.items() if key != 'mtr'}
    values = entry_config.resolve(core, 'resume')
    entry_config.check_flow(values, 'resume', 'resume')
    with target.open('x', encoding='utf-8') as handle:
        json.dump(document, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write('\n')
    receipt = json.loads((ROOT / 'prepare_receipt_supp05.json').read_bytes())
    receipt.update(config={'path': str(target), 'sha256': sha(target)}, resume={
        'checkpoint': str(checkpoint), 'sha256': complete['checkpoint_sha256'],
        'run_id': complete['run_id'], 'root_id': complete['root_id']})
    with (ROOT / 'prepare_resume_receipt_supp05.json').open('x', encoding='utf-8') as handle:
        json.dump(receipt, handle, sort_keys=True)
    print('SMOKE_RESUME_PREPARED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
