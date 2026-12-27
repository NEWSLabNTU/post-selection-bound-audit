nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# writes the pause mark of my own run folder of seed 06 (it stops before the next part), then reads memory
F=/home/thsxw/mtr_eval_118_20261212/prod_r1/cause_full_s06
test -e $F/STOP_AFTER_PART || echo "owner 2026-12-24: no third run as it is; 06 after 07" > $F/STOP_AFTER_PART
ls -la $F/STOP_AFTER_PART
for i in 1 2 3; do date -Is; ps -u thsxw -o pid,ppid,etime,rss,args --sort=-rss | grep diag_full | grep -v grep | cut -c1-90; free -m | sed -n 2p; sleep 5; done
echo READ_DONE
