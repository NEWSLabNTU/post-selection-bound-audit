nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: my neighbour-test queue and the cause runs
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
date -Is; free -g | sed -n 2p
ls $G/near_r1; echo "-- run"; cat $G/near_r1/run.log; echo "-- run2"; cat $G/near_r1/run2.log
ps -u "$(id -u)" -o pid,etimes,args | grep "near_r1\|run2.sh\|neighbours.py" | grep -v grep | cut -c1-150
grep -h "^NEIGHBOURS {" $G/near_r1/geo.txt $G/near_r1/f2_s0?.txt 2>/dev/null | cut -c1-1500; grep -h "^B10_NEIGHBOURS" $G/near_r1/j2_s0?.txt 2>/dev/null | cut -c1-2500
grep -h "^B10_CAUSE" $G/local_r1/cause*_s0?.txt | cut -c1-1900
ls -la $G/cause_r1/cause_s06 $G/cause_r1/cause_s07 | grep "part_\|SUMM\|ROWS"
grep -h "Error" $G/near_r1/*/worker_*.err $G/cause_r1/cause_s0?/worker_*.err | sort | uniq -c | head
tail -n 2 $P/log/checks_gpu1_s08_w2/chain.log
echo LOOK_DONE
