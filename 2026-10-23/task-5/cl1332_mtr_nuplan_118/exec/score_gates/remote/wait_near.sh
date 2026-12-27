nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: ends when a neighbour judgement appears that was not there at the start, or after about 53 min
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
A=$(ls $G/near_r1/J2_s0?.json 2> /dev/null | wc -l)
for n in $(seq 1 106); do
  B=$(ls $G/near_r1/J2_s0?.json 2> /dev/null | wc -l)
  [ "$B" -gt "$A" ] && break
  grep -q "judge 07\|program digest\|not run in" $G/near_r1/run2.log && break
  [ $((n % 10)) = 1 ] && echo "$(date +%T) judged $B; $(tail -n 1 $P/log/checks_gpu1_s08_w2/chain.log); free1 $(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader)"
  sleep 30
done
date -Is
grep -v SELF $G/near_r1/run2.log
grep -h "^NEIGHBOURS {" $G/near_r1/f2_s0?.txt | cut -c1-1600
grep -h "^B10_NEIGHBOURS" $G/near_r1/j2_s0?.txt | cut -c1-3000
grep -h "Error" $G/near_r1/f2_s0?/worker_*.err $G/near_r1/f2_s0?.err $G/near_r1/j2_s0?.err | sort | uniq -c | head
grep "t3 0\|END" $G/t3_r1/run.log; grep -h "^T3 " $G/t3_r1/s0?.txt | cut -c1-3000
tail -qn 1 $G/packing_r1/full_s0?.out | cut -c1-900
echo WAIT_DONE
