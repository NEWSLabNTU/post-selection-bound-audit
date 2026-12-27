# three steps in order; a step with a finished record is passed over, the first one that does not end with 0 stops the rest
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $E/prod_r1/diag_64k7_s07_a01 || exit 2
exec 9>> RUN.lock
flock -n 9 || { echo "$(date -Is) ALREADY_RUNNING"; exit 1; }
step() {
  if [ -e $4 ]; then echo "$(date -Is) $1 ALREADY_DONE"; return 0; fi
  N=1
  while [ -e $1.$N.out ]; do N=$((N + 1)); done
  echo "$(date -Is) $1 START attempt $N"
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
    HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$2 timeout $3 $PY -B -u run_cause07.py $1 $N > $1.$N.out 2> $1.$N.err
  RC=$?
  echo "$(date -Is) $1 EXIT $RC"
  return $RC
}
# limits: up to 1 h of waiting for memory plus 1 h of work (06 needed 225 s for both passes of 74 windows)
step main $CARD 7200 main.json && step control $CARD 7200 control.json && step report "" 1800 SUMMARY.json
RC=$?
echo "$(date -Is) ALL_END $RC"
