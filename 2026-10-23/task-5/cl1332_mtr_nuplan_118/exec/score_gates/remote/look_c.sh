nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: T1/T2/T4, T3, cause, packing, write-back and seed-08 checks
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
date -Is; free -g | sed -n 2p
echo "== t124"; tail -qn 1 $G/t124_r1/run.txt | cut -c1-900; tail -n 2 $G/t124_r1/run.err | cut -c1-300
echo "== t3"; grep "t3 0\|END\|room" $G/t3_r1/run.log; grep -h "^T3 " $G/t3_r1/s0?.txt | cut -c1-3000; ls $G/t3_r1/s06 $G/t3_r1/s07 2>/dev/null | grep -c part_; grep -h "Error" $G/t3_r1/s0?/worker_*.err | sort | uniq -c | head -4
echo "== cause"; tail -n 1 $G/local_r1/cause_wait.log; tail -n 1 $G/local_r1/chain.log; ls $G/cause_r1/cause_s06 $G/cause_r1/cause_s07 | grep -c part_; grep -h "^B10_CAUSE" $G/local_r1/cause*_s0?.txt | cut -c1-1800; grep -h "Error" $G/cause_r1/cause_s0?/worker_*.err | sort | uniq -c | head -4
echo "== packing"; tail -n 3 $G/packing_r1/run2.log; tail -qn 1 $G/packing_r1/full_s0?.out | cut -c1-700; tail -qc 300 $G/packing_r1/full_s0?.err
echo "== writeback"; grep "writeback 07\|END\|not run" $G/writeback_r1/run.log; tail -n 1 $G/writeback_r1/s07.txt 2>/dev/null | cut -c1-1500
echo "== 08"; tail -n 5 $P/log/checks_gpu1_s08_w2/chain.log; tail -n 3 $P/log/checks_gpu0_s08_w2/chain.log; cat $P/log/checks_gpu0_s08_w2/K4_JUDGE.out 2>/dev/null; tail -n 4 $P/diag_64_s08_w2/RUN.log 2>/dev/null; cat $P/log/checks_gpu1_s08_w2/*.rc 2>/dev/null | tr '\n' ' '
echo; echo LOOK_DONE
