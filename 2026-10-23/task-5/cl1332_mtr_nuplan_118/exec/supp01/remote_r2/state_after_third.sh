nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: what is left of my runs after the third attempt of seed 06
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
echo "== mine"; ps -u thsxw -o pid,ppid,etime,rss,args | grep -E 'run\.sh|run_r2|after07|diag_full' | grep -v grep | cut -c1-130
echo "== 06"; tail -n 6 $P/cause_full_s06/RUN.log | cut -c1-170; ls -la $P/cause_full_s06 | grep -E 'DIAG64|STOP|RUN|AFTER'; cat $P/cause_full_s06/AFTER07.log
echo "== 07"; tail -n 4 $P/cause_full_s07/RUN.log | cut -c1-170
echo "== memory"; free -m | head -n 3; grep oom_kill /proc/vmstat; for d in user.slice user.slice/user-1000090.slice; do echo "$d $(tr '\n' ' ' < /sys/fs/cgroup/$d/memory.events)"; done
echo READ_DONE
