set -u
# CL1017-07 read-only status of the own 133 runtime directory, the card and the own processes. No writes.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
echo == own logs; for f in "$D"/*.log; do [ -f "$f" ] && { echo "-- $f"; grep -vE 'UserWarning|IntTensor' "$f" | tail -n 12 | cut -c1-400; }; done
echo == gpu; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$p,$m,$o"; done
echo == own python; ps -u thsxw -o pid=,etime=,args= | grep -E 'python|stage_inner|tar |cp ' | grep -v grep | cut -c1-200
echo == df; df -B1 --output=target,avail /var/tmp /mnt/p5plus | tail -n 2
echo CL1017_07_STATUS_END
