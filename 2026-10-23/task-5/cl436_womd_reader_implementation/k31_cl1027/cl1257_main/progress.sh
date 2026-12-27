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
cat inputs.log
if test -f inputs.exit; then echo "FINAL_RC $(cat inputs.exit)"; sha256sum inputs.log; fi
