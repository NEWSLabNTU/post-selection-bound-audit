nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: is check D still running, and since when
echo "NOW $(date -Is)"; cat /home/thsxw/dense_s0pre118_20261213/checks/steps.txt
ps -u "$(id -un)" -o pid,etime,time,args | grep n0_landed | grep -v grep | cut -c1-160
grep WINDOW_DONE /home/thsxw/dense_s0pre118_20261213/checks.log | tail -2 | cut -c1-200
