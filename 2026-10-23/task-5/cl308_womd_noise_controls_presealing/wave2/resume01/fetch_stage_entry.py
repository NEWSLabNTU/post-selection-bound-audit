"""One logged read-only call of s86_stage_entry.remote.sh; raw output in records/review_stage_entry/ (must not exist).

No comparison here.  Exit 1 unless the logged rc is 0 and the end marker is present.
"""
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / 'review_stage_entry'
D.mkdir()
body = (W / 'resume01' / 's86_stage_entry.remote.sh').read_bytes()
with open(D / 'REQUEST.sh', 'xb') as f:
    f.write(body)
print('remote script sha256', hashlib.sha256(body).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(D / 'REQUEST.sh'), '--timeout', '120'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
print(text)
sys.exit(0 if re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text else 1)
