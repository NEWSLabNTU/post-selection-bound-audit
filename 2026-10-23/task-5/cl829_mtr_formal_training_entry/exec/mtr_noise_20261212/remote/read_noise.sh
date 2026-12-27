nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
echo "== all inputs"; tail -n 3 $P/noise_all_r1/RUN.log
echo "== gpu rehearsal"; tail -n 40 $P/noise_r1/RUN.log 2>/dev/null
for f in $P/noise_r1/*.err.*; do test -s "$f" && { echo "ERR $f"; tail -n 5 "$f"; }; done
echo "== diag"; tail -n 60 $P/diag_03/RUN_DIAG.log 2>/dev/null
uptime
