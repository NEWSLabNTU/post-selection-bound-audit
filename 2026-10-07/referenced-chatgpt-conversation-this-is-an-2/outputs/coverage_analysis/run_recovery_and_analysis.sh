#!/usr/bin/env bash
# Original selector rerun explicitly authorized on 2026-10-07. Keep original artifacts.
set -u
cd /root/autodl-tmp
job=/root/autodl-tmp/coverage_diagnostics_v1
capture=/root/autodl-tmp/coverage_multiseed_v3_recovery_v1
py=/root/autodl-tmp/envs/confirmation/bin/python

if [ -e "$capture" ]; then
  echo "Recovery folder already exists; refusing to overwrite or start a duplicate."
  exit 2
fi

printf 'running\n' > "$job/recovery_training.exitcode"
CUDA_VISIBLE_DEVICES=0 PYTHONPATH=/root/autodl-tmp "$py" -u "$job/run_coverage_multiseed_v3_capture.py" > "$job/recovery_training.log" 2>&1
training_code=$?
printf '%s\n' "$training_code" > "$job/recovery_training.exitcode"
if [ "$training_code" -ne 0 ]; then
  exit "$training_code"
fi

"$py" -u "$job/analyze_coverage.py" \
  --rows "$capture/rows.json" \
  --reference-summary /root/autodl-tmp/coverage_multiseed_v3_summary.json \
  --out "$job/full_report_v1" > "$job/recovery_analysis.log" 2>&1
analysis_code=$?
printf '%s\n' "$analysis_code" > "$job/recovery_analysis.exitcode"
exit "$analysis_code"
