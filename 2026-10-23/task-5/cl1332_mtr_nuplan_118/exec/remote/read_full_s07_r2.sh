nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: wait up to 100 minutes for the end of both formal-against-certificate comparisons (seed 07, then 06), then print them with the end state of seed 07
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s07_gpu1
for i in $(seq 1 600); do grep -q 'FULL_EXIT\|FULL_NOT_RUN' $P/full_compare_s06/run_full_s06.log && break; sleep 10; done
date -Is
echo "== chain"; cat $L/chain.log
echo "== results"; grep -h '^RESULT ' $L/prod_*.out | cut -c1-900
echo "== read-back"; cat $L/readback.log; cat $L/READBACK_*.out 2>/dev/null | cut -c1-900
for s in 07 06; do echo "== full comparison $s"; cat $P/full_compare_s$s/run_full_s$s.log; sha256sum $P/full_compare_s$s/FULL_*.json; done
ps -u thsxw -o pid,etime,args | grep '[r]un_full_s0\|[f]ull_compare_r2' | cut -c1-150
echo READ_END
