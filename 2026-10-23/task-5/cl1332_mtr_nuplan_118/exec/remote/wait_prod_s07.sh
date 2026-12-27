nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: wait up to 170 minutes for the end of the chain and of the read-back, then print what read_prod_s07.sh prints
for i in $(seq 1 340); do grep -q "prod_certificate_s07 \(READBACK_EXIT\|NOT_READ_BACK\)" /home/thsxw/mtr_eval_118_20261212/prod_r1/log/prod_s07_gpu1/readback.log 2>/dev/null && break; grep -q CHAIN_STOPPED /home/thsxw/mtr_eval_118_20261212/prod_r1/log/prod_s07_gpu1/chain.log && break; sleep 30; done
# read only: state of the two production ledgers of seed 07 and their read-back
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s07_gpu1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
date -Is
df -BG --output=avail,target /home/thsxw/labdrive_home $P | tail -2
echo "== chain"; cat $L/chain.log
for J in prod_formal_s07 prod_certificate_s07; do
  echo "== $J"
  if [ -f $L/$J.out ]; then tail -n 3 $L/$J.out | cut -c1-900; fi
  if [ -s $L/$J.err ]; then echo "-- err"; tail -c 500 $L/$J.err; fi
  if [ -f $L/$J.rc ]; then echo "rc $(cat $L/$J.rc)"; fi
  if [ -f $O/$J/RESULT.json ]; then sha256sum $O/$J/RESULT.json $O/$J/LEDGER.jsonl $O/$J/HEADER.json; fi
done
echo "== read-back"; cat $L/readback.log 2>/dev/null; cat $L/READBACK_*.out 2>/dev/null | cut -c1-900
grep -h lab_drive_wait $P/ctl/prod_*_s07/worker_*.out 2>/dev/null | tail -n 3 | cut -c1-300
ps -u thsxw -o pid,etime,args | grep '[c]hain_prod_s07\|[r]eadback_s07\|[l]edger_4090_s07_pc.py supervise' | cut -c1-150
echo READ_END
