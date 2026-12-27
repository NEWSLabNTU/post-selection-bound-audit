"""CL1167 section 2: run_audited243.py from A's run_audited.py (path lines only) and scripts/start243_<NN>.sh with every program inside. Usage: make_243.py <NN>. New files only."""
import base64, hashlib, io, sys, tarfile, time, gzip
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; J = '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243'; A = '/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203'; B = A + '_s08_20261211'
a = (H.parent / 'cl1147_118_abd/code/run_audited.py').read_text(encoding='utf-8'); L = a.splitlines(True); i = next(k for k, x in enumerate(L) if x.startswith("J = ")); j = next(k for k, x in enumerate(L) if x.startswith('out = Path'))
new = f'''J = '{J}/'
LIBRARY = ('{A}/venv/', '/usr/', '/lib', '/etc/', '/proc/', '/sys/', '/dev/', '/opt/', '/run/')
READ = (J, '{A}/native_v1/', '{A}/entry/', '{A}/sources/') + LIBRARY
'''
t = ''.join(L[:i]) + new + ''.join(L[j:]); (H / 'code/run_audited243.py').write_bytes(t.encode())
files = {f'code/{p.name}': p.read_bytes() for p in sorted((H / 'code').iterdir())}; files['lists/smoke_windows.txt'] = (H / 'lists/smoke_windows.txt').read_bytes(); files['ACCEPTANCE_PLAN_CL1167_243.md'] = (H / 'ACCEPTANCE_PLAN_CL1167_243.md').read_bytes(); assert all(b'\r' not in b for b in files.values())
sums = '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in sorted(files.items())); (H / f'PLAN_DIGESTS_CL1167_243_{nn}.txt').open('x', encoding='utf-8').write(f'CL1167 section 2, digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before start {nn}\n{sums}\n')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as tar:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; tar.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split())
f = H / f'scripts/start243_{nn}.sh'; f.open('xb').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1167 section 2 on 243: programs to {J}, digests, then the job in its own tmux session cl1167_ndp. Formal ledgers read only. Deletes nothing, signals nothing.
set -eu
J={J}; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail /mnt/disk1 | tail -1
if tmux has-session -t "=cl1167_ndp" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi
if test -e "$J/bundle_{nn}.tgz"; then echo "REFUSED: start {nn} exists"; exit 1; fi
mkdir -p "$J"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; cd "$J"; sha256sum -c --quiet <<'SUMS'
{sums}
SUMS
echo "DIGESTS_OK {len(files)} files"
tmux new-session -d -s cl1167_ndp "bash $J/code/job243.sh >> $J/job.log 2>&1"
sleep 40; tail -12 job.log | cut -c1-300; tmux ls; echo "END $(date -Is)"
'''.encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name); print(sums)
