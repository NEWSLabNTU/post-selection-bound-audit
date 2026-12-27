nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
# my own whole-chain run only: its driver and every descendant go to the idle class of the disk scheduler; nothing is stopped
ROOT=$(pgrep -u thsxw -f "tools/check_dev_chain.py" | head -1)
[ -n "$ROOT" ] && [ "$(ps -o user= -p $ROOT)" = thsxw ] || { echo NO_CHAIN; exit 3; }
tr '\0' ' ' < /proc/$ROOT/cmdline | cut -c1-160; echo
ALL="$ROOT"; NEW="$ROOT"
while [ -n "$NEW" ]; do NEW=$(for p in $NEW; do pgrep -P $p; done); ALL="$ALL $NEW"; done
PAR=$(ps -o ppid= -p $ROOT | tr -d ' '); ps -o pid,args -p $PAR | tail -1 | cut -c1-120
n=0; for p in $ALL $PAR; do for t in /proc/$p/task/*; do ionice -c 3 -p $(basename $t) 2>/dev/null && n=$((n+1)); done; done
echo "threads moved $n"; ionice -p $ROOT; ionice -p $(pgrep -u thsxw -f "rehearse_mtr.py" | head -1)
C=$(iostat -dxm 20 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "wait ms", $6, "util", $NF}'); echo "$C"
snap() { for p in $(pgrep -u thsxw -f "rehearse_mtr.py|scoring_entries.py|mtr_apply.py"); do echo "$p $(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null) $(tr '\0' ' ' < /proc/$p/cmdline | grep -o 'rehearse_mtr\|scoring_entries\|mtr_apply')"; done; }
snap > $HOME/cl829_mtr_scoring/site_20261225/s1.txt; sleep 15; snap > $HOME/cl829_mtr_scoring/site_20261225/s2.txt
cd $HOME/cl829_mtr_scoring/site_20261225; awk 'NR==FNR{r[$1]=$2;next} ($1 in r){s[$3]+=($2-r[$1])/15e6} END{for(k in s) printf "%s %.1f MB/s\n",k,s[k]}' s1.txt s2.txt
echo C19_END
