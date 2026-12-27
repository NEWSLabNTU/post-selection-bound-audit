nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# CL1110 section 4 point 1: the tmux start of step B, rehearsed on 142's CPU inside the rehearsal folder only.  No GPU, no real training touched.
set -euo pipefail
umask 077
W=/tmp3/thsxw_cl1103_rehearsal_20261213
date -Is
nice -n 19 ionice -c 3 /usr/bin/python3 -I -S -B $W/stageb/test_stage_b_tmux_142.py read --exec $W/exec --work $W/cl1103_rehearsal_03 || true
pgrep -af thsxw_cl1103_rehearsal || echo no_rehearsal_process
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-160
date -Is
echo TEST_READ_DONE
