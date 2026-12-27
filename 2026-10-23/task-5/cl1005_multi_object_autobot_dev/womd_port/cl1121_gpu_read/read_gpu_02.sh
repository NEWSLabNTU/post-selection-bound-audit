while [ "$(date +%s)" -lt "$(date -d '2026-12-13T23:07:40+08:00' +%s)" ]; do sleep 5; done
date -Iseconds; hostname; uptime
echo "== cards"; nvidia-smi --query-gpu=index,name,uuid,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
for g in 0 1; do echo "== card $g processes"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i $g | while IFS=, read p m; do echo "pid=$p mem_mib=$m user=$(ps -o user:20= -p $p) ppid=$(ps -o ppid= -p $p) start=$(ps -o lstart= -p $p) elapsed=$(ps -o etime= -p $p) state=$(ps -o stat= -p $p)"; echo "   cmd=$(ps -ww -o args= -p $p)"; done; done
echo "== tmux"; tmux ls 2>&1
echo "== this account's python jobs"; ps -u thsxw -ww -o pid,ppid,lstart,etime,args | grep -e python -e wmo_ | grep -v grep | cut -c1-420
echo "== ram/disk"; free -g | sed -n 2p; df -h /home /mnt/evo | tail -2
echo "=== read end"
echo "== current segment"; tail -n 2 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/console_02_positive.txt; tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/events.jsonl
