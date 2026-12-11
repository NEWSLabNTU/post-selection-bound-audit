#!/bin/bash
# composition_run_v3 analysis (run separately, only after protocol/Q2_core_lock.md exists).
# Launch: setsid nohup bash code/analysis.sh > logs/analysis.out 2>&1 < /dev/null &
# Each model x role is analysed once with the frozen code; any failure stops; outputs are never overwritten.
set -u
R=/root/autodl-tmp/composition_run_v3
PY=/root/autodl-tmp/envs/confirmation/bin/python
cd "$R" || exit 2
S=logs/stage_status.txt
stamp() { date -u +%FT%TZ; }
printf '%s\tANALYSIS_DRIVER\tpid=%s ppid=%s\n' "$(stamp)" "$$" "$PPID" >> pids.tsv
stop() { printf '%s STOPPED stage=%s rc=%s\n' "$(stamp)" "$1" "$2" >> "$S"; exit 1; }
cpu() {
  name=$1; shift
  printf '%s STAGE %s RUNNING\n' "$(stamp)" "$name" >> "$S"
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
    nice -n 19 bash code/run.sh "$name" "$@"
  rc=$?; [ "$rc" -eq 0 ] || stop "$name" "$rc"
  printf '%s STAGE %s DONE\n' "$(stamp)" "$name" >> "$S"
}
cpu analysis_gate "$PY" code/analysis_precheck.py
for m in SF WF; do
  for role in main swap; do
    cpu "analysis_${m}_${role}" "$PY" analysis_code/analyze.py analyze --root "$R" --model "$m" --role "$role"
  done
done
printf '%s ANALYSIS_COMPLETE\n' "$(stamp)" >> "$S"
