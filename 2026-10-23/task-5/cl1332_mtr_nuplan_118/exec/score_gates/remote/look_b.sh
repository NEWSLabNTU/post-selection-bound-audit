nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: T3, cause, packing and seed-08 checks, a few lines each
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
date -Is
echo "== t3"; tail -n 5 $G/t3_r1/run.log; grep -h "^T3 " $G/t3_r1/s0?.txt | cut -c1-2600; grep -h Error $G/t3_r1/s0?/worker_*.err | sort | uniq -c | head -4
echo "== cause"; tail -n 2 $G/local_r1/cause_wait.log; tail -n 2 $G/local_r1/chain.log; ls $G/cause_r1/cause_s06 $G/cause_r1/cause_s07 | grep -c part_; grep -h "^B10_CAUSE" $G/local_r1/cause*_s0?.txt | cut -c1-1500; grep -h "Error" $G/cause_r1/cause_s0?/worker_*.err | sort | uniq -c | head -4
echo "== packing"; cat $G/packing_r1/run2.log | tail -n 3; tail -qn 1 $G/packing_r1/full_s0?.out | cut -c1-600; tail -qc 300 $G/packing_r1/full_s0?.err
echo "== 08"; tail -n 3 $P/log/checks_gpu1_s08_w2/chain.log; tail -n 5 $P/log/checks_gpu0_s08_w2/chain.log; cat $P/log/checks_gpu0_s08_w2/K4_JUDGE.out 2>/dev/null; cat $P/diag_64_s08_w2/RUN.log 2>/dev/null | tail -n 4
echo LOOK_DONE
