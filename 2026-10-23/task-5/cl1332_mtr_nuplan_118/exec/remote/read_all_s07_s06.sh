nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: state of the seed-07 production, its read-back, and of the two waiting full comparisons (07, then 06)
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s07_gpu1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
date -Is
df -BG --output=avail,target /home/thsxw/labdrive_home $P | tail -2
echo "== chain"; cat $L/chain.log
for J in prod_formal_s07 prod_certificate_s07; do
  echo "== $J"
  if [ -f $L/$J.out ]; then grep '"event": "progress"' $L/$J.out | tail -n 2 | cut -c1-200; grep '^RESULT ' $L/$J.out | cut -c1-900; fi
  if [ -s $L/$J.err ]; then echo "-- err"; tail -c 500 $L/$J.err; fi
  if [ -f $L/$J.rc ]; then echo "rc $(cat $L/$J.rc)"; fi
  if [ -f $O/$J/RESULT.json ]; then sha256sum $O/$J/RESULT.json $O/$J/LEDGER.jsonl $O/$J/HEADER.json; fi
done
echo "== read-back"; cat $L/readback.log 2>/dev/null; cat $L/READBACK_*.out 2>/dev/null | cut -c1-900
for s in 07 06; do
  echo "== full comparison $s"; cat $P/full_compare_s$s/run_full_s$s.log
  ls $P/full_compare_s$s/FULL_*.json > /dev/null 2>&1 && sha256sum $P/full_compare_s$s/FULL_*.json
done
echo "== processes"
ps -u thsxw -o pid,etime,args | grep '[c]hain_prod_s07\|[r]eadback_s07\|[l]edger_4090_s07_pc.py supervise\|[r]un_full_s0' | cut -c1-150
echo READ_END
