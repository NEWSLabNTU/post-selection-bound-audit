#!/bin/bash
# Tier 2 bounded sample only; not the formal output.
set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
S="$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210"
A="$W/entry/predict_ledger_243_ndpnet_s07_progress.py"
B="$S/bench_overlap_20261210_once"
G=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
ps -p 2166145 -o pid,stat,comm
test "$(nvidia-smi --query-gpu=uuid --format=csv,noheader)" = "$G"
nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | awk '$1>=10000 {ok=1} END {exit !ok}'
test "$(findmnt -T "$S" -n -o SOURCE)" = /dev/nvme1n1p1
echo "c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2  $A" | sha256sum -c -
echo "6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e  $S/weights/epoch32.ckpt" | sha256sum -c -
mkdir -- "$B"
export CUDA_VISIBLE_DEVICES="$G" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$W/entry" TMPDIR="$B" XDG_CACHE_HOME="$B" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -I -S -B - "$A" "$B" <<'PY'
from pathlib import Path
import sys
a,b=map(Path,sys.argv[1:])
s=a.read_text()
line="    if args.tie_rehearsal:rows="
assert s.count(line)==1
s=s.replace(line,"    rows=[rows[i] for i in (16,512,2048,4096)]\n"+line)
s=s.replace("HERE=Path(__file__).parent",f"HERE=Path({str(a.parent)!r})",1)
(b/'predict_bench_adapter.py').write_text(s)
PY
date -Iseconds
echo 'BASELINE_06_ONLY'
nvidia-smi dmon -s u -d 1 -c 20
date +%s.%N
echo 'BENCH_OVERLAP_START'
nvidia-smi dmon -s u -d 2 -c 55 > "$B/gpu_overlap.txt" &
set +e
timeout 180s "$W/venv/bin/python" -u -B "$B/predict_bench_adapter.py" --model ndpnet --seed 20261007 --checkpoint "$S/weights/epoch32.ckpt" --inputs "$S/native_v1" --output "$B/sample_not_formal" --device cuda:0 2>&1 | awk '{cmd="date +%s.%N"; cmd|getline ts; close(cmd); print ts,$0; fflush()}' | tee "$B/run.log"
rc=${PIPESTATUS[0]}
set -e
date +%s.%N
echo "BENCH_EXIT=$rc"
ps -p 2166145 -o pid,stat,comm || true
awk '$1==0 {n++;s+=$2;if(n==1||$2<lo)lo=$2;if($2>hi)hi=$2} END {if(n)printf "OVERLAP_SM_SAMPLES=%d MIN=%d MAX=%d MEAN=%.1f\n",n,lo,hi,s/n}' "$B/gpu_overlap.txt"
printf '%s\n' "$rc" > "$B/exit.txt"
exit "$rc"

