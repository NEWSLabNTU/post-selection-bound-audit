set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
printf 'PHASE_C_C1_ALLOCATOR_DIAGNOSTIC\n'
grep -Ei 'expandable_segments|alloc_conf|allocator backend' trial_C1_stderr.log || test "$?" -eq 1
printf 'PHASE_C_C1_ALLOCATOR_CHECK_READ_COMPLETE\n'
