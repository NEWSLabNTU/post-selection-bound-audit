"""Finish a0003 epoch-1 publication after the existing receiver returned its late acknowledgement."""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241')
sys.path.insert(0, str(ROOT / 'evo_memory_recovery_20261203/entry_evo'))
import entry_budget
import entry_checkpoint
import entry_config
import lineage_check
import mtr_runtime
import replica_protocol
import torch
import numpy as np

RUN = 'afbf17cf9b164e919071f93b55a9d370'
BRANCH = 'bafbf17cf9b164e91'
ACK_REQUEST = 'd1cec8d8fd73bb91a3f6579921b3fe6a6351219c18f06999fbe585fa19ec9633'
CHECKPOINT_SHA = 'fc8c0f314a8bc3ad66b6298306493ba2083936c0945d350b6a788498c9f05bbb'


def main():
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('Publication readback is CPU-only')
    base = ROOT / 'runs/cl829-mtr-womd-s20261006-a0003'
    run_dir = base / 'runs' / RUN
    checkpoint = base / 'checkpoints' / f'epoch=001-{BRANCH}.ckpt'
    lineage = base / 'RUN_LINEAGE.jsonl'
    budget = run_dir / 'budget_log.jsonl'
    config = ROOT / 'evo_memory_recovery_20261203/MTR_WOMD_S20261006_EVO_CANDIDATE.json'
    assert mtr_runtime.file_sha256(config) == '4b66aeacc0bcd25b93c7bd1126d0eec8412d02096176b5287e7d70c60afcb5d4'
    document = json.loads(config.read_bytes())
    options = document.pop('mtr')
    values = entry_config.resolve(document, 'train')
    values['mtr'] = options
    first_lineage = lineage_check.sha256_file(lineage)
    start, = lineage_check.load_lines(lineage)
    assert start['kind'] == 'run_start' and start['run_id'] == RUN and start['branch_id'] == BRANCH
    assert start['root_id'] == values['run_identity']
    assert start['binding_config_sha256'] == entry_checkpoint.binding_config_sha256(values)
    assert start['manifest_sha256'] == mtr_runtime.file_sha256(run_dir / 'sample_manifest.jsonl')
    step, exposure = ([json.loads(row) for row in (run_dir / name).read_text().splitlines()]
                      for name in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl'))
    assert [(row['epoch'], row['batch_idx']) for row in step] == [(1, i) for i in range(7602)]
    assert step[-1]['global_step'] == 1901
    assert [index for row in exposure for index in row['indices']] == list(range(486484))
    events = [json.loads(line) for line in (run_dir/'run_events.jsonl').read_text().splitlines()]
    assert any(row['kind'] == 'run_failed' for row in events)
    request_path = ROOT / 'control/cl829-mtr-womd-s20261006/requests' / (checkpoint.name + '.archive_request.json')
    ready = json.loads(Path(str(request_path)+'.ready').read_bytes())
    ack_path = ROOT / 'control/cl829-mtr-womd-s20261006/acks' / (checkpoint.name + '.archive_ack.json')
    assert ready['request_sha256'] == mtr_runtime.file_sha256(request_path) == ACK_REQUEST
    assert mtr_runtime.file_sha256(checkpoint) == CHECKPOINT_SHA
    request, ack = (json.loads(path.read_bytes()) for path in (request_path, ack_path))
    assert request['checkpoint'] == {'path': str(checkpoint), 'sha256': CHECKPOINT_SHA, 'bytes': checkpoint.stat().st_size}
    assert request['run_id'] == RUN and request['branch_id'] == BRANCH and request['root_id'] == start['root_id']
    assert all(ack[key] == request[key] for key in ('schema', 'identity', 'archive_host', 'archive_root',
        'components_sha256', 'receiver_code_sha256', 'protocol_code_sha256'))
    assert ack['request_sha256'] == ACK_REQUEST and ack['checkpoint_sha256'] == CHECKPOINT_SHA
    assert ack['per_tensor_equal'] is True
    state = torch.load(checkpoint, map_location='cpu', weights_only=False)
    row = {'kind':'checkpoint_complete', 'epoch':1, 'global_step':1901, 'run_id':RUN,
           'branch_id':BRANCH, 'root_id':start['root_id'], 'checkpoint_path':str(checkpoint),
           'checkpoint_sha256':CHECKPOINT_SHA, 'prev_same_branch':None, 'resume_origin':None}
    expected = {key: start[key] for key in ('binding_config_sha256', 'manifest_sha256')}
    expected.update(seed=values['seed'], source_sha256=hashlib.sha256(
        json.dumps(values['bound_source_sha256'], sort_keys=True).encode()).hexdigest())
    problems = entry_checkpoint.recovery_state_problems(lambda _path: state)(checkpoint, row, expected)
    assert not problems, problems
    assert state['global_step'] == 1901
    observed = replica_protocol.canonical(mtr_runtime.component_digests(state, torch, np))
    assert observed == replica_protocol.canonical(request['components'])
    assert hashlib.sha256(observed).hexdigest() == request['components_sha256']
    history = [json.loads(line) for line in budget.read_text().splitlines()]
    assert any(row['event'] == 'before_save' and row['epoch'] == 1 and not row['reasons'] for row in history)
    assert not any(row.get('checkpoint_sha256') == CHECKPOINT_SHA for row in history)
    backend = entry_budget.backend_for('train', values, str(base))
    guard = entry_budget.BudgetGuard(entry_budget.BudgetLimits.from_values(values), backend, str(budget))
    files = entry_budget.ControlledFiles(str(base), guard)
    guard.files = files
    # Conservatively charge existing small artifacts before appending current publication evidence.
    guard.spent['log'] = sum(path.stat().st_size + entry_budget.ALLOCATION_QUANTUM_BYTES
        for path in {*run_dir.glob('*.json'), *run_dir.glob('*.jsonl'), lineage})
    recovered_at = datetime.now(timezone.utc).isoformat()
    report = dict(request, acknowledgement=ack, observed_utc=recovered_at, disposition='late_archive_after_receipt_timeout_exit_1')
    files.write_new(str(checkpoint)+'.tensor_digests.json', replica_protocol.canonical(report))
    after = guard.after_save(str(checkpoint), 1, CHECKPOINT_SHA)
    row['publication'] = {'sha_readback':True, 'logical_bytes':after['logical_bytes'],
                          'allocated_bytes':after['allocated_bytes']}
    files.append_row(str(lineage), row)
    guard.post_complete(1, CHECKPOINT_SHA)
    files.write_new(str(run_dir / 'publication_recovered.json'), replica_protocol.canonical({
        'disposition':'epoch_1_published_after_receipt_timeout_exit_1', 'recovered_utc':recovered_at,
        'prior_lineage_sha256':first_lineage, 'current_lineage_sha256':lineage_check.sha256_file(lineage),
        'archive_ack_sha256':mtr_runtime.file_sha256(ack_path),
        'checkpoint_sha256':CHECKPOINT_SHA, 'microbatches':len(step)}))
    print('CL829_FORMAL_PUBLICATION_RECOVERED', json.dumps(row, sort_keys=True))


if __name__ == '__main__':
    main()
