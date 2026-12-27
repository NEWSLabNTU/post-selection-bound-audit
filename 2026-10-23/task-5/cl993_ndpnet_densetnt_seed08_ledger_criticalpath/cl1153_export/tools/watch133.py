"""Read job.log of the CL1153 export on 133 every <seconds> until it holds JOB_END (exit 0) or 60 minutes have passed (exit 4); the limit
only ends this watcher on the PC. Usage: python -B watch133.py <seconds> <record prefix>"""
import subprocess, sys, time
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; t0 = time.time(); i = 0; misses = 0
while time.time() - t0 < 3600:
    i += 1; rec = f'{sys.argv[2]}_{i:02d}.txt'
    r = subprocess.run([sys.executable, '-B', str(CP / 'n0_entry/tools/n0_133.py'), 'run', rec, str(CP / 'cl1153_export/scripts/progress133_01.sh')], capture_output=True)
    text = (CP / 'n0_entry/records' / rec).read_text(encoding='utf-8', errors='replace')
    misses = misses + 1 if r.returncode else 0
    lines = [x for x in text.splitlines() if ' STEP' in x or 'JOB_' in x or x.startswith(('VERIFY', 'EXPORT_', 'PASS', 'FAIL', 'MUST_FAIL', 'SOURCE')) or ' SPACE ' in x]
    print(rec, 'exit', r.returncode, (lines[-1] if lines else '')[:200], flush=True)
    if 'JOB_END' in text: print('\n'.join(x[:300] for x in lines)); sys.exit(0)
    if misses >= 5: print('five failed reads in a row'); sys.exit(2)
    time.sleep(float(sys.argv[1]))
sys.exit(4)
