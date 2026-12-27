nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: is anything of mine still running after both cause runs
date -Is
ps -u thsxw -o pid,ppid,etime,rss,args | grep -E 'run\.sh|run_r2|run_r3|after07|diag_full|ledger_4090' | grep -v grep | cut -c1-120
echo "left above: none if empty"
free -m | sed -n 2p
echo READ_DONE
