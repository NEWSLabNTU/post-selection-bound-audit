nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118, read only.
J=/home/thsxw/cl1147_118_abd; echo "NOW $(date -Is)"; tmux ls; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
grep -E "WAIT_START|NOT_STARTED|ZERO_JOB|DRYRUN_EXIT|LANE_|START_CHECK|COMPARE_EXIT|ITEM|RUN_END|LOW_SPACE|WAIT_CARD|YIELD|ALL_END" "$J/job.log" | cut -c1-260 | tail -60; ls "$J"
