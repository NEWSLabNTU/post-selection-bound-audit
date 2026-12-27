"""scripts/start118_cpu_01.sh: puts the CL1179 programs on 118 and starts cpu_job.sh in tmux. New files only."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; names = ['cap_count.py', 'check_last_root.py', 'cpu_job.sh']; b = {n: (H / 'code' / n).read_bytes() for n in names}; assert all(b'\r' not in x for x in b.values())
put = '\n'.join(f'echo {base64.b64encode(x).decode()} | base64 -d > $Q/{n}' for n, x in b.items()); sums = '\n'.join(f'{hashlib.sha256(x).hexdigest()}  {n}' for n, x in b.items())
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1179 items 1 and 2, CPU parts, approval fe233211; starts cpu_job.sh in tmux cl1179_cpu. Deletes nothing.
set -eu
J=/home/thsxw/cl1148_ctrain; Q=$J/cl1179; echo "START $(date -Is)"; if test -e $Q || test -e /mnt/renegade/thsxw/cl1148_ctrain/trial_06 || tmux has-session -t "=cl1179_cpu" 2>/dev/null; then echo "REFUSED: there already"; exit 1; fi
mkdir $Q
{put}
cat > $Q/SUMS <<'SUMS'
{sums}
SUMS
(cd $Q && sha256sum -c SUMS); tmux new-session -d -s cl1179_cpu "bash $Q/cpu_job.sh >> $Q/cpu.log 2>&1"; sleep 45; cat $Q/cpu.log; for k in 0 1 2; do tail -c 600 $Q/cap/part_$k.log; wc -l $Q/cap/part_$k.jsonl; done; tmux ls; echo "END $(date -Is)"
'''
(H / 'scripts/start118_cpu_01.sh').write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), 'start118_cpu_01.sh')
