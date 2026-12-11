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
