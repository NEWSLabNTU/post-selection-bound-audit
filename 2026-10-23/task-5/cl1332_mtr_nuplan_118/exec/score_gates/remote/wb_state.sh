nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/score_gates_r2/writeback_r1 && ls -la | awk '{print $5,$6,$7,$8,$9}'; tail -n 4 run.log
ls $P/diag_64_s08_w2 | tr '\n' ' '; tail -n 5 $P/diag_64_s08_w2/RUN.log
tail -n 1 $P/score_gates_r2/map_ties_r3/run.out | cut -c1-3000
echo WB_END
