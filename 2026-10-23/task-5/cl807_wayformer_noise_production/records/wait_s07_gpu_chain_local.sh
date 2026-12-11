#!/usr/bin/env bash
# CL807 seed 07: local background wait for the GPU chain (zero -> rehearsal -> access) started 02:05:01 (#2231,
# pid 3467599). Every 15 minutes, one read-only call of read_s07_gpu_chain_status_142.sh through the ssh142 wrapper.
# Exits when exit.txt or failed_phase.txt is present, when a phase exit is non-zero, when a reading has no "=== date"
# block (call failed), or after 16 readings (4 h; no measured basis for the 07 chain time here, so a cap exit only means
# read again). Writes only CL807_S07_GPU_CHAIN_STATUS_NN_RAW.txt in this folder.
set -u
T5='D:/Codex/2026-10-23/task-5'
REC="$T5/cl807_wayformer_noise_production/records"
for i in $(seq 1 16); do
    sleep 900
    out=$(printf '%s/CL807_S07_GPU_CHAIN_STATUS_%02d_RAW.txt' "$REC" "$i")
    PYTHONIOENCODING=utf-8 python "$T5/cl471_wayformer_training/remote/ssh142.py" 10.2.15.142 --script "$REC/read_s07_gpu_chain_status_142.sh" --timeout 120 > "$out" 2>&1
    line=$(grep -E '^=== (zero_exit|rehearsal_exit|access_exit|failed_phase|exit)\.txt:' "$out" | tr '\n' ' ')
    echo "reading $i $(date +%H:%M:%S) $line"
    if ! grep -q -E '^=== date' "$out"; then echo "status call failed; see $out"; exit 0; fi
    if grep -q -E '^=== (exit|failed_phase)\.txt: [^a]' "$out"; then echo "chain ended; see $out"; exit 0; fi
    if grep -q -E '^=== (zero|rehearsal|access)_exit\.txt: [1-9]' "$out"; then echo "a phase exited non-zero; see $out"; exit 0; fi
done
echo "cap of 16 readings reached"
