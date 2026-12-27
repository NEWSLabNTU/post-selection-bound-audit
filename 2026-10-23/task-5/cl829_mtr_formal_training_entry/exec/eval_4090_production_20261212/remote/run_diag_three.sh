nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
test -f $P/log/checks_gpu1/CHAIN_DONE
APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
cd $P/diag_03
test ! -e RUN_DIAG.log
cat > run_diag.sh <<'RUN'
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
J=$P/jobs/checks_gpu1
sha() { awk -v n="$1" '$1==n{print $2}' $J/ORDER.txt; }
cp -n $P/diag_01/PROFILE_K6b.json PROFILE_K6b.json
for X in "K6b gpu1_cert_off_s06 40" "K5 gpu1_formal_perm_s06 10" "K6a gpu1_formal_batch64_s06 10"; do
  set -- $X
  date -Is
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD \
    $PY -B -u diag_map_selection_r2.py $J/gpu1_formal_off_s06.json $(sha gpu1_formal_off_s06) PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d' ' -f1) $J/$2.json $(sha $2) DIAG_$1.json $3 2>&1 | tail -n 12
  echo "JUDGE $1"
  $PY -B judge_selection.py DIAG_$1.json --selftest
  sleep 5
done
date -Is
echo DIAG_ALL_END
RUN
setsid nohup bash run_diag.sh > RUN_DIAG.log 2>&1 < /dev/null &
echo "DIAG_PID $!"
sleep 60
cat RUN_DIAG.log
echo START_DONE
