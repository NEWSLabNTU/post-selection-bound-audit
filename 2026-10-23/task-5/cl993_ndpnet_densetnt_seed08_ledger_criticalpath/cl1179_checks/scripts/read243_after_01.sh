nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: what the start script of 12:39 left, whether it still runs, the repeat job
date -Is; J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; ls -la --time-style=full-iso $J/after; cat $J/after/after.log 2>/dev/null; tmux ls; ps -u "$USER" -o pid,ppid,lstart,etime,args | grep -E "per_window|compare_formal|after243|n0_ledger" | grep -v grep | cut -c1-230; tail -4 $J/job.log | cut -c1-200; df -h /mnt/disk1 /home | cat
