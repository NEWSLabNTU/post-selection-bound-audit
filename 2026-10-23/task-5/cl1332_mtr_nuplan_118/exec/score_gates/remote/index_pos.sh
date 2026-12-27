nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: which window each of my index runs is at, and the B10 state
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
date -Is
for k in formal_s06 formal_s07 certificate_s06 certificate_s07; do
  p=$(pgrep -u "$(id -u)" -f "index_mtr_ledger.py .*prod_$k" | head -1)
  [ -z "$p" ] && { echo "$k no process"; tail -n 2 $G/index_$k.out 2>/dev/null | cut -c1-300; continue; }
  for t in 1 2 3 4 5 6 7 8 9 10 11 12; do f=$(ls -l /proc/$p/fd 2>/dev/null | grep -o 'w/[0-9a-f]*\.npz' | head -1); [ -n "$f" ] && break; sleep 0.3; done
  echo "$k pid $p shard $f line $(grep -n "$f" $L/prod_$k/LEDGER.jsonl | cut -d: -f1 | head -1) of 2915"
done
free -g | sed -n 2p; ls -la $G/b10_s06 $G/index_*.out | cut -c20-160
grep -v smoke $G/chain.log | tail -n 3
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
echo POS_DONE
