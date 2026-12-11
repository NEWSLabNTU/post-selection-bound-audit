"""Finish the real B epoch-1 publication after the archive transport interruption."""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'native_entry'))
import entry_budget
import entry_checkpoint
import entry_config
import lineage_check
import mtr_runtime
import replica_protocol
import torch
import numpy as np

RUN = '404001be48384834a9bc32ac252a7211'
BRANCH = 'b404001be48384834'
ACK_REQUEST = '2d159cb4322b781173b11e35534909dac5d2cc0545bfd1654edd2ad44da84d91'
CHECKPOINT_SHA = 'ecbcec079af67349d58475547f8978e01b4f752a3903327021d4f16f960d9519'


def main():
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('Publication readback is CPU-only')
    base = ROOT / 'native_b'
    run_dir = base / 'runs' / RUN
    checkpoint = base / 'checkpoints' / f'epoch=001-{BRANCH}.ckpt'
    lineage = base / 'RUN_LINEAGE.jsonl'
    budget = run_dir / 'budget_log.jsonl'
    config = ROOT / 'native_b.json'
    assert mtr_runtime.file_sha256(config) == 'd31f1d5c31060ad964c7f75236870409b87689373b06c1db04b688c67d1956ff'
    document = json.loads(config.read_bytes())
    options = document.pop('mtr')
    values = entry_config.resolve(document, 'segment')
    values['mtr'] = options
    first_lineage = lineage_check.sha256_file(lineage)
    start, = lineage_check.load_lines(lineage)
    assert start['kind'] == 'run_start' and start['run_id'] == RUN and start['branch_id'] == BRANCH
    assert start['root_id'] == values['run_identity']
    assert start['binding_config_sha256'] == entry_checkpoint.binding_config_sha256(values)
    assert start['manifest_sha256'] == mtr_runtime.file_sha256(run_dir / 'sample_manifest.jsonl')
    step, exposure = ([json.loads(row) for row in (run_dir / name).read_text().splitlines()]
                      for name in ('step_log_rank0.jsonl', 'exposure_rank0.jsonl'))
    assert [(row['epoch'], row['batch_idx']) for row in step] == [(1, i) for i in range(8)]
    assert step[-1]['global_step'] == 2
    assert [index for row in exposure for index in row['indices']] == list(range(512))
    events = [json.loads(line) for line in (run_dir/'run_events.jsonl').read_text().splitlines()]
    assert any(row['kind'] == 'run_failed' for row in events)
    request_path = ROOT / 'archive_requests' / (checkpoint.name + '.archive_request.json')
    ready = json.loads(Path(str(request_path)+'.ready').read_bytes())
    ack_path = ROOT / 'archive_acks' / (checkpoint.name + '.archive_ack.json')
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
    row = {'kind':'checkpoint_complete', 'epoch':1, 'global_step':2, 'run_id':RUN,
           'branch_id':BRANCH, 'root_id':start['root_id'], 'checkpoint_path':str(checkpoint),
           'checkpoint_sha256':CHECKPOINT_SHA, 'prev_same_branch':None, 'resume_origin':None}
    expected = {key: start[key] for key in ('binding_config_sha256', 'manifest_sha256')}
    expected.update(seed=values['seed'], source_sha256=hashlib.sha256(
        json.dumps(values['bound_source_sha256'], sort_keys=True).encode()).hexdigest())
    problems = entry_checkpoint.recovery_state_problems(lambda _path: state)(checkpoint, row, expected)
    assert not problems, problems
    assert state['global_step'] == 2
    observed = replica_protocol.canonical(mtr_runtime.component_digests(state, torch, np))
    assert observed == replica_protocol.canonical(request['components'])
    assert hashlib.sha256(observed).hexdigest() == request['components_sha256']
    history = [json.loads(line) for line in budget.read_text().splitlines()]
    assert any(row['event'] == 'before_save' and row['epoch'] == 1 and not row['reasons'] for row in history)
    assert not any(row.get('checkpoint_sha256') == CHECKPOINT_SHA for row in history)
    backend = entry_budget.backend_for('segment', values, str(base))
    guard = entry_budget.BudgetGuard(entry_budget.BudgetLimits.from_values(values), backend, str(budget))
    files = entry_budget.ControlledFiles(str(base), guard)
    guard.files = files
    # Conservatively charge existing small artifacts before appending current publication evidence.
    guard.spent['log'] = sum(path.stat().st_size + entry_budget.ALLOCATION_QUANTUM_BYTES
        for path in {*run_dir.glob('*.json'), *run_dir.glob('*.jsonl'), lineage})
    recovered_at = datetime.now(timezone.utc).isoformat()
    report = dict(request, acknowledgement=ack, observed_utc=recovered_at, disposition='late_readback_after_exit_124')
    files.write_new(str(checkpoint)+'.tensor_digests.json', replica_protocol.canonical(report))
    after = guard.after_save(str(checkpoint), 1, CHECKPOINT_SHA)
    row['publication'] = {'sha_readback':True, 'logical_bytes':after['logical_bytes'],
                          'allocated_bytes':after['allocated_bytes']}
    files.append_row(str(lineage), row)
    guard.post_complete(1, CHECKPOINT_SHA)
    files.write_new(str(run_dir / 'publication_recovered.json'), replica_protocol.canonical({
        'disposition':'epoch_1_published_after_exit_124', 'recovered_utc':recovered_at,
        'prior_lineage_sha256':first_lineage, 'current_lineage_sha256':lineage_check.sha256_file(lineage),
        'archive_ack_sha256':mtr_runtime.file_sha256(ack_path),
        'checkpoint_sha256':CHECKPOINT_SHA, 'microbatches':len(step)}))
    print('CL829_NATIVE_B_PUBLICATION_RECOVERED', json.dumps(row, sort_keys=True))


if __name__ == '__main__':
    main()
