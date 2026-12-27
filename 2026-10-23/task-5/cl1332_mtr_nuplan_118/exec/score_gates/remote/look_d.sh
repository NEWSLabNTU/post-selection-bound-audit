nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: neighbour test, cause, T3, packing, write-back, seed-08 checks
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
for n in $(seq 1 ${WAITS:-6}); do grep -q "geometry 06 rc" $G/near_r1/run.log && break; sleep 8; done
date -Is; free -g | sed -n 2p
echo "== near"; grep -v SELFTEST $G/near_r1/run.log; grep -h "^NEIGHBOURS" $G/near_r1/geo.txt $G/near_r1/fwd_s0?.txt | cut -c1-1500; grep -h "^B10_NEIGHBOURS" $G/near_r1/judge_s0?.txt | cut -c1-2200; grep -h "Error" $G/near_r1/*/worker_*.err | sort | uniq -c | head -4
echo "== cause"; ls $G/cause_r1/cause_s06 $G/cause_r1/cause_s07 | grep -c part_; grep -h "^B10_CAUSE" $G/local_r1/cause*_s0?.txt | cut -c1-1800; grep -h "Error" $G/cause_r1/cause_s0?/worker_*.err | sort | uniq -c | head -4
echo "== t3"; grep "t3 0\|END\|room" $G/t3_r1/run.log; grep -h "^T3 " $G/t3_r1/s0?.txt | cut -c1-3000; ls $G/t3_r1/s06 $G/t3_r1/s07 2>/dev/null | grep -c part_; grep -h "Error" $G/t3_r1/s0?/worker_*.err | sort | uniq -c | head -4
echo "== packing"; tail -n 2 $G/packing_r1/run2.log; tail -qn 1 $G/packing_r1/full_s0?.out | cut -c1-700; tail -qc 300 $G/packing_r1/full_s0?.err
echo "== writeback"; grep "writeback 07\|END\|not run" $G/writeback_r1/run.log; tail -n 1 $G/writeback_r1/s07.txt 2>/dev/null | cut -c1-1500
echo "== 08"; tail -n 4 $P/log/checks_gpu1_s08_w2/chain.log; tail -n 2 $P/log/checks_gpu0_s08_w2/chain.log; cat $P/log/checks_gpu0_s08_w2/K4_JUDGE.out 2>/dev/null; tail -n 3 $P/diag_64_s08_w2/RUN.log 2>/dev/null; for f in $P/log/checks_gpu1_s08_w2/*.rc; do echo "$(basename $f) $(cat $f)"; done | tr '\n' ';'
echo; echo LOOK_DONE
