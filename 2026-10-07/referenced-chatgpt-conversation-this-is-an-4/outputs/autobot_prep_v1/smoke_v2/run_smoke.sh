#!/bin/bash
# Follow-up 1, item 4: smoke rerun with impl_v2. A / B (stop after epoch 7, resume in a new process) / C for the three models, then the comparisons (CPU).
# Every started PID is recorded. The code and configuration files used are frozen while this script runs: their SHA256 is recorded before the first and after the last run.
# The 18 smoke cache files are only read: SHA256, size and mtime are recorded before and after. (Another round is copying further cache files into the same tree; only these 18 are looked at.)
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; S=$P/smoke_v2; PY=/root/miniconda3/envs/autobot_v1/bin/python; SPEC=$P/smoke/smoke_spec.json; cd $S
export PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled OMP_NUM_THREADS=4
CODE="$P/impl_v2/train_wrapper.py $P/impl_v2/simple_models.py $P/impl_v2/metrics.py $P/impl_v2/autobot_optim_compat.py $P/item1/adapter/config_used.yaml $SPEC $S/compare_runs.py $S/run_smoke.sh"
[ -e $S/runs ] && { echo RUNS_EXISTS; exit 1; }
diff <(sha256sum $CODE | sed "s#$P/##" | LC_ALL=C sort) <(grep -F -f <(for f in $CODE; do echo "  ${f#$P/}"; done) $S/frozen_code_sha256.txt | LC_ALL=C sort) > /dev/null || { echo CODE_DIFFERS_FROM_FROZEN_RECORD; exit 2; }
mkdir -p $S/runs $S/logs $S/compare
cache(){ # tag: sha256 + size + mtime of the 18 smoke cache files, in the order of the transfer record
  (cd /root/autodl-tmp/autobot_prepare_v1 && awk '{print $2}' $P/smoke/smoke_cache_sha256.txt | while read f; do echo "$(nice -n 19 sha256sum "$f")  $(stat -c '%s %Y' "$f")"; done) > $S/cache_sha256_size_mtime_$1.txt; }
cache before
diff <(awk '{print $1, $2, $3}' $P/smoke/smoke_cache_sha256.txt) <(awk '{print $1, $2, $3}' $S/cache_sha256_size_mtime_before.txt) > /dev/null || { echo "CACHE_DIFFERS_FROM_TRANSFER_RECORD" | tee -a $S/logs/driver.log; exit 3; }
(date -u +%FT%TZ; sha256sum $CODE) > $S/code_sha256_at_launch.txt
(date -u +%FT%TZ; nvidia-smi; nvidia-smi --query-compute-apps=pid,used_memory --format=csv; ps -eo pid,ni,pcpu,etime,args --sort=-pcpu | head -8) > $S/gpu_before.txt 2>&1
run(){ # name model extra...
  name=$1; model=$2; shift 2
  nice -n 19 $PY -B $P/impl_v2/train_wrapper.py --model $model --spec $SPEC --run-dir $S/runs/$name "$@" > $S/logs/$name.$(date +%s).log 2>&1 &
  pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),smoke_v2 $name $model $*" >> $P/logs/pids.csv; wait $pid; rc=$?; echo "$(date -u +%FT%TZ) $name rc=$rc" >> $S/logs/driver.log; return $rc
}
for m in autobot gate noagent; do
  lr=""; [ $m != autobot ] && lr="--lr 0.001"
  run ${m}_A $m --epochs 16 $lr || { echo "STOP: ${m}_A failed" >> $S/logs/driver.log; continue; }
  run ${m}_B $m --epochs 16 --stop-after 7 $lr && run ${m}_B $m --epochs 16 --resume $lr || echo "STOP: ${m}_B failed" >> $S/logs/driver.log
  run ${m}_C $m --epochs 16 $lr || echo "STOP: ${m}_C failed" >> $S/logs/driver.log
done
(date -u +%FT%TZ; nvidia-smi --query-gpu=memory.used --format=csv; nvidia-smi --query-compute-apps=pid,used_memory --format=csv) > $S/gpu_after.txt 2>&1
cache after
cmp $S/cache_sha256_size_mtime_before.txt $S/cache_sha256_size_mtime_after.txt > /dev/null && echo "$(date -u +%FT%TZ) CACHE_UNCHANGED (18 files: sha256, size, mtime)" >> $S/logs/driver.log || echo "$(date -u +%FT%TZ) CACHE_CHANGED" >> $S/logs/driver.log
# comparisons on the CPU: A vs C (is training bit-for-bit deterministic), A vs B (is the resume complete)
for m in autobot gate noagent; do
  for y in C B; do
    CUDA_VISIBLE_DEVICES= nice -n 19 $PY -B $S/compare_runs.py $S/runs/${m}_A $S/runs/${m}_$y $S/compare/${m}_A_vs_$y.json > $S/compare/${m}_A_vs_$y.out 2> $S/compare/${m}_A_vs_$y.err &
    pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),smoke_v2 compare ${m}_A vs ${m}_$y" >> $P/logs/pids.csv; wait $pid; echo "$(date -u +%FT%TZ) compare ${m}_A_vs_$y rc=$?" >> $S/logs/driver.log
  done
done
(date -u +%FT%TZ; sha256sum $CODE) > $S/code_sha256_at_end.txt
if diff <(tail -n +2 $S/code_sha256_at_launch.txt) <(tail -n +2 $S/code_sha256_at_end.txt) > /dev/null; then echo "$(date -u +%FT%TZ) CODE_UNCHANGED_DURING_RUNS" >> $S/logs/driver.log; else echo "$(date -u +%FT%TZ) CODE_CHANGED_DURING_RUNS" >> $S/logs/driver.log; fi
echo "$(date -u +%FT%TZ) ALL_DONE" >> $S/logs/driver.log
