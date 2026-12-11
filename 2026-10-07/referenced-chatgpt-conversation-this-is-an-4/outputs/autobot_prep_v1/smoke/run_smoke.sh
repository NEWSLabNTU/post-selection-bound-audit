#!/bin/bash
# Item 10(3): smoke runs A / B (stop after epoch 7, resume in a new process) / C for the three models. Every started PID is recorded.
# The code and configuration files used by the runs are frozen while this script runs: their SHA256 is recorded before the first and after the last run.
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; S=$P/smoke; PY=/root/miniconda3/envs/autobot_v1/bin/python; cd $S
export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled OMP_NUM_THREADS=4
CODE="$P/impl/train_wrapper.py $P/impl/simple_models.py $P/impl/metrics.py $P/impl/autobot_optim_compat.py $P/item1/adapter/config_used.yaml $S/smoke_spec.json $S/compare_runs.py $S/run_smoke.sh"
[ -e $S/runs ] && { echo RUNS_EXISTS; exit 1; }
mkdir -p $S/runs $S/logs
(date -u +%FT%TZ; sha256sum $CODE) > $S/code_sha256_at_launch.txt
(date -u +%FT%TZ; nvidia-smi; ps -eo pid,ni,pcpu,etime,args --sort=-pcpu | head -8) > $S/gpu_before.txt 2>&1
run(){ # name model extra...
  name=$1; model=$2; shift 2
  nice -n 19 $PY -B $P/impl/train_wrapper.py --model $model --spec $S/smoke_spec.json --run-dir $S/runs/$name "$@" > $S/logs/$name.$(date +%s).log 2>&1 &
  pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),smoke $name $model $*" >> $P/logs/pids.csv; wait $pid; rc=$?; echo "$(date -u +%FT%TZ) $name rc=$rc" >> $S/logs/driver.log; return $rc
}
for m in autobot gate noagent; do
  lr=""; [ $m != autobot ] && lr="--lr 0.001"
  run ${m}_A $m --epochs 16 $lr || { echo "STOP: ${m}_A failed" >> $S/logs/driver.log; continue; }
  run ${m}_B $m --epochs 16 --stop-after 7 $lr && run ${m}_B $m --epochs 16 --resume $lr || echo "STOP: ${m}_B failed" >> $S/logs/driver.log
  run ${m}_C $m --epochs 16 $lr || echo "STOP: ${m}_C failed" >> $S/logs/driver.log
done
(date -u +%FT%TZ; nvidia-smi --query-gpu=memory.used --format=csv; nvidia-smi --query-compute-apps=pid,used_memory --format=csv) > $S/gpu_after.txt 2>&1
(date -u +%FT%TZ; sha256sum $CODE) > $S/code_sha256_at_end.txt
if diff <(tail -n +2 $S/code_sha256_at_launch.txt) <(tail -n +2 $S/code_sha256_at_end.txt) > /dev/null; then echo "$(date -u +%FT%TZ) CODE_UNCHANGED_DURING_RUNS" >> $S/logs/driver.log; else echo "$(date -u +%FT%TZ) CODE_CHANGED_DURING_RUNS" >> $S/logs/driver.log; fi
echo "$(date -u +%FT%TZ) ALL_DONE" >> $S/logs/driver.log
