nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
date -Is
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=/home/thsxw/womd_recv_v1/reader_check/cl1257_main
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
base=/home/thsxw/womd_recv_v1
hist=/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl
cd "$d"
for f in primitives.py r9_input.py inputs.log inputs.exit; do
 if test -e "$f" || test -L "$f"; then echo "EXISTS $f"; exit 4; fi
 echo "NEW $d/$f"
done
if test -e pre.exit; then cat pre.log; echo "RC $(cat pre.exit)";sha256sum pre.log; else tail -n 2 pre.log; fi
