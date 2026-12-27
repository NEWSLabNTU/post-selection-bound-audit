"""scripts/deploy133_NN.sh (new folder, code, digests), start133_NN.sh (tmux), progress133_NN.sh. Usage: python -B make_deploy.py NN"""
import base64, gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; J = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export'
src = {f'code/{n}': (H / 'code' / n).read_bytes().replace(b'\r\n', b'\n') for n in ('config_133.json', 'export_first30.py', 'verify_first30.py', 'must_fail.py', 'export_job.sh')}; src['ACCEPTANCE_PLAN_CL1153.md'] = (H / 'ACCEPTANCE_PLAN_CL1153.md').read_bytes()
for k, b in src.items(): assert (H / k).read_bytes() == b, k
sums = '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in sorted(src.items())); buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(src.items()):
        i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); NV = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
out = {'deploy': f'''# CL1153 on 133: new folder with code, config and plan. Starts nothing; refuses if the folder exists.
set -eu
J={J}
echo "START $(date -Is)"; if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"; base64 -d > "$J/bundle.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle.tgz" -C "$J"; cd "$J"; sha256sum -c <<'SUMS'
{sums}
SUMS
df -B1 --output=avail /mnt/p5plus | tail -1; tmux ls; echo "END $(date -Is)"
''', 'start': f'''# CL1153 on 133: start the export job in its own tmux session.
set -eu
J={J}; cd "$J"; sha256sum -c --quiet <<'SUMS'
{sums}
SUMS
echo DIGESTS_OK
if tmux has-session -t "=cl1153_export" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi
if test -e "$J/job.log"; then echo "REFUSED: job.log exists"; exit 1; fi
tmux new-session -d -s cl1153_export "bash $J/code/export_job.sh >> $J/job.log 2>&1"
sleep 8; tmux ls; tmux list-panes -t "=cl1153_export:" -F 'pane pid #{{pane_pid}}'; cat "$J/job.log"; echo "END $(date -Is)"
''', 'progress': f'''# CL1153 on 133, read only.
J={J}; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/p5plus; cat "$J/job.log"; ls -l --time-style=full-iso "$J/full"; cat "$J/ENDED" 2>/dev/null; tmux ls; cat /proc/loadavg
'''}
for k, v in out.items():
    f = H / f'scripts/{k}133_{nn}.sh'; f.open('xb').write((NV + v).encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
