nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
test -f $P/log/checks_gpu1/CHAIN_DONE
APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
cd $P/diag_02
JSHA=$(awk '$1=="gpu1_formal_off_s06"{print $2}' $P/jobs/checks_gpu1/ORDER.txt)
PSHA=$(sha256sum $P/diag_01/PROFILE_K6b.json | cut -d' ' -f1)
echo "JOB $JSHA PROFILE $PSHA"
test "$PSHA" = a20dc84a6cd3ba1229fcdd3c4b31d6ea4585d95d76a31fe924090f5dcc537c46
env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD \
  timeout 1500 $PY -B -u diag_map_selection.py $P/jobs/checks_gpu1/gpu1_formal_off_s06.json $JSHA $P/diag_01/PROFILE_K6b.json $PSHA $O/gpu1_cert_off_s06 DIAG_K6b.json 2>&1 | tail -n 60
test -f DIAG_K6b.json && $PY -B judge_selection.py DIAG_K6b.json --selftest || true
sha256sum DIAG_K6b.json || true
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is
echo RUN_DIAG_DONE
