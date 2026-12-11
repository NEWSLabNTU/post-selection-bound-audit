#!/bin/bash
# h_run_v1 GPU stage driver: run_stage.sh verify|formal
# SF and WF run serially in separate processes (both source packages are called Wayformer).
# nvidia-smi is recorded before and after every process; a non-idle GPU or a failure stops the stage.
set -u
R=/root/autodl-tmp/h_run_v1; PY=/root/autodl-tmp/envs/confirmation/bin/python; stage=$1
cd "$R" || exit 2
for m in SF WF; do
  ts=$(date -u +%Y%m%dT%H%M%SZ)
  { echo "# before $stage $m, UTC $ts"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_before_${stage}_${m}_${ts}.txt"
  if [ -n "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" ]; then echo "GPU has a compute process before $stage $m - stopping"; echo "STAGE $stage STOPPED (GPU busy) $(date -u +%FT%TZ)" >> logs/stage_status.txt; exit 3; fi
  PYTHONDONTWRITEBYTECODE=1 bash code/reg.sh "${stage}_${m}_${ts}.log" "$PY" code/h_forward.py "$m" "$stage"; rc=$?
  { echo "# after $stage $m rc=$rc, UTC $(date -u +%Y%m%dT%H%M%SZ)"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_after_${stage}_${m}_${ts}.txt"
  echo "$stage $m rc=$rc log=logs/${stage}_${m}_${ts}.log $(date -u +%FT%TZ)" >> logs/stage_status.txt
  if [ $rc -ne 0 ]; then echo "STAGE $stage STOPPED at $m rc=$rc $(date -u +%FT%TZ)" >> logs/stage_status.txt; exit 1; fi
done
echo "STAGE $stage DONE $(date -u +%FT%TZ)" >> logs/stage_status.txt
