"""Pull the four S0 runs of CL1076 from 118 through xfer_x118.py (each file with a record and a digest check)."""
import subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; J = '/home/thsxw/dense_s0pre118_20261213'
for name in ('s0_06a', 's0_06b', 's0_07', 's0_08'):
    (H / 'runs' / name).mkdir(exist_ok=True)
    for f in ('S0_0.sqlite', 'receipt.json', 'timing.jsonl'):
        r = subprocess.run([sys.executable, '-B', str(H.parent / 'dense_x118/tools/xfer_x118.py'), 'pull118', f'{J}/runs/{name}/{f}', str(H / 'runs' / name / f), f's0pre_pull118_{name}_{f}.txt'],
                           capture_output=True, encoding='utf-8')
        print(name, f, r.returncode, (r.stdout.strip().splitlines() or [r.stderr[-200:]])[-1], flush=True)
r = subprocess.run([sys.executable, '-B', str(H.parent / 'dense_x118/tools/xfer_x118.py'), 'pull118', f'{J}/job.log', str(H / 'runs/job.log'), 's0pre_pull118_job.log.txt'], capture_output=True, encoding='utf-8')
print('job.log', r.returncode, r.stdout.strip().splitlines()[-1])
