nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
test -f $P/log/checks_gpu1/CHAIN_DONE
cd $P/noise_r1
test ! -e RUN.log
cat > run.sh <<'RUN'
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $P/noise_r1
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
while read -r JOB SHA; do
  echo "$(date -Is) start $JOB"
  for TRY in 1 2 3 4; do
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u ledger_4090_r3.py supervise --job jobs/$JOB.json --job-sha256 $SHA > $JOB.out.$TRY 2> $JOB.err.$TRY < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 10
  done
  echo "$(date -Is) end $JOB rc $RC"
done < jobs/ORDER.txt
env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_noise.py $O $P/tools
echo "JUDGE_RC $?"
date -Is
echo RUN_END
RUN
setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &
echo "RUN_PID $!"
sleep 30
cat RUN.log
echo START_DONE
