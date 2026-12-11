#!/usr/bin/env bash
# CL807 seed 08: local background wait for the 8 CPU shards. Every 30 minutes, one read-only status call through the
# ssh142 wrapper (read_s08_shards_status_142.sh, which also records the MTR ratio to B0). Exits when all 8 shards have
# an exit file, when any shard exit is non-zero, or after 14 readings (7 h; basis: the eight 07 shards went from 451 to
# 1739 production windows between their 20:59 and 22:59 readings, about 4.5 h for 2915; margin for sharing the CPU). Writes only CL807_S08_SHARDS_STATUS_NN_RAW.txt in this folder.
set -u
T5='D:/Codex/2026-10-23/task-5'
REC="$T5/cl807_wayformer_noise_production/records"
for i in $(seq 2 15); do
    sleep 1800
    out=$(printf '%s/CL807_S08_SHARDS_STATUS_%02d_RAW.txt' "$REC" "$i")
    python "$T5/cl471_wayformer_training/remote/ssh142.py" 10.2.15.142 --script "$REC/read_s08_shards_status_142.sh" --timeout 120 > "$out" 2>&1
    exited=$(grep -c -E '^=== shard_k[0-7]_of_8 pid=[0-9]+ exit=[0-9]+' "$out")
    records=$(grep -o '"records": {[^}]*}' "$out")
    echo "reading $i $(date +%H:%M:%S) exited=$exited $records"
    if grep -q -E '^=== shard_k[0-7]_of_8 pid=[0-9]+ exit=[1-9]' "$out"; then
        echo "a shard exited non-zero; see $out"
        exit 0
    fi
    if [ "$exited" -ge 8 ]; then
        echo "all 8 shards exited; see $out"
        exit 0
    fi
done
echo "cap of 14 readings reached"
