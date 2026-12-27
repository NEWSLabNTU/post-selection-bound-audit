"""PC watcher for the 243 job, read only. Every 15 minutes one short read through ssh_log.py; ends when JOB_END is in the log or after 9 hours. The job does not need it. Usage: watch243.py <out.txt, new>"""
import subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]; out = Path(sys.argv[1]); out.open('x').close(); t0, bad = time.time(), 0
while time.time() - t0 < 9 * 3600:
    p = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.243', '--script', str(H / 'scripts/watch243_01.sh'), '--timeout', '60'], cwd=T5, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.open('a', encoding='utf-8').write(f'--- PC {time.strftime("%H:%M:%S")} rc {p.returncode}\n{p.stdout}')
    if ' JOB_END ' in p.stdout: print('JOB_END seen', p.stdout[-900:]); sys.exit(0)
    bad = bad + 1 if p.returncode else 0
    if bad >= 4: print('four reads failed in a row', p.stderr[-300:]); sys.exit(3)
    time.sleep(900)
print('9 hours over'); sys.exit(4)
