"""One logged read-only call of s83_watch_probe.remote.sh (note 02 r2, A.1 / A.3).  Prints the raw output; judges nothing."""
import hashlib
import pathlib
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
S = W / 'resume01' / 's83_watch_probe.remote.sh'
print('remote script sha256 before', hashlib.sha256(S.read_bytes()).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '120'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.flush()
print('remote script sha256 after', hashlib.sha256(S.read_bytes()).hexdigest())
