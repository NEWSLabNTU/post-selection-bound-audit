nvidia-smi -L
set -u
date -Ins
if nvidia-smi -i 0; then rc=0; else rc=$?; fi
printf 'GPU0_SELECTED_SMI_RC %s\n' "$rc"
if test -e /tmp3/thsxw_cl722_mtr_trial_20261128/trial_input_plan.json; then
    stat -c 'TRIAL_INPUT_PLAN_PRESENT bytes=%s inode=%i' /tmp3/thsxw_cl722_mtr_trial_20261128/trial_input_plan.json
else
    printf 'TRIAL_INPUT_PLAN_ABSENT\n'
fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
date -Ins
