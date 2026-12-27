nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only wait: until both cause runs have ended (at most 50 minutes), one line a minute with the free card memory
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
for n in $(seq 1 100); do
  a=0; for f in $G/cause_r1/cause_s06/SUMMARY.json $G/cause_r1/cause_s07/SUMMARY.json; do [ -e $f ] && a=$((a + 1)); done
  [ $a -eq 2 ] && break
  [ $((n % 4)) -eq 1 ] && echo "$(date +%T) done $a free1 $(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader) t3 $(ls $G/t3_r1/s06 $G/t3_r1/s07 2>/dev/null | grep -c part_) mem $(free -g | awk 'NR==2{print $7}')G"
  sleep 30
done
date -Is
grep -h "^B10_CAUSE" $G/local_r1/cause*_s0?.txt | cut -c1-2500
grep -h "Error" $G/cause_r1/cause_s0?/worker_*.err | sort | uniq -c | head -4
grep -h "^T3 " $G/t3_r1/s0?.txt | cut -c1-3200
echo WAIT_DONE
