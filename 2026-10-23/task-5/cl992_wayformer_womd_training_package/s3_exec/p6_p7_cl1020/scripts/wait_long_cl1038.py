"""Waits for rehearsal 04 on 241: first reading after 75 minutes, then every 5 minutes, at most 24 readings; keeps the last one in records/READ_LONG_241.txt."""
import subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
time.sleep(75 * 60)
for n in range(24):
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '60', '--script', str(D / 'scripts/read_long_241.sh')],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=str(T5)).stdout
    if b'RESULT ' in r:
        (D / 'records/READ_LONG_241.txt').write_bytes(r)
        print(r.decode('utf-8', 'replace')[-600:])
        sys.exit(0)
    print('reading', n, 'not finished', flush=True)
    time.sleep(300)
sys.exit(1)
