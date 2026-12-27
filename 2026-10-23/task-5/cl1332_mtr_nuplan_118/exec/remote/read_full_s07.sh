nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: wait up to 60 minutes for the end of the formal-against-certificate comparison of seed 07, then print it with the end state of both ledgers
D=/home/thsxw/mtr_eval_118_20261212/prod_r1/full_compare_s07
L=/home/thsxw/mtr_eval_118_20261212/prod_r1/log/prod_s07_gpu1
for i in $(seq 1 360); do grep -q 'FULL_EXIT\|FULL_NOT_RUN' $D/run_full_s07.log && break; sleep 10; done
date -Is
echo "== chain"; cat $L/chain.log
echo "== results"; grep -h '^RESULT ' $L/prod_*.out | cut -c1-900
echo "== read-back"; cat $L/readback.log; cat $L/READBACK_*.out 2>/dev/null | cut -c1-900
echo "== full comparison"; cat $D/run_full_s07.log; sha256sum $D/*.json
ps -u thsxw -o pid,etime,args | grep '[r]un_full_s07\|[f]ull_compare_r2' | cut -c1-150
echo READ_END
