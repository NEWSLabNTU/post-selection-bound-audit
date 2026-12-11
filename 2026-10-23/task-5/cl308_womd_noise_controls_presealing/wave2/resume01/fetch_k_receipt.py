"""One logged read-only call of s80_k_receipt.remote.sh; keeps the raw output and the receipt in records/review_k_w2/.

The directory must not exist (nothing is overwritten).  No comparison is made here.
"""
import base64
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
S = W / 'resume01' / 's80_k_receipt.remote.sh'
D = W / 'records' / 'review_k_w2'

D.mkdir()
print('remote script sha256 before', hashlib.sha256(S.read_bytes()).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '180'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'S80_RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw', hashlib.sha256(p.stdout).hexdigest())
for line in text.split('\n'):
    if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', line):
        print(line)
print('remote script sha256 after', hashlib.sha256(S.read_bytes()).hexdigest())
call = re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M)
body = re.search(r'^RECEIPT_B64 (\S+)$', text, re.M)
if not (call and body and '=== end' in text):
    print('STOP: call or output incomplete')
    sys.exit(1)
data = base64.b64decode(body.group(1), validate=True)
with open(D / 'GATE_K.json', 'xb') as f:
    f.write(data)
print('receipt saved', len(data), hashlib.sha256(data).hexdigest())
