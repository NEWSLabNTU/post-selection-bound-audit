nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL739 supplement 13, section 2 item 2: read-only.  Lists this account's processes whose command line contains
# s07_watchdog.  Writes nothing, signals nothing.
date -Iseconds
echo "account $(id -un)"
ps -u "$(id -un)" -o pid=,lstart=,etime=,args= | grep -E 's07_watchdo[g]' | cut -c1-300
echo "s07_watchdog_processes $(ps -u "$(id -un)" -o args= | grep -cE 's07_watchdo[g]')"
date -Iseconds
echo === end
