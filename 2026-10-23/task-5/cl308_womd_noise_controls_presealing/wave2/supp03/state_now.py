"""One logged read-only call of ssh/s77_w2_state.sh (launcher and W2A state); its digest is printed before and after."""
import hashlib
import pathlib
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
S = W / 'ssh' / 's77_w2_state.sh'
print('remote script sha256 before', hashlib.sha256(S.read_bytes()).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '120'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.flush()
print('remote script sha256 after', hashlib.sha256(S.read_bytes()).hexdigest())
