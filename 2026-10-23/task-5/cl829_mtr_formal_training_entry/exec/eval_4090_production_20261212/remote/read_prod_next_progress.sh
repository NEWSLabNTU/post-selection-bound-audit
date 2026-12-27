nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: wait up to 110 s for the next status line of the formal ledger of seed 06
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
F=$P/log/prod_s06_gpu1/prod_formal_s06.out
for i in $(seq 1 11); do
  n=$(grep -c '"event": "progress"' $F)
  test "$n" -ge 2 && break
  sleep 10
done
date -Is
grep '"event": "progress"' $F | tail -n 3
cat $P/log/prod_s06_gpu1/chain.log
echo READ_DONE
