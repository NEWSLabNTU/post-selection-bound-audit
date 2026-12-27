nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: disks, sizes of my finished development ledgers, arrival of the seed-08 checkpoint, my processes.  Nothing of the held-out set is opened or listed.
date -Is
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "== disks"; df -B1 --output=target,size,used,avail /home/thsxw /home/thsxw/labdrive_home /tmp 2>&1
echo "== lab drive quota view"; timeout 20 df -h /home/thsxw/labdrive_home | tail -n 1
echo "== my local use"; timeout 60 du -s -B1 /home/thsxw/mtr_eval_118_20261212 2>/dev/null
L=/home/thsxw/labdrive_home/mtr_formal/nuplan
echo "== my nuplan folder"; timeout 20 ls -la $L | cut -c1-140
echo "== ledgers"; for d in $L/ledgers_4090_20261212/*/; do echo "$(basename $d) $(timeout 25 ls -l $d/w 2>/dev/null | awk '{s+=$5; n++} END {print n-1, s}')"; done
echo "== seed 08"; timeout 20 ls -la $L/20261008 2>&1 | cut -c1-140
free -m | sed -n 2p
ps -u thsxw -o pid,etime,rss,args | grep -E 'ledger|diag|run' | grep -v grep | cut -c1-110
timeout 5 bash -c 'echo > /dev/tcp/10.4.42.241/22' 2>/dev/null && echo "241 port 22 reachable from 118" || echo "241 port 22 not reachable from 118"
echo READ_DONE
