# read-only: both cards and who is on them
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read u p m; do p=${p// /}; echo "$u $p $(stat -c %U /proc/$p) $m $(ps -o etime= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-160)"; done
tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/input_gates_console.txt
date '+%F %T %z'
