"""Stand-in for entry_launcher.py in the CPU rehearsal only: takes the real resume command line, writes the records a resumed attempt
writes (lineage, events, step log, checkpoint with its replica), then ends as behaviour.json of the case says.  No torch, no GPU.
Installed as <case>/standin_entry/entry_launcher.py; run by the real derived launcher."""
import argparse
import hashlib
import json
import os
import sys
import time
import uuid
from pathlib import Path

CASE = Path(__file__).resolve().parents[1]
spec = json.loads((CASE / 'case.json').read_bytes())
sys.path.insert(0, spec['entry_resume'])
import entry_checkpoint
import lineage_check

ap = argparse.ArgumentParser()
for name in ('mode', 'config', 'config-sha256', 'resume-checkpoint', 'resume-sha256', 'resume-run-id', 'resume-root-id'):
    ap.add_argument('--' + name, required=True)
a = ap.parse_args()
raw = Path(a.config).read_bytes()
assert a.mode == 'resume' and hashlib.sha256(raw).hexdigest() == a.config_sha256
v = {k: x['value'] for k, x in json.loads(raw)['fields'].items()}
for k, want in v['required_process_env'].items():
    assert os.environ.get(k) == want, k
view = lineage_check.load_bound_roots(v['parent_roots'])
origin = entry_checkpoint.resolve_resume(view, a.resume_root_id, a.resume_checkpoint, a.resume_sha256, a.resume_run_id)
start = [r for r in view['rows'] if r['kind'] == 'run_start'][0]
how = spec['behaviour'][v['run_identity'][-5:]]
base = json.loads(Path(spec['base'], 'base.json').read_bytes())
run_id = base['run_id'] if how == 'advance_then_timeout' else uuid.uuid4().hex
branch = 'b' + uuid.uuid4().hex[:16]
out = Path(v['output_dir'])
run = out / 'runs' / run_id
run.mkdir(parents=True)
(out / 'checkpoints').mkdir()


def add(path, row):
    with open(path, 'a') as h:
        h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')


ref = entry_checkpoint._origin_ref(origin)
add(out / 'RUN_LINEAGE.jsonl', {'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': v['run_identity'], 'branch_id': branch, 'mode': 'resume',
                                'resume_origin': ref, 'recovery_reasons': v['preregistered_recovery_reasons'], 'binding_config_sha256': start['binding_config_sha256'],
                                'manifest_sha256': start['manifest_sha256']})
add(run / 'run_events.jsonl', {'kind': 'parent_chain_verified'})


def fail(kind, message, last):
    add(run / 'run_events.jsonl', {'kind': 'run_failed', 'type': kind, 'message': message, 'completed_epochs': (last or {}).get('epoch', origin['epoch']), 'last_complete_checkpoint': last})
    sys.exit('torch.%s: %s' % (kind, message))


if how == 'oom_first_batch':
    Path(CASE, 'gpu_apps').write_text('4242\n')   # somebody else's process on the card; rehearse_resume.py clears it later
    fail('OutOfMemoryError', 'CUDA out of memory. Tried to allocate 1.00 GiB.', None)
time.sleep(1.0)
add(run / 'step_log_rank0.jsonl', {'batch_idx': 0, 'epoch': origin['epoch'] + 1, 'global_step': origin['global_step']})
time.sleep(2.5)
last = None
if how == 'advance_then_timeout':
    e = base['epochs'][str(origin['epoch'] + 1)]
    ck = out / 'checkpoints' / ('epoch=%03d-%s.ckpt' % (origin['epoch'] + 1, branch))
    rep = Path(spec['nas']) / (ck.name + '.replica')
    os.link(e['file'], ck)
    os.link(e['file'], rep)
    receipt = json.dumps(dict(json.loads(Path(e['receipt']).read_bytes()), checkpoint=str(ck), replica=str(rep)), sort_keys=True).encode()
    for p in (ck, rep):
        Path(str(p) + '.tensor_digests.json').write_bytes(receipt)
    for r in base['budget']:
        add(run / 'budget_log.jsonl', r)
    row = dict(e['row'], branch_id=branch, checkpoint_path=str(ck), root_id=v['run_identity'], run_id=run_id, prev_same_branch=None, resume_origin=ref)
    add(out / 'RUN_LINEAGE.jsonl', row)
    add(run / 'run_events.jsonl', {'kind': 'checkpoint_replica', 'epoch': row['epoch'], 'checkpoint_replica': str(rep), 'tensor_digest_receipt': str(ck) + '.tensor_digests.json'})
    last = {k: row[k] for k in ('epoch', 'checkpoint_path', 'checkpoint_sha256', 'global_step')}
if how in ('advance_then_timeout', 'timeout_no_checkpoint'):
    fail('AcceleratorError', 'CUDA error: the launch timed out and was terminated', last)
assert how == 'train_to_end', how
(run / 'run_end_record.json').write_text(json.dumps({'completed_epochs': 40, 'target_epochs': 40, 'start_epoch': origin['epoch'], 'last_complete_checkpoint': {'epoch': 40}}))
