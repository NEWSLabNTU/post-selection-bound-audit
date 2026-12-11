set -euo pipefail
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
cd -- "$root"
/usr/bin/timeout 180s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin HOME="$root/home" TMPDIR="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" CUDA_VISIBLE_DEVICES= PYTHONPATH="$root/archive_entry_r2" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'CL829_S5'
import json
from pathlib import Path

import torch

from compare_acceptance import file_ids, first_different, last_checkpoint, ordered_log, prefixed_state, state_distance

base = Path.cwd()
a, b, recovered = (base / name for name in ('native_a', 'native_b', 'native_b_recovery'))

def compare_log(name):
    left = ordered_log(a, name, 1)
    before = ordered_log(b, name, 1)
    after = ordered_log(recovered, name, 1)
    assert [row['epoch'] for row in left] == [1] * 8 + [2] * 8
    assert [row['epoch'] for row in before] == [1] * 8
    assert [row['epoch'] for row in after] == [2] * 8
    return first_different(left, before + after)

initial_a, initial_b = [torch.load(file_ids(run, 'initial_model_state.pt'), map_location='cpu', weights_only=True) for run in (a, b)]
sample_manifest_a = file_ids(a, 'sample_manifest.jsonl').read_bytes()
comparison = {
    'initial_model_equal': prefixed_state(initial_a) == prefixed_state(initial_b),
    'sample_manifest_equal': all(file_ids(run, 'sample_manifest.jsonl').read_bytes() == sample_manifest_a for run in (b, recovered)),
    'first_different_step_row': compare_log('step_log_rank0.jsonl'),
    'first_different_exposure_row': compare_log('exposure_rank0.jsonl'),
    'microbatches': [16, 16],
    'comparison_epoch': 2,
    'native_b_checkpoints': ['original_epoch_1', 'registered_recovery_epoch_2'],
}
assert comparison['initial_model_equal'] and comparison['sample_manifest_equal']
assert comparison['first_different_exposure_row'] is None
del initial_a, initial_b
names = json.loads(file_ids(a, 'parameter_names.json').read_bytes())
comparison.update(state_distance(last_checkpoint(a, 2)['state_dict'], last_checkpoint(recovered, 2)['state_dict'], names))
print('CL829_NATIVE_S5', json.dumps(comparison, sort_keys=True))
CL829_S5
set -euo pipefail
cd -- /home/thsxw/mtr_formal_241/womd_accept_20261202_01
/usr/bin/python3 -I -S -B - <<'CL829_TIMING'
import json
import statistics
from pathlib import Path

def read(run, name):
    path, = (Path(run) / 'runs').glob('*/'+name)
    return [json.loads(row) for row in path.read_text().splitlines()]

def step_summary(timing):
    return {'microbatches': len(timing),
            'mean_ms_per_microbatch': 1000*statistics.mean(row['batch_s'] for row in timing),
            'median_ms_per_microbatch': 1000*statistics.median(row['batch_s'] for row in timing),
            'mean_wait_ms': 1000*statistics.mean(row['before_batch_s'] for row in timing),
            'mean_ms_with_wait': 1000*statistics.mean(row['batch_s']+row['before_batch_s'] for row in timing)}

def evidence(*runs):
    timing = [row for run in runs for row in read(run, 'timing_rank0.jsonl')]
    assert len(timing) == 16
    assert [(row['epoch'], row['batch_idx']) for row in timing] == [(epoch, batch) for epoch in (1, 2) for batch in range(8)]
    peaks = [row for run in runs for row in read(run, 'run_events.jsonl') if row.get('kind') == 'gpu_memory_peak']
    assert len(peaks) == len(runs)
    summary = step_summary(timing)
    summary.update(peak_allocated_bytes=max(row['max_memory_allocated'] for row in peaks),
                   peak_reserved_bytes=max(row['max_memory_reserved'] for row in peaks))
    summary['by_epoch'] = {epoch: step_summary([row for row in timing if row['epoch'] == epoch]) for epoch in (1, 2)}
    return {'summary': summary, 'rows': timing, 'source_runs': runs, 'source_peaks': peaks}

def manifest(run):
    path, = (Path(run) / 'runs').glob('*/sample_manifest.jsonl')
    return path.read_bytes()

strict = 'native_a'
non_strict = ('timing_non_strict', 'timing_non_strict_recovery')
print('CL829_NATIVE_INPUTS', json.dumps({
    'sample_manifest_equal': all(manifest(strict) == manifest(run) for run in non_strict),
    'exposure_equal': read(strict, 'exposure_rank0.jsonl') == [row for run in non_strict for row in read(run, 'exposure_rank0.jsonl')]}, sort_keys=True))
