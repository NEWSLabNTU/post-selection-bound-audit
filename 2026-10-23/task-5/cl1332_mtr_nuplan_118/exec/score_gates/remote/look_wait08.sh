nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
exec 2>/dev/null   # read only: have the 08 checks, their diagnosis and the 07 write-back ended?
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
tail -n 2 $P/log/checks_gpu1_s08_w2/chain.log
test -f $P/log/checks_gpu1_s08_w2/CHAIN_DONE && echo MARK_CHAIN_DONE
tail -n 2 $P/diag_64_s08_w2/RUN.log
grep -q DIAG_ALL_END $P/diag_64_s08_w2/RUN.log && echo MARK_DIAG_END
ps -u thsxw -o args | grep -q '[c]hain_checks_s08\|[r]un_diag_s08' || echo MARK_NO_08_PROCESS
tail -n 2 $P/score_gates_r2/writeback_r1/run.log
ps -u thsxw -o args | grep -q '[w]riteback_mtr.py\|[w]riteback_r1' || echo MARK_NO_WRITEBACK_PROCESS
grep -rh '^WRITEBACK {' $P/score_gates_r2/writeback_r1/ | cut -c1-900
echo LOOK_END
