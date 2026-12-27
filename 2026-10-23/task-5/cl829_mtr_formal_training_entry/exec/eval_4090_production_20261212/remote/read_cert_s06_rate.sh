nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: progress of the certificate ledger per worker, and the sizes of the largest windows (largest first is the processing order)
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/prod_s06_gpu1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
C=$P/ctl/prod_certificate_s06
date -Is
echo "UNIX $(date +%s)"
cat $L/chain.log | tail -n 2
echo "== all certificate lines"
cut -c1-400 $L/prod_certificate_s06.out | tail -n 12
echo "-- err"
tail -c 500 $L/prod_certificate_s06.err
echo "== sizes of the 24 largest windows, from the finished formal ledger"
grep -o '"n_actions": *[0-9]*' $O/prod_formal_s06/LEDGER.jsonl | grep -o '[0-9]*$' | sort -rn | head -n 24 | tr '\n' ' '
echo
echo "== finished windows per worker"
ls -la $C | head -n 40
for f in $C/rows_*.jsonl; do test -e "$f" && echo "$f $(wc -l < $f)" && tail -n 1 $f | cut -c1-500; done
for f in $C/end_*.json; do test -e "$f" && echo "$f" && cut -c1-400 $f; done
echo "== processes on the cards"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
ps -eo pid,ppid,etimes,time,args | grep 'ledger_4090_r2.py' | grep -v grep | cut -c1-160
echo "== lane gpu1"
tail -n 1 $P/chain_r3/state/gpu1.log | cut -c1-700
date -Is
echo READ_RATE_DONE
