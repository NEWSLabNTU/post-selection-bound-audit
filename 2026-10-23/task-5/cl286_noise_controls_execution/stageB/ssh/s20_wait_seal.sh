# CL286 s20: wait (read-only, up to ~5 h) until stage.rc records end= or stopped=, then print status.
W=/home/thsxw/cl131/cl286_noise_controls_execution; G=$W/stageB/gates; RC=$G/stage.rc
i=0; while [ $i -lt 890 ]; do grep -qE '^end=|^stopped=' $RC && break; sleep 20; i=$((i+1)); done
date -Ins; cat $RC
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
ls -l $G | cut -c1-160
ps -eo pid,etime,args | grep -E "run_stageB|cl286_" | grep -v grep | cut -c1-140
df -B1 /home | tail -1
echo === end
