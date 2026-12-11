#!/bin/bash
# follow-up 1: all unit tests against impl_v2 (CPU, synthetic data). Every started PID is recorded. $1 = tag for the hash record.
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; T=$P/tests_v2; PY=/root/miniconda3/envs/autobot_v1/bin/python; cd $T
export PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled OMP_NUM_THREADS=2
TAG=${1:-run}; rcs=0
for t in test_all test_checkpoint_roundtrip test_followup1; do
  nice -n 19 $PY -B $T/$t.py > $T/${t}_log.txt 2>&1 &
  pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),fu1 unit test $t ($TAG)" >> $P/logs/pids.csv; wait $pid; rc=$?; echo "$(date -u +%FT%TZ) $TAG $t rc=$rc" >> $T/driver.log; [ $rc -ne 0 ] && rcs=1
done
(date -u +%FT%TZ; sha256sum $P/impl_v2/*.py $T/*.py $T/*results*.json) > $T/sha256_after_${TAG}.txt
exit $rcs
