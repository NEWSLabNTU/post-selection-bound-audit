#!/usr/bin/env bash
# CL807 seed 08, dispatch 46d78c38 section 1 step 4 and plan 99f6dbe6 rows S5: after all 8 CPU shards have exited 0,
# start one detached job in s08_gates_r1 that runs `cpu-merge 8 --scopes both` (seed 06's CPU launcher settings) and,
# only if the merge exits 0, `tools/s5_compare.py` against seed 06's receipts in r4_scopefix_a03/records (read-only).
# Writes: launch/merge/ (pid, stdout/stderr/exit of each step) and whatever cpu-merge writes in the gate root.
# Refuses unless: 8 exit files all 0, 8 DONE files, 2915 production + 5 rehearsal records, no temporary record,
# /tmp3 >= 1 TB, no launch/merge yet, no live shard process, no 18 receipts yet.
set -eu
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
wave='df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s08.py"
old='/tmp3/thsxw_wf/cl807/r4_scopefix_a03/records'
echo "=== date"; date -Iseconds
printf '%s  %s\n' "$wave" "$root/WAVE.json" \
    '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741' "$entry" \
    '51e3ff71084bb406c664800c0d54de79cfccf268ac571ff92c7cab51688d1ba5' "$root/tools/s5_compare.py" | sha256sum -c
for k in 0 1 2 3 4 5 6 7; do
    test "$(cat "$root/launch/shard_k${k}_of_8/exit.txt")" = 0
    test -e "$root/cpu_shards/DONE_both_k${k}_of_8.json"
done
if ps -u thsxw -o args | grep -F 'cpu-shard' | grep -F 's08_gates_r1' | grep -v -q -F 'grep'; then
    echo "a shard process is still alive"; exit 3
fi
test "$(ls "$root/cpu_windows" | grep -c '^production_')" = 2915
test "$(ls "$root/cpu_windows" | grep -c '^rehearsal_')" = 5
test "$(ls -A "$root/cpu_windows" | grep -c '^\.')" = 0
test ! -e "$root/launch/merge"
test ! -e "$root/records/production_RECON.json"
free=$(df -B1 --output=avail "$root" | tail -n 1)
test "$free" -ge 1000000000000
test -d "$old"
trace="$root/launch/merge"
mkdir "$trace"
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    date -Iseconds > "$4/merge.start"
    /usr/bin/nice -n 15 /usr/bin/ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" cpu-merge 8 --scopes both > "$4/merge.stdout" 2> "$4/merge.stderr"
    rc=$?
    printf "%s\n" "$rc" > "$4/merge.exit"
    date -Iseconds > "$4/merge.end"
    if test "$rc" -ne 0; then printf "merge\n" > "$4/failed_step.txt"; exit "$rc"; fi
    /home/thsxw/cl464/venv310/bin/python -B "$2/tools/s5_compare.py" "$2" "$5" > "$4/s5.stdout" 2> "$4/s5.stderr"
    rc=$?
    printf "%s\n" "$rc" > "$4/s5.exit"
    date -Iseconds > "$4/s5.end"
    if test "$rc" -ne 0; then printf "s5\n" > "$4/failed_step.txt"; fi
    exit "$rc"
' cl807_s08_merge "$entry" "$root" "$wave" "$trace" "$old" </dev/null > "$trace/job.stdout" 2> "$trace/job.stderr" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
printf 'CL807_S08_MERGE_STARTED pid=%s started=%s free=%s\n' "$pid" "$(date -Iseconds)" "$free"
sleep 3
ps -o pid,ppid,stat,etimes,rss,args --ppid "$pid" | cut -c1-220
