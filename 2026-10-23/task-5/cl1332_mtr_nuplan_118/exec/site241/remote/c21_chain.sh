nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
tail -n 4 $W/chain/chain.log | cut -c1-200; ls -lt --time-style=+%T $W/chain | head -8 | cut -c20-140
ROOT=$(pgrep -u thsxw -f "tools/check_dev_chain.py" | head -1); echo "root $ROOT $(ps -o etimes= -p $ROOT)"
ps -u thsxw -o pid,ppid,etimes,time,rss,stat,args --sort=start_time | grep "mtr_apply.py\|rehearse_mtr\|scoring_entries" | grep -v grep | sed 's#/mnt/evo.*/bin/python[0-9.]*##' | cut -c1-230 | head -20
r() { for p in $(pgrep -u thsxw -f "$1"); do awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null; done | awk '{s+=$1}END{printf "%.0f\n",s}'; }
a=$(r mtr_apply.py); b=$(r "rehearse_mtr.py|scoring_entries.py"); iostat -dxm 20 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "wait ms", $6, "util", $NF}'
echo "chain MB/s $(( ($(r mtr_apply.py)-a)/20000000 )) rehearsal MB/s $(( ($(r "rehearse_mtr.py|scoring_entries.py")-b)/20000000 ))"
cat $HOME/cl829_mtr_scoring/rehearsal_s07/r3_full.log 2>/dev/null | tail -5 | cut -c1-200; ls -t $W/*.log $W/*/*.log | head -8
echo C21_END
