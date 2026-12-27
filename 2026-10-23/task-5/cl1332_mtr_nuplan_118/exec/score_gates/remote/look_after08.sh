nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader | sort -u); do
  echo "PID $p user=$(ps -o user= -p $p) etimes=$(ps -o etimes= -p $p) args=$(ps -o args= -p $p | cut -c1-140)"
done
echo "== readback"; cat $P/log/prod_s08_gpu1/readback.log | cut -c1-700
echo "== after"; cat $P/log/prod_s08_gpu1/after.log
echo "== compare"; ls -la $P/full_compare_s08 | tail -n +2
[ -f $P/full_compare_s08/FULL.out ] && tail -c 2500 $P/full_compare_s08/FULL.out
echo "== cause"; ls -la $P/cause_full_s08 | tail -n +2 | cut -c1-160
[ -f $P/cause_full_s08/RUN.log ] && tail -n 8 $P/cause_full_s08/RUN.log | cut -c1-600
ps -u thsxw -o pid,etimes,args | grep "[r]eadback_s08\|[a]fter_prod_s08\|[f]ull_compare_r2\|[d]iag_full_s08\|[r]un.sh" | cut -c1-160
echo AFTER08_END
