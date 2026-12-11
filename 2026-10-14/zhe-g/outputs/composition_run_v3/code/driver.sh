#!/bin/bash
# composition_run_v3 unattended driver (registration v11, option A: main + swap, one formal run; restart per v12).
# r3: four CPU dry runs (every input hash, identity, mapping and tensor check of every pair, no model) before the freeze,
# so a structural failure stops the run before any GPU work. composition_run_v2 is only read, never written.
# Launched once with: setsid nohup bash code/driver.sh > logs/driver.out 2>&1 < /dev/null &
# It needs no SSH session or local computer after launch. Any failure writes STOPPED and exits; nothing is retried.
# It does NOT run the analysis: that waits for protocol/Q2_core_lock.md (code/analysis.sh, run separately).
set -u
R=/root/autodl-tmp/composition_run_v3
PY=/root/autodl-tmp/envs/confirmation/bin/python
cd "$R" || exit 2
mkdir -p logs snapshots
S=logs/stage_status.txt
stamp() { date -u +%FT%TZ; }
printf '%s\tDRIVER\tpid=%s ppid=%s\n' "$(stamp)" "$$" "$PPID" >> pids.tsv
stop() { printf '%s STOPPED stage=%s rc=%s\n' "$(stamp)" "$1" "$2" >> "$S"; exit 1; }
cpu() {
  name=$1; shift
  printf '%s STAGE %s RUNNING\n' "$(stamp)" "$name" >> "$S"
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
    nice -n 19 bash code/run.sh "$name" "$@"
  rc=$?; [ "$rc" -eq 0 ] || stop "$name" "$rc"
  printf '%s STAGE %s DONE\n' "$(stamp)" "$name" >> "$S"
}
gpu() {
  m=$1; role=$2; phase=$3; name=${phase}_${m}_${role}
  printf '%s STAGE %s RUNNING\n' "$(stamp)" "$name" >> "$S"
  { echo "# before $name $(stamp)"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_before_$name.txt" 2>&1
  if [ -n "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" ]; then stop "$name(GPU_busy)" 3; fi
  bash code/run.sh "$name" "$PY" code/forward.py "$m" "$role" "$phase"; rc=$?
  { echo "# after $name rc=$rc $(stamp)"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_after_$name.txt" 2>&1
  [ "$rc" -eq 0 ] || stop "$name" "$rc"
  printf '%s STAGE %s DONE\n' "$(stamp)" "$name" >> "$S"
}
cpu env_pre bash code/env.sh
cpu snapshot_before "$PY" code/snapshot.py take "$R/snapshots/before.json.gz"
cpu tests bash code/run_tests.sh
for m in SF WF; do
  for role in main swap; do
    cpu "prepare_${m}_${role}" "$PY" analysis_code/analyze.py prepare --root "$R" --model "$m" --role "$role"
  done
done
for m in SF WF; do
  for role in main swap; do
    cpu "dryrun_${m}_${role}" "$PY" code/forward.py "$m" "$role" dryrun
  done
done
cpu freeze "$PY" code/freeze.py
for m in SF WF; do
  for role in main swap; do
    gpu "$m" "$role" verify
    gpu "$m" "$role" formal
  done
done
cpu ledger "$PY" code/ledger.py
cpu env_post bash code/env.sh
cpu snapshot_after "$PY" code/snapshot.py take "$R/snapshots/after.json.gz"
cpu snapshot_compare "$PY" code/snapshot.py compare "$R/snapshots/before.json.gz" "$R/snapshots/after.json.gz" "$R/snapshots/compare.json"
cpu finalize "$PY" code/finalize.py
printf '%s GPU_FORMAL_COMPLETE ANALYSIS_PENDING_Q2_LOCK\n' "$(stamp)" >> "$S"
