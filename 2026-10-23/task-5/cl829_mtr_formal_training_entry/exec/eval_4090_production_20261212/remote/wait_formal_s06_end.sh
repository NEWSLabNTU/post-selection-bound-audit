nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: wait up to 9 minutes for the formal ledger exit code, its full read-back and the first progress line of the certificate ledger, then print them
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s06_gpu1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
S=$P/chain_r3/state
date -Is
for i in $(seq 1 27); do
  if [ -f $L/prod_formal_s06.rc ] && [ -f $S/readback_formal_s06.done.json ] && grep -q progress $L/prod_certificate_s06.out 2>/dev/null; then echo "ALL_THREE_PRESENT round $i"; break; fi
  if [ -f $L/prod_formal_s06.rc ] && [ "$(cat $L/prod_formal_s06.rc)" != "0" ]; then echo "FORMAL_RC_NOT_ZERO"; break; fi
  sleep 20
done
date -Is
echo "== chain.log"
cat $L/chain.log
for J in prod_formal_s06 prod_certificate_s06; do
  echo "== $J"
  if [ -f $L/$J.out ]; then tail -n 4 $L/$J.out | cut -c1-1200; fi
  if [ -s $L/$J.err ]; then echo "-- err"; tail -c 500 $L/$J.err; fi
  if [ -f $L/$J.rc ]; then echo "rc $(cat $L/$J.rc)"; fi
  if [ -f $O/$J/RESULT.json ]; then ls -l $O/$J; sha256sum $O/$J/RESULT.json $O/$J/HEADER.json; echo "-- RESULT"; head -c 4000 $O/$J/RESULT.json; echo; fi
done
echo "== lane cpu"
grep -v '"WAIT"' $S/cpu.log | tail -n 6 | cut -c1-900
for f in $S/readback_formal_s06.done.json $S/READBACK_formal_s06.json; do if [ -f $f ]; then echo "-- $f"; sha256sum $f; head -c 3000 $f; echo; fi; done
ls -la $S
ps -eo pid,etimes,args | grep 'chain_prod.sh\|ledger_4090_r2.py supervise\|chain118.py' | grep -v grep | cut -c1-220
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
echo WAIT_READ_DONE
