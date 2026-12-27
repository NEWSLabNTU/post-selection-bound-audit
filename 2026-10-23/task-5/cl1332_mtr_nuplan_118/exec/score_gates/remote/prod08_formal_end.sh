nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cat $P/log/prod_s08_gpu1/chain.log
grep -v '"progress"' $P/log/prod_s08_gpu1/prod_formal_s08.out | cut -c1-900
grep '"progress"' $P/log/prod_s08_gpu1/prod_certificate_s08.out | tail -n 2
grep '"second_card"' $P/log/prod_s08_gpu1/prod_certificate_s08.out | cut -c1-600
wc -c $P/log/prod_s08_gpu1/*.err
echo FORMAL_END_READ
