"""One logged read-only call of s81_stage_receipt.remote.template.sh for a stage.

usage: fetch_receipt.py STAGE RECEIPT_FILE        e.g. pseudo_w2 GATE_PSEUDOTRUTH.json
Why a second fetcher (written before it runs): fetch_k_receipt.py is specific to K and stays unchanged; this one takes
the stage and receipt as arguments.  It keeps the instance, the raw output and the receipt in records/review_STAGE/,
which must not exist (nothing is overwritten).  No comparison is made here.
"""
import base64
import hashlib
import pathlib
import re
import subprocess
import sys

if len(sys.argv) != 3 or not re.fullmatch(r'[A-Za-z0-9_]+', sys.argv[1]) or not re.fullmatch(r'[A-Za-z0-9_]+\.json', sys.argv[2]):
    sys.exit('usage')
stage, receipt = sys.argv[1:]
W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / ('review_' + stage)
D.mkdir()
body = (W / 'resume01' / 's81_stage_receipt.remote.template.sh').read_bytes()
print('template sha256', hashlib.sha256(body).hexdigest())
body = body.replace(b'@STAGE@', stage.encode()).replace(b'@RECEIPT@', receipt.encode())
S = D / 'REQUEST.sh'
with open(S, 'xb') as f:
    f.write(body)
print('instance sha256', hashlib.sha256(body).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '180'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
for line in text.split('\n'):
    if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', line):
        print(line)
call = re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M)
got = re.search(r'^RECEIPT_B64 (\S+)$', text, re.M)
if not (call and got and '=== end' in text):
    print('STOP: call or output incomplete')
    sys.exit(1)
data = base64.b64decode(got.group(1), validate=True)
with open(D / receipt, 'xb') as f:
    f.write(data)
print('receipt saved', len(data), hashlib.sha256(data).hexdigest())
