"""with_without43 on runs of two names: plain_04 (this version) against plain_03 (delivered) must hold, plain_04 against itself must not."""
import subprocess, sys, json, shutil
from pathlib import Path
E = Path(__file__).resolve().parents[2]
W = E / 'scratch_1224/w/run41/v2'
A, B = E / 'scratch_1224/sd/pair_new', E / 'scratch_1224/sd/pair_old'
for f, k in ((A, 'plain_04'), (B, 'plain_03')):
    if not f.exists():
        shutil.copytree(W / k / 'root/admin', f / 'plain/root/admin')
for x, y in ((A, B), (A, A)):
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(E / 'first_read_s_donor/rehearsal/with_without43.py'), str(x), str(y), 'plain'], capture_output=True, text=True, encoding='utf-8')
    print(r.returncode, r.stdout[-900:], r.stderr[-500:])
