"""Read the CL1156 landing log on 241 every <seconds> until it holds JOB_END (exit 0), or 90 minutes have passed (exit 4: only this watcher ends). Network misses are counted, 8 in a row end it (exit 2).
Every reading is kept in n0_entry/records/<prefix>_NN.txt. Usage: python -B watch241.py <seconds> <prefix>"""
import subprocess, sys, time
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; T5 = CP.parent; t0 = time.time(); i = misses = 0; seen = 0
while time.time() - t0 < 5400:
    i += 1; r = subprocess.run([sys.executable, '-B', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--script', str(CP / 'cl1153_export/scripts/progress241_cl1156_01.sh'), '--timeout', '120'], capture_output=True)
    text = r.stdout.decode('utf-8', 'replace'); (CP / 'n0_entry/records' / f'{sys.argv[2]}_{i:02d}.txt').open('x', encoding='utf-8').write(text)
    ok = 'rc=0' in text.splitlines()[-1] if text.splitlines() else False; misses = 0 if ok else misses + 1
    if misses >= 8: print('NETWORK'); sys.exit(2)
    lines = [x for x in text.splitlines() if x.startswith('2026-') or x.startswith(('PASS', 'FAIL', 'RESULT'))]
    for x in lines[seen:]: print(x[:260].encode('ascii', 'backslashreplace').decode(), flush=True)
    seen = max(seen, len(lines))
    if 'JOB_END' in text: sys.exit(0)
    time.sleep(float(sys.argv[1]))
sys.exit(4)
