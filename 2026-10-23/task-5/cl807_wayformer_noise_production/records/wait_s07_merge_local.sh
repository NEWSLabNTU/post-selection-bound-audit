#!/usr/bin/env bash
# CL807 seed 07: local background wait for the merge + S5 job started at 02:00:57 (#2228). Every 3 minutes, one read-only
# call of read_s07_merge_status_142.sh through the ssh142 wrapper. Exits when s5.exit or failed_step.txt is present, when
# merge.exit is non-zero, when a reading has no "=== date" block (call failed), or after 20 readings (1 h; no measured
# basis for the production merge time, so a cap exit only means read again). Writes only CL807_S07_MERGE_STATUS_NN_RAW.txt.
set -u
T5='D:/Codex/2026-10-23/task-5'
REC="$T5/cl807_wayformer_noise_production/records"
for i in $(seq 1 20); do
    sleep 180
    out=$(printf '%s/CL807_S07_MERGE_STATUS_%02d_RAW.txt' "$REC" "$i")
    PYTHONIOENCODING=utf-8 python "$T5/cl471_wayformer_training/remote/ssh142.py" 10.2.15.142 --script "$REC/read_s07_merge_status_142.sh" --timeout 120 > "$out" 2>&1
    line=$(grep -E '^=== (merge.exit|s5.exit|failed_step.txt):' "$out" | tr '\n' ' ')
    echo "reading $i $(date +%H:%M:%S) $line"
    if ! grep -q -E '^=== date' "$out"; then echo "status call failed; see $out"; exit 0; fi
    if grep -q -E '^=== (s5.exit|failed_step.txt): [^a]' "$out"; then echo "job ended; see $out"; exit 0; fi
    if grep -q -E '^=== merge.exit: [1-9]' "$out"; then echo "merge exited non-zero; see $out"; exit 0; fi
done
echo "cap of 20 readings reached"
