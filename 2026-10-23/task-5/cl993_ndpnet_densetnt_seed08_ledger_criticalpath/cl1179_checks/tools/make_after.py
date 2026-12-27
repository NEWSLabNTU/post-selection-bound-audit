"""scripts/start243_after_01.sh: puts per_window.py and after243.sh on 243 and starts the waiter in tmux. New files only."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; names = ['per_window.py', 'after243.sh']; b = {n: (H / 'code' / n).read_bytes() for n in names}; assert all(b'\r' not in x for x in b.values())
put = '\n'.join(f'echo {base64.b64encode(x).decode()} | base64 -d > $Q/{n}' for n, x in b.items()); sums = '\n'.join(f'{hashlib.sha256(x).hexdigest()}  {n}' for n, x in b.items())
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1175 section 4 and CL1179 item 1 on 243: the CPU comparisons after the repeat job; starts after243.sh in tmux cl1179_after. Deletes nothing.
set -eu
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; Q=$J/after; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; echo "START $(date -Is)"; if test -e $Q || tmux has-session -t "=cl1179_after" 2>/dev/null; then echo "REFUSED: there already"; exit 1; fi
mkdir $Q; tail -3 $J/job.log | cut -c1-250
{put}
cat > $Q/SUMS <<'SUMS'
{sums}
SUMS
(cd $Q && sha256sum -c SUMS)
echo "== trial on the finished seed 06: run against run, and run against the formal ledger"; export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1
nice -n 10 $A/venv/bin/python -B $Q/per_window.py $J/runs/a_20261006_p1_t1 $J/runs/a_20261006_p2_t1 $A/native_v1/windows.jsonl $Q/trial_06_p1_p2.jsonl
nice -n 10 $A/venv/bin/python -B $Q/per_window.py $A/ledger_ndpnet_20261006 $J/runs/a_20261006_p1_t1 $A/native_v1/windows.jsonl $Q/trial_06_formal_p1.jsonl
echo "== must fail: another seed's formal ledger"; nice -n 10 $A/venv/bin/python -B $Q/per_window.py ${{A}}_s08_20261211/ledger_ndpnet_20261008 $J/runs/a_20261006_p1_t1 $A/native_v1/windows.jsonl $Q/trial_bad.jsonl 2>&1 | tail -1 | cut -c1-160 || true; ls $Q
grep -E "COMPARE_EXIT|FORMAL|^A |REPEAT" $J/job.log | cut -c1-700 | tail -6
tmux new-session -d -s cl1179_after "bash $Q/after243.sh >> $Q/after.log 2>&1"; sleep 3; cat $Q/after.log; tmux ls; echo "END $(date -Is)"
'''
(H / 'scripts/start243_after_01.sh').write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), 'start243_after_01.sh')
