nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: both cause runs of the slot order
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
cat $G/local_r1/cause_wait.log; tail -n 4 $G/local_r1/chain.log
for s in 06 07; do echo "== $s: $(ls $G/cause_r1/cause_s$s | grep -v worker | tr '\n' ' ') err $(cat $G/cause_r1/cause_s$s/worker_*.err 2>/dev/null | wc -c)"; tail -n 1 $G/cause_r1/cause_s$s/worker_00.out | cut -c1-300; grep -h "Error" $G/cause_r1/cause_s$s/worker_*.err 2>/dev/null | cut -c1-260 | sort | uniq -c | head -5; done
cat $G/local_r1/cause*_s0?.txt | cut -c1-1500
cat $G/packing_r1/run.log
echo CAUSE_LOOK_DONE
