nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
date -Is; J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; grep "RUN_START\|RUN_END\|COMPARE_EXIT\|FORMAL_EXIT\|JOB_END\|WAIT_MEMORY" $J/job.log | tail -4 | cut -c1-260; for d in $J/runs/a_*_t*/; do echo "$(basename $d) $(grep -c window_setup $d/timing.jsonl)"; done; tmux ls 2>&1
