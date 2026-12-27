"""Write the scripts for 118 (CL1147). Refuses to overwrite. Usage: python -B make_deploy.py <NN>
  scripts/deploy118_abd_NN.sh   new folder, code and lists only, digests checked; starts nothing
  scripts/trial118_abd_NN.sh    read-only trial: waiter check mode and the CPU dry run under the file audit; prints only
  scripts/arm118_abd_NN.sh      starts the waiter in tmux; NOT to be run before approval by digest
  scripts/progress118_abd_NN.sh, scripts/yield118_abd_NN.sh"""
import base64, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; J = '/home/thsxw/cl1147_118_abd'
NV = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
src = {f'{d}/{p.name}': p.read_bytes() for d in ('code', 'lists') for p in sorted((H / d).iterdir())}
assert len(src) == 19, len(src); assert not any(b'\r' in b for b in src.values())
sums = '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in sorted(src.items())); buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(src.items()):
        i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
import gzip
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split())
check = f"cd {J}\nsha256sum -c --quiet <<'SUMS'\n{sums}\nSUMS\necho \"DIGESTS_OK {len(src)} files\"\n"
redo = f'''# CL1147 on 118: second version of the scripts over the first (nothing was armed or started from it; bundle.tgz keeps the first).
set -eu
J={J}
echo "START $(date -Is)"; df -B1 --output=avail / | tail -1
if test -e "$J/STARTED" || test -e "$J/job.log" || test -e "$J/bundle_{nn}.tgz"; then echo "REFUSED: armed before, or this version is here"; exit 1; fi
echo "before:"; sha256sum "$J"/code/*
base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"
{check}find . -type f | sort; df -B1 --output=avail / | tail -1; tmux ls
echo "END $(date -Is)"
'''
out = {'deploy': redo if nn != '01' else f'''# CL1147 on 118: new folder with the scripts and window lists only. Starts nothing; refuses if the folder exists.
set -eu
J={J}
echo "START $(date -Is)"; df -B1 --output=avail / | tail -1
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"
base64 -d > "$J/bundle.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle.tgz" -C "$J"
{check}find . -type f | sort; du -sb .; df -B1 --output=avail / | tail -1; tmux ls
echo "END $(date -Is)"
''', 'trial': f'''# CL1147 on 118: the read-only trial before approval. Starts no batch, uses no card; writes only its temporary folder under J.
set -u
{check}echo "START $(date -Is)"; find . -type f | wc -l
echo "== waiter, check mode"; bash code/waiter.sh check; echo "WAITER_CHECK_EXIT $?"
echo "== CPU dry run under the file audit"
T={J}/tmp_trial_{nn}; mkdir "$T"
ls -ld --time-style=full-iso /tmp/layers.attention_layer_AttentionLayer_propagate_*.py /tmp/torchinductor_thsxw /home/thsxw/.cache/matplotlib /home/thsxw/.config/matplotlib
env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B code/run_audited.py - code/dryrun_abd.py 2>&1
echo "DRYRUN_EXIT $?"
env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B code/run_audited.py - code/dryrun_dense.py 2>&1
echo "DRYRUN_DENSE_EXIT $?"
echo "files now: $(find . -type f | wc -l)"; tmux ls; echo "END $(date -Is)"
''', 'arm': f'''# CL1147 on 118: start the waiter in its own tmux session. ONLY AFTER the coordinator approved these digests.
set -eu
J={J}
{check}if tmux has-session -t "=cl1147_abd" 2>/dev/null; then echo "REFUSED: session cl1147_abd exists"; exit 1; fi
if test -e "$J/STARTED" || test -e "$J/job.log"; then echo "REFUSED: this batch was armed before"; exit 1; fi
echo "START $(date -Is)"
tmux new-session -d -s cl1147_abd "bash $J/code/waiter.sh >> $J/job.log 2>&1"
sleep 10
tmux ls; tmux list-panes -t "=cl1147_abd:" -F 'pane pid #{{pane_pid}}'; cat "$J/job.log"
echo "END $(date -Is)"
''', 'progress': f'''# CL1147 on 118, read only.
J={J}; echo "NOW $(date -Is)"; tmux ls; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
grep -E "WAIT_START|NOT_STARTED|ZERO_JOB|DRYRUN_EXIT|LANE_|START_CHECK|COMPARE_EXIT|ITEM|RUN_END|LOW_SPACE|WAIT_CARD|YIELD|ALL_END" "$J/job.log" | cut -c1-260 | tail -60; ls "$J"
''', 'yield': f'''# CL1147 on 118: ask the waiter and both lanes to start nothing new (the running pass ends by itself). Writes one empty file.
J={J}; date -Is > "$J/YIELD"; ls -l "$J/YIELD"
'''}
for k, v in out.items():
    f = H / f'scripts/{k}118_abd_{nn}.sh'; f.open('xb').write((NV + v).encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name, f.stat().st_size)
