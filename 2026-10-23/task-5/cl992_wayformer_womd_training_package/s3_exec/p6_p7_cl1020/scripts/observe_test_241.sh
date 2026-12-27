date '+%F %T %z'
nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "PROC $p $(ps -o user:20= -p $p) $m"; done
ls -l /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE
tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06/events.jsonl
ps -o pid,etimes,args -p 260014,1168751 | cut -c1-200
F=$(grep -o '"fit_exit": "[^"]*"' /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06.json | cut -d'"' -f4); echo "$F"; ls -ld "$(dirname "$F")"
ps -o pid,lstart,etimes -p 3628197
