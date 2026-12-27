nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_first_read_trial_a03 || exit 1
date '+%F %T'; uptime; free -m | sed -n 2p
tail -n 4 probe/console.txt; ls full
A=full/base/run_01/root/admin
ls -la --time-style=+%T $A | cut -c20-120
for f in $A/PRELABEL_*.json $A/EXIT_*.json $A/JOINT_*.json; do [ -f "$f" ] && { echo "$f"; cut -c1-1300 "$f"; }; done
grep -h . $A/2026*.out $A/joint*.out 2>/dev/null | cut -c1-300 | tail -30
echo "== run"; grep '"at"' full/run.txt | tail -8 | cut -c1-300
cut -c1-900 full/base/run_01/measured.txt 2>/dev/null
ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "a03/code" | grep -v grep | cut -c1-150
echo "== others"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "cl1330_ndp" | grep -v grep | cut -c1-150; cat full/others_after.txt 2>/dev/null
