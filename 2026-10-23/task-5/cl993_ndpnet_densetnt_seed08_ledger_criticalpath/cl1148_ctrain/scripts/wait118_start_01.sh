nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: waits at most 10 minutes for both on-card start checks (or an end line) of the resumed run, then shows the log since the resume. No table or error value is printed.
F=/home/thsxw/cl1148_ctrain/full.log; since() { awk '/ WAIT_START resume /{s=""} {s=s $0 "\n"} END{printf "%s", s}' $F; }
for i in $(seq 60); do n=$(since | grep -c "STEP_EXIT start_check\|STEP_EXIT .*start_check"); [ "$n" -ge 2 ] && break; since | grep -q "ALL_END" && break; sleep 10; done
date -Is; since | cut -c1-330; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target / /mnt/renegade
