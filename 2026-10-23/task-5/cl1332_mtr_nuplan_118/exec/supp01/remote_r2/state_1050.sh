nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: progress of seed 07 alone, memory, waiter of seed 06
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
ps -u thsxw -o pid,ppid,etime,rss,args | grep -E 'run\.sh|run_r2|after07|diag_full' | grep -v grep | cut -c1-110
free -m | sed -n 2p
grep -E '^20' $P/cause_full_s07/RUN.log | tail -n 5
F=$(ls -t $P/cause_full_s07/PART_*.out | head -1); echo $F; tail -n 2 $F | cut -c1-200
tail -n 1 $P/cause_full_s06/AFTER07.log
echo READ_DONE
