nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
tail -n 3 $P/diag_64_s08_w2/RUN.log
tail -n 1 $P/diag_64_s08_w2/DIAG_K6a.*.out 2>/dev/null | cut -c1-200
ls $P/jobs/checks_gpu1_s08/gpu1_originals_s08.json
tail -n 2 $P/score_gates_r2/writeback_r1/run.log $P/score_gates_r2/writeback_r2/run.log
echo D8_END
