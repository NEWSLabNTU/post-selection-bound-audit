nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W
test ! -e restore_chain.sh
cat > restore_chain.sh <<'EOF_R'
# waits for both of my rehearsals to end, then puts my own whole-chain run (its driver, every descendant, its shell) back from the idle class to best-effort 7
W=/home/thsxw/cl829_mtr_scoring/site_20261225
for i in $(seq 1 600); do
  [ "$(grep -h 'FULL_END' $W/full_s06.log $W/full_s07.log | wc -l)" -ge 2 ] && break
  sleep 60
done
date -Is; grep -h 'FULL_END' $W/full_s06.log $W/full_s07.log | wc -l
ROOT=$(pgrep -u thsxw -f "tools/check_dev_chain.py" | head -1)
[ -n "$ROOT" ] || { echo NO_CHAIN; echo RESTORE_END; exit 0; }
ALL="$ROOT"; NEW="$ROOT"
while [ -n "$NEW" ]; do NEW=$(for p in $NEW; do pgrep -P $p; done); ALL="$ALL $NEW"; done
PAR=$(ps -o ppid= -p $ROOT | tr -d ' '); ps -o pid,args -p $PAR | tail -1 | cut -c1-120
n=0; for p in $ALL $PAR; do for t in /proc/$p/task/*; do ionice -c 2 -n 7 -p $(basename $t) 2>/dev/null && n=$((n+1)); done; done
echo "threads moved $n"; ionice -p $ROOT
echo RESTORE_END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 bash restore_chain.sh > restore_chain.log 2>&1 < /dev/null &
echo "PID $!"
sleep 2; cat restore_chain.log
echo W30_END
