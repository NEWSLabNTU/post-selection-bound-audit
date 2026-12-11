"""One logged read-only call of s82_w2a_close.remote.sh; output kept in records/review_w2a_close/ (must not exist).

Why a separate fetcher (written before it runs): fetch_receipt.py takes one stage and one receipt; three stages ended
within two minutes and the launcher decision belongs to the same reading.  fetch_receipt.py stays unchanged.
No comparison is made here.
"""
import base64
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / 'review_w2a_close'
D.mkdir()
body = (W / 'resume01' / 's82_w2a_close.remote.sh').read_bytes()
print('remote script sha256', hashlib.sha256(body).hexdigest(), flush=True)
S = D / 'REQUEST.sh'
with open(S, 'xb') as f:
    f.write(body)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '180'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
for line in text.split('\n'):
    if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', line):
        print(line)
files = re.findall(r'^FILE (\w+) [0-9a-f]{64} (\S+)$', text, re.M)
if not (re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text and len(files) == 4):
    print('STOP: call or output incomplete')
    sys.exit(1)
names = {'V': 'GATE_V_20261008.json', 'PIN': 'CODE_PIN.json', 'DECISION': 'DECISION.json', 'PLAN': 'plan_W2B.txt'}
for key, b64 in files:
    data = base64.b64decode(b64, validate=True)
    with open(D / names[key], 'xb') as f:
        f.write(data)
    print('saved', names[key], len(data), hashlib.sha256(data).hexdigest())
