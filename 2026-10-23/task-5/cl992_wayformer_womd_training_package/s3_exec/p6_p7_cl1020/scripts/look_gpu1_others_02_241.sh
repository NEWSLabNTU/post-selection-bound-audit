nvidia-smi --query-gpu=index,uuid,memory.total,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid,user,lstart -p $p | tail -1; done
tail -n 3 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06_x/decisions.jsonl
date '+%F %T %z'
