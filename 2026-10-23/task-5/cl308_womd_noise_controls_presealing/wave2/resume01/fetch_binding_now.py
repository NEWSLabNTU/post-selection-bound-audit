"""One logged read-only call of s85_binding_now.remote.sh; raw output in records/review_binding_now/ (must not exist).

No comparison here.  Exit 1 unless the logged rc is 0 and the end marker is present (audit F02).
"""
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / 'review_binding_now'
D.mkdir()
body = (W / 'resume01' / 's85_binding_now.remote.sh').read_bytes()
with open(D / 'REQUEST.sh', 'xb') as f:
    f.write(body)
print('remote script sha256', hashlib.sha256(body).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(D / 'REQUEST.sh'), '--timeout', '180'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
print('\n'.join(x for x in text.split('\n') if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', x)))
sys.exit(0 if re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text else 1)
