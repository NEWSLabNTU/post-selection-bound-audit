"""Print launch pid, process I/O and parent-chain details from the #6184 readback line. usage: python -B read_readback12_detail.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
line, = [l for l in (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/6184_10.4.42.241/stdout.txt').read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_READBACK ')]
r = json.loads(line.split(' ', 1)[1])
print('launch', json.dumps({k: r['launch'].get(k) for k in ('pid', 'observed_utc', 'config_sha256', 'gpu_uuid')}, sort_keys=True))
print('process_io', ' '.join(r['process_io'].split()))
for e in r['recovery_events']:
    print('event', json.dumps(e, sort_keys=True)[:900])
