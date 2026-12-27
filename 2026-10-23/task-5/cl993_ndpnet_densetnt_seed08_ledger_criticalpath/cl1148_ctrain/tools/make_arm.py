"""CL1148: arm, yield and progress scripts of the full run for 118, with the digests of the code the arm script accepts. Usage: python -B make_arm.py <NN>. New files only; runs nothing."""
import hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; names = [p.name for p in sorted((H / 'code').iterdir()) if p.suffix in ('.py', '.sh') and p.name not in ('must_fail.py', 'trial_job.sh')]
sums = '\n'.join(f'{hashlib.sha256((H / "code" / n).read_bytes()).hexdigest()}  code/{n}' for n in names); q = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
rec = (H.parent / 'n0_entry/records/cl1148_check_full_01').read_text(encoding='utf-8'); trial = '\n'.join(x.strip() for x in rec.splitlines() if x.endswith('training-00008.npz')); assert trial.count('\n') == 6
out = {f'arm118_full_{nn}.sh': q + f'''# CL1148 on 118: arm the waiter of the full C-train run. To be run only after the coordinator approves this file by SHA-256.
# Checks the code on 118 and the trial's predictions against the digests below, writes SUMS_FULL, starts tmux session cl1148_full. Copies no code, deletes nothing, touches no other session, uses no card itself.
set -eu
J=/home/thsxw/cl1148_ctrain; echo "START $(date -Is)"; cd "$J"
if test -e SUMS_FULL || test -e STARTED_FULL || tmux has-session -t "=cl1148_full" 2>/dev/null; then echo "REFUSED: armed or started before"; exit 1; fi
if test -e YIELD; then echo "REFUSED: YIELD file"; exit 1; fi
sha256sum -c --quiet <<'SUMS'
{sums}
{trial}
SUMS
echo "DIGESTS_OK {len(names) + 7} files"
cat > SUMS_FULL <<'SUMS'
{sums}
SUMS
tmux new-session -d -s cl1148_full "bash $J/code/wait_full.sh >> $J/full.log 2>&1"
sleep 5; cat full.log; tmux ls; bash code/wait_full.sh check; echo "END $(date -Is)"
''', f'yield118_full_{nn}.sh': q + '''# CL1148 on 118: give the cards back. The running root is finished, then each lane ends by itself; the waiter ends too. Sends no signal, deletes nothing.
J=/home/thsxw/cl1148_ctrain; date -Is > $J/YIELD; sleep 45; tail -5 $J/full.log; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; tmux ls
''', f'progress118_full_{nn}.sh': q + '''# CL1148 on 118, read only.
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/renegade; tail -30 $J/full.log
for m in densetnt ndpnet; do for s in 20261006 20261007 20261008; do echo "$m $s roots $(ls $O/pred/$m/$s/*.npz 2>/dev/null | wc -l) of 100"; done; done
for f in $J/logs_full/*.log; do echo "== $f"; tail -2 $f; done; for f in $J/logs_full/*.err; do test -s $f && { echo "== $f"; tail -5 $f; }; done; cat $J/NOT_STARTED_FULL 2>/dev/null; tmux ls
'''}
for n, t in out.items():
    f = H / 'scripts' / n; f.open('xb').write(t.encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), n)