print('CL829_NATIVE_TIMING', strict, json.dumps(evidence(strict), sort_keys=True))
print('CL829_NATIVE_TIMING', non_strict[0], json.dumps(evidence(*non_strict), sort_keys=True))
CL829_TIMING

/usr/bin/python3 -I -S -B - <<'CL829_PUBLICATIONS'
import hashlib
import json
from pathlib import Path

root = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01')
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
records = []
for marker in sorted((root/'archive_requests').glob('*.archive_request.json.ready')):
    request = marker.with_name(marker.name.removesuffix('.ready'))
    ack_path = root/'archive_acks'/request.name.replace('.archive_request.', '.archive_ack.')
    req = json.loads(request.read_bytes())
    ack = json.loads(ack_path.read_bytes())
    assert sha(request) == json.loads(marker.read_bytes())['request_sha256'] == ack['request_sha256']
    assert req['checkpoint']['sha256'] == ack['checkpoint_sha256']
    assert req['components_sha256'] == ack['components_sha256'] and ack['per_tensor_equal'] is True
    original = Path(req['checkpoint']['path'])
    assert original.is_relative_to(root) and original.resolve(strict=True) == original
    assert original.stat().st_size == req['checkpoint']['bytes']
    run = original.parent.parent
    rows = [json.loads(line) for line in (run/'RUN_LINEAGE.jsonl').read_text().splitlines()]
    complete = [row for row in rows if row.get('kind') == 'checkpoint_complete' and row['checkpoint_sha256'] == req['checkpoint']['sha256']]
    assert len(complete) == 1
    records.append({'checkpoint':str(original),'bytes':original.stat().st_size,
                    'checkpoint_sha256':req['checkpoint']['sha256'],'components_sha256':ack['components_sha256'],
                    'request_sha256':ack['request_sha256'],'run_id':req['run_id'],
                    'epoch':complete[0]['epoch'],'global_step':complete[0]['global_step']})
assert len(records) == 11
print('CL829_11_PUBLICATIONS',json.dumps(records,sort_keys=True))
config_names = ('s2_bound.json','reference_a_launch.json','reference_b_launch.json','reference_c.json',
                'native_a.json','native_b.json','native_b_recovery_remaining.json',
                'timing_non_strict_wait.json','timing_non_strict_recovery.json')
print('CL829_CONFIG_READBACK',json.dumps({name:sha(root/name) for name in config_names if (root/name).is_file()},sort_keys=True))
entries = ('archive_entry_r2','native_entry','native_entry_archive_wait','native_entry_b_remaining','native_entry_non_strict_recovery')
print('CL829_SOURCE_READBACK',json.dumps({name:{path.name:sha(path) for path in sorted((root/name).glob('*.py'))} for name in entries},sort_keys=True))
for name in ('timing_non_strict_stdout.txt','native_b_recovery_stdout.txt','timing_non_strict_recovery_stdout.txt'):
    for line in (root/name).read_text().splitlines():
        if line.startswith('CL829_ARCHIVE_INTERVAL'):
            print('CL829_SEPARATE_WAIT',name,line)
CL829_PUBLICATIONS
cd -- /home/thsxw
set -euo pipefail
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_WOMD_CLOSE'
import json
import os
from pathlib import Path

root = '/home/thsxw/mtr_formal_241/womd_accept_20261202_01'
matching = []
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name) == os.getpid():
        continue
    try:
        if proc.stat().st_uid != os.getuid():
            continue
        arguments = (proc / 'cmdline').read_bytes().split(b'\0')
        cwd = os.readlink(proc / 'cwd')
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        continue
    if cwd == root or cwd.startswith(root + '/') or any(arg.startswith((root+'/').encode()) for arg in arguments):
        matching.append({'pid': proc.name, 'cwd': cwd})
task = Path(root)
requests = sorted(p.name for p in (task/'archive_requests').glob('*.archive_request.json'))
received = sorted(p.name for p in (task/'archive_acks').glob('*.archive_ack.json'))
missing = [name for name in requests if name.replace('.archive_request.','.archive_ack.') not in received]
print('CL829_WOMD_241_CLOSEOUT',json.dumps({'own_processes':matching,'pending_archive_requests':missing,'requests':len(requests),'acknowledgements':len(received)},sort_keys=True))
raise SystemExit(int(bool(matching or missing)))
CL829_WOMD_CLOSE
