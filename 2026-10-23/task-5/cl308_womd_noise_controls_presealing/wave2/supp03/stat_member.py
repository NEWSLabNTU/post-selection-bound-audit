"""One logged SSH call of s79_member_stat.remote.sh; its digest is printed before and after the call."""
import hashlib
import pathlib
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent
S = H / 's79_member_stat.remote.sh'
before = hashlib.sha256(S.read_bytes()).hexdigest()
print('remote script sha256 before', before, flush=True)
p = subprocess.run([sys.executable, str(H.parent / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '90'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.flush()
print('remote script sha256 after', hashlib.sha256(S.read_bytes()).hexdigest())
