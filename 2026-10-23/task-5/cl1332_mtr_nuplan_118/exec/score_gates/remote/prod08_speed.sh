nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
cat $P/log/prod_s08_gpu1/chain.log $P/log/prod_s08_gpu1/readback.log $P/log/prod_s08_gpu1/after.log
for j in prod_formal_s08 prod_certificate_s08; do
  [ -f $P/log/prod_s08_gpu1/$j.out ] || continue
  echo "== $j"; tail -n 2 $P/log/prod_s08_gpu1/$j.out | cut -c1-500
  [ -s $P/log/prod_s08_gpu1/$j.err ] && tail -c 400 $P/log/prod_s08_gpu1/$j.err
  echo "local $(find $P/spool/$j -type f 2>/dev/null | wc -l) files $(du -sb $P/spool/$j 2>/dev/null | cut -f1) bytes; lab $(find $O/$j -type f 2>/dev/null | wc -l) files $(du -sb $O/$j 2>/dev/null | cut -f1) bytes"
  for w in $P/ctl/$j/worker_*.out; do echo "$(basename $w) $(wc -l < $w) lines: $(tail -n 1 $w | cut -c1-260)"; done
done
ps -u thsxw -o pid,etimes,args | grep "[c]hain_prod_s08\|[l]edger_4090_s08_pc.py supervise" | cut -c1-120
df -BG --output=avail,target /home/thsxw/labdrive_home $P | tail -2
echo SPEED_END
