"""Wrap the released script, byte for byte, in a launcher that starts it once in tmux on 241 with its console in a file."""
import base64, hashlib
from pathlib import Path
D = Path(__file__).resolve().parents[1]
raw = (D / 'release_p7f/input_gates_241.sh').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
assert sha == '2648c96915aee9d0bebfa4dcda6d73717a7e9876086673fcea97ce81e0b399e3'
W = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
b = base64.encodebytes(raw).decode()
t = f'''set -u
export LC_ALL=C.UTF-8
nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
S={W}/input_gates_241.sh
for x in $S {W}/code_p7f {W}/sets/input_gates {W}/input_gates_console.txt; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
tmux has-session -t wfp7_input 2>/dev/null && {{ echo "STOP tmux name in use"; exit 2; }}
base64 -d > $S <<'B64'
{b}B64
echo "{sha}  $S" | sha256sum -c || {{ echo "STOP script differs"; exit 2; }}
tmux new-session -d -s wfp7_input "bash $S > {W}/input_gates_console.txt 2>&1"
echo "TMUX_RC $?"
sleep 20
tail -n 4 {W}/input_gates_console.txt
ps -eo pid,ppid,ni,etimes,args | grep '[n]oise_wf.py'
date '+%F %T %z'
'''
out = D / 'release_p7f/launch_input_gates_241.sh'
with out.open('xb') as f:
    f.write(t.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
