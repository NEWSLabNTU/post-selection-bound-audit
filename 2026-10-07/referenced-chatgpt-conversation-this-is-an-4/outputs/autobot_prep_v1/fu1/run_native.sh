#!/bin/bash
# follow-up 1, item 1: $1 = probe | cmp12. Every started PID is recorded in logs/pids.csv. GPU state is recorded before and after.
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; F=$P/fu1; PY=/root/miniconda3/envs/autobot_v1/bin/python; SPEC=$P/smoke/smoke_spec.json; cd $F
export PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled OMP_NUM_THREADS=4
run(){ # label logfile cmd...
  label=$1; log=$2; shift 2
  nice -n 19 "$@" > $log 2>&1 &
  pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),fu1 $label" >> $P/logs/pids.csv; wait $pid; rc=$?; echo "$(date -u +%FT%TZ) $label rc=$rc" >> $F/driver.log; return $rc
}
gpu(){ (date -u +%FT%TZ; nvidia-smi; nvidia-smi --query-compute-apps=pid,used_memory --format=csv; ps -eo pid,ni,pcpu,etime,args --sort=-pcpu | head -8) > $F/$1 2>&1; }
case "$1" in
 probe)
  [ -e $F/probe ] && { echo EXISTS; exit 1; }
  gpu gpu_before_probe.txt
  run "native sampler probe" $F/probe.log $PY -B $F/native_ref.py probe --spec $SPEC --out $F/probe
  gpu gpu_after_probe.txt ;;
 cmp12)
  [ -e $F/cmp12 ] && { echo EXISTS; exit 1; }
  mkdir $F/cmp12; (date -u +%FT%TZ; sha256sum $P/impl_v2/*.py $F/native_ref.py $F/compare_native.py $P/item1/adapter/config_used.yaml $SPEC) > $F/cmp12/code_sha256_at_launch.txt
  gpu cmp12/gpu_before.txt
  run "cmp12 native pl.Trainer 12 epochs" $F/cmp12/native.log $PY -B $F/native_ref.py train --spec $SPEC --out $F/cmp12/native --epochs 12
  run "cmp12 wrapper explicit loop 12 epochs" $F/cmp12/wrapper.log $PY -B $P/impl_v2/train_wrapper.py --model autobot --spec $SPEC --run-dir $F/cmp12/wrapper --epochs 12 --keep-epoch-states
  gpu cmp12/gpu_after.txt
  (date -u +%FT%TZ; sha256sum $P/impl_v2/*.py $F/native_ref.py $F/compare_native.py $P/item1/adapter/config_used.yaml $SPEC) > $F/cmp12/code_sha256_at_end.txt
  CUDA_VISIBLE_DEVICES= run "cmp12 compare (CPU)" $F/cmp12/compare.log $PY -B $F/compare_native.py $F/cmp12/native $F/cmp12/wrapper $F/cmp12/native_vs_wrapper.json ;;
 *) echo "usage: probe|cmp12"; exit 2 ;;
esac
echo "$(date -u +%FT%TZ) $1 finished" >> $F/driver.log
