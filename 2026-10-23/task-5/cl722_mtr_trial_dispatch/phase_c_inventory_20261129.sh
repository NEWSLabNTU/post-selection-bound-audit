set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
printf 'PHASE_C_INVENTORY type bytes task_relative_path\n'
timeout 25s find . -xdev -newermt '2026-11-29T00:59:48+08:00' -printf '%y %s %P\n' | sort -k3
printf 'PHASE_C_ALLOCATOR_DIAGNOSTICS\n'
for file in trial_C1_stderr.log trial_C2_stderr.log trial_C3_stderr.log; do
    if [[ -f "$file" ]]; then
        printf 'PHASE_C_ALLOCATOR_LOG %s\n' "$file"
        grep -Ei 'expandable_segments|alloc_conf|allocator backend' "$file" || test "$?" -eq 1
    fi
done
date -Ins
