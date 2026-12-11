"""One logged read-only call of s88_hold_state.remote.sh; prints the raw output.  Exit 1 on an incomplete call."""
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
S = W / 'resume01' / 's88_hold_state.remote.sh'
print('remote script sha256', hashlib.sha256(S.read_bytes()).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '120'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print(text)
sys.exit(0 if re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text else 1)
