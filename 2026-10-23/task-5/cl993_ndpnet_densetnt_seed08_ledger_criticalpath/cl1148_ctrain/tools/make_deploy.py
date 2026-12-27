"""CL1148: scripts for 118. Usage: python -B make_deploy.py <NN> <count|trial|both|code>. New file names only; records digests of plan and code before the run."""
import base64, gzip, hashlib, io, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn, what = sys.argv[1:3]; J = '/home/thsxw/cl1148_ctrain'
files = {f'code/{p.name}': p.read_bytes() for p in sorted((H / 'code').iterdir()) if p.suffix in ('.py', '.sh')}; files['ACCEPTANCE_PLAN_CL1148.md'] = (H / 'ACCEPTANCE_PLAN_CL1148.md').read_bytes()
assert all(b'\r' not in b for b in files.values()); buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(files.items()):
        i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); sums = '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in sorted(files.items()))
rec = f'CL1148 digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before run {nn}\n{sums}\n'; (H / f'PLAN_DIGESTS_CL1148_{nn}.txt').open('x', encoding='utf-8').write(rec)
ENV = f'export TMPDIR={J}/tmp XDG_CACHE_HOME={J}/tmp XDG_CONFIG_HOME={J}/tmp MPLCONFIGDIR={J}/tmp TORCH_HOME={J}/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CL1148_SET=trial_{nn} CUDA_VISIBLE_DEVICES='
run = []
if what in ('count', 'both'):
    run.append(f'tmux new-session -d -s cl1148_count_{nn} "{ENV}; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B $J/code/ego_arrays.py count $J/COUNT_{nn}.json > $J/count_{nn}.log 2> $J/count_{nn}.err; echo rc=\\$? > $J/count_{nn}.ENDED"')
if what in ('trial', 'both'):
    run.append(f'tmux new-session -d -s cl1148_trial_{nn} "bash $J/code/trial_job.sh {nn} >> $J/trial_{nn}.log 2>&1"')
s = f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: code and plan to {J}, then ({what}) on the CPU in its own tmux session. Deletes nothing; touches no other session.
set -eu
J={J}; echo "START $(date -Is)"; f=$(df -B1 --output=avail /mnt/renegade | tail -1 | tr -d ' '); echo "FREE_RENEGADE $f"; if test "$f" -lt 20000000000; then echo "REFUSED: free space"; exit 1; fi
for s in cl1148_count_{nn} cl1148_trial_{nn}; do if tmux has-session -t "=$s" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi; done
if test -e "$J/bundle_{nn}.tgz"; then echo "REFUSED: run {nn} exists"; exit 1; fi
mkdir -p "$J/tmp"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; cd "$J"; sha256sum -c --quiet <<'SUMS'
{sums}
SUMS
echo "DIGESTS_OK {len(files)} files"
{chr(10).join(run)}
sleep 12; tmux ls; echo "END $(date -Is)"
'''
f = H / f'scripts/run118_{nn}.sh'; f.open('xb').write(s.encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name); print(rec)
p = H / f'scripts/read118_{nn}.sh'
p.open('xb').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only.
J={J}; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/renegade; for f in $J/count_{nn}.log $J/count_{nn}.err $J/count_{nn}.ENDED $J/trial_{nn}.log; do echo "== $f"; cat "$f" 2>/dev/null; done; tmux ls; cat /proc/loadavg
'''.encode()); print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)
