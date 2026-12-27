nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: packing, slot-order and cause runs of 06 and 07, checks of 08, on a few lines
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
date -Is; free -g | sed -n 2p
echo "== packing"; cat $G/packing_r1/run.log | cut -c1-300; tail -n 1 $G/packing_r1/s0?.out 2>/dev/null | cut -c1-700; tail -c 400 $G/packing_r1/s0?.err 2>/dev/null
echo "== local"; cat $G/local_r1/chain.log | cut -c1-200; grep -v smoke $G/chain.log | tail -n 6 | cut -c1-200
echo "== 08"; cat $P/log/checks_gpu1_s08_w2/chain.log $P/log/checks_gpu0_s08_w2/chain.log | cut -c1-200; grep -h "^CMP " $P/log/checks_gpu?_s08_w2/cmp/*.out 2>/dev/null | cut -c1-420; cat $P/log/checks_gpu0_s08_w2/K4_JUDGE.out 2>/dev/null
echo LOOK_DONE
