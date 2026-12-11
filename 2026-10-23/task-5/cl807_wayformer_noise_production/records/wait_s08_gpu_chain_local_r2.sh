#!/usr/bin/env bash
# CL807 seed 08: local background wait for the GPU chain (zero -> rehearsal -> access) started 10:23:32 (#2258,
# pid 988286). Reading 00 comes 5 minutes after the start, for the owner's "confirm a normal start" check; it exits
# after reading 00 so that the session can confirm. Started again with argument "long", it reads every 15 minutes. It
# exits when exit.txt or failed_phase.txt is present, when a phase exit is non-zero, when a reading has no "=== date"
# block (call failed), or after 20 readings (5 h; basis: seed 07's chain took 3 h 44 min, 02:05:01-05:48:50).
# Writes only CL807_S08_GPU_CHAIN_STATUS_NN_RAW.txt in this folder.
# r2 (11:35): same readings; "long START" numbers files from START, because the first long wait died at a session
# restart after reading 03 and a manual reading 04 was taken; r1 is kept unchanged.
set -u
T5='D:/Codex/2026-10-23/task-5'
REC="$T5/cl807_wayformer_noise_production/records"
read_one() {
    out=$(printf '%s/CL807_S08_GPU_CHAIN_STATUS_%02d_RAW.txt' "$REC" "$1")
    test ! -e "$out" || { echo "exists: $out"; exit 0; }
    PYTHONIOENCODING=utf-8 python "$T5/cl471_wayformer_training/remote/ssh142.py" 10.2.15.142 --script "$REC/read_s08_gpu_chain_status_142.sh" --timeout 120 > "$out" 2>&1
    line=$(grep -E '^=== (zero_exit|rehearsal_exit|access_exit|failed_phase|exit)\.txt:' "$out" | tr '\n' ' ')
    rows=$(grep -E '^[0-9]+ (production|rehearsal)_(R|V)_windows\.jsonl' "$out" | tr '\n' ' ')
    echo "reading $1 $(date +%H:%M:%S) $line $rows"
    if ! grep -q -E '^=== date' "$out"; then echo "status call failed; see $out"; exit 0; fi
    if grep -q -E '^=== (exit|failed_phase)\.txt: [^a]' "$out"; then echo "chain ended; see $out"; exit 0; fi
    if grep -q -E '^=== (zero|rehearsal|access)_exit\.txt: [1-9]' "$out"; then echo "a phase exited non-zero; see $out"; exit 0; fi
}
if [ "${1:-}" != long ]; then
    sleep 300
    read_one 0
    echo "first reading done"
    exit 0
fi
START=${2:?start index required}
for i in $(seq "$START" $((START + 19))); do
    sleep 900
    read_one "$i"
done
echo "cap of 20 readings reached"
