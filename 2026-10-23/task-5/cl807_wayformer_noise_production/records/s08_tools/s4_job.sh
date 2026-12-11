#!/usr/bin/env bash
# CL807 seed 08, dispatch 46d78c38 section 3: the S4 rehearsal-scope equivalence job, plus the integrated S1/S6 cases.
# Started detached by start_s08_s4_142.sh; writes only below the test root. Environment as seed 06's CPU launcher.
# Order: r3 record test on 142; shards 0 and 1 of 2 (rehearsal) and the single-process reference in parallel;
# merge of 2; a restart run (cpu-shard 0 1) after a planted temporary file; s4_compare.py.
set -u
T=/tmp3/thsxw_wf/cl807/s08_shard_test_r1
WAVE_SHA=$1
OUT=$T/s4
PY=/home/thsxw/cl464/venv310/bin/python
ENTRY=$T/bundle/cl807_wayformer_noise_production/code/run_cl807_s08.py
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$T/tmp" TEMP="$T/tmp" TMP="$T/tmp"
export XDG_CACHE_HOME="$T/cache" TORCH_HOME="$T/cache/torch" MPLCONFIGDIR="$T/cache/matplotlib" CUDA_CACHE_PATH="$T/cache/cuda"
export PYTHONPATH="$T/bundle/cl471_wayformer_training/cl787_stage_a:$T/bundle/cl788_wayformer_ledger_stage_b/code"

step() {
    local name=$1
    shift
    date -Iseconds > "$OUT/$name.start"
    /usr/bin/nice -n 15 /usr/bin/ionice -c 3 "$@" > "$OUT/$name.stdout" 2> "$OUT/$name.stderr"
    local rc=$?
    printf '%s\n' "$rc" > "$OUT/$name.rc"
    date -Iseconds > "$OUT/$name.end"
    return "$rc"
}

free=$(df -B1 --output=avail "$T" | tail -n 1)
if [ "$free" -lt 1000000000000 ]; then
    echo "below the 1 TB floor: $free" > "$OUT/JOB_REFUSED.txt"
    exit 3
fi

step r3_test "$PY" -B "$T/tools/test_cl807_shard_records_r3.py" "$T/tmp" --t5 "$T/bundle"

step shard_k0_of_2 "$PY" -B "$ENTRY" "$T" "$WAVE_SHA" cpu-shard 0 2 --scopes rehearsal &
p0=$!
step shard_k1_of_2 "$PY" -B "$ENTRY" "$T" "$WAVE_SHA" cpu-shard 1 2 --scopes rehearsal &
p1=$!
step single "$PY" -B "$T/tools/s4_single_reference.py" "$T" "$WAVE_SHA" &
ps=$!
wait "$p0"; r0=$?
wait "$p1"; r1=$?
wait "$ps"; rs=$?

merge_rc=skipped
rr=skipped
rc_compare=skipped
if [ "$r0" = 0 ] && [ "$r1" = 0 ]; then
    step merge_2 "$PY" -B "$ENTRY" "$T" "$WAVE_SHA" cpu-merge 2 --scopes rehearsal
    merge_rc=$?
fi
if [ "$merge_rc" = 0 ]; then
    printf '{"partial":' > "$T/cpu_windows/.rehearsal_77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16.json.4242.tmp"
    step restart_k0_of_1 "$PY" -B "$ENTRY" "$T" "$WAVE_SHA" cpu-shard 0 1 --scopes rehearsal
    rr=$?
fi
if [ "$merge_rc" = 0 ] && [ "$rs" = 0 ] && [ "$rr" = 0 ]; then
    step compare "$PY" -B "$T/tools/s4_compare.py" "$T"
    rc_compare=$?
fi
printf '{"r3_test":"%s","shard_k0_of_2":"%s","shard_k1_of_2":"%s","single":"%s","merge_2":"%s","restart_k0_of_1":"%s","compare":"%s","end":"%s"}\n' \
    "$(cat "$OUT/r3_test.rc")" "$r0" "$r1" "$rs" "$merge_rc" "$rr" "$rc_compare" "$(date -Iseconds)" > "$OUT/JOB_DONE.json"
