nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s06_gpu1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
df -BG --output=avail,target /home/thsxw/labdrive_home $P | tail -2
cat $L/chain.log
for J in prod_formal_s06 prod_certificate_s06; do
  echo "== $J"
  if [ -f $L/$J.out ]; then tail -n 3 $L/$J.out | cut -c1-700; echo "-- err"; tail -c 500 $L/$J.err; fi
  if [ -f $L/$J.rc ]; then echo "rc $(cat $L/$J.rc)"; fi
  if [ -f $O/$J/RESULT.json ]; then sha256sum $O/$J/RESULT.json $O/$J/LEDGER.jsonl $O/$J/HEADER.json; fi
done
ps -eo pid,etimes,args | grep 'chain_prod.sh\|ledger_4090_r2.py supervise' | grep -v grep | cut -c1-200
echo READ_DONE
