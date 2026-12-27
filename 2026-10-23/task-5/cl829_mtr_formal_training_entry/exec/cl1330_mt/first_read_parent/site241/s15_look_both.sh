nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -m | sed -n 2p
for a in a02 a03; do
cd /home/thsxw/cl829_mtr_first_read_trial_$a || exit 1
A=full/base/run_01/root/admin
echo "== $a"; tail -n 3 probe/console.txt; ls -la --time-style=+%T $A | cut -c20-110 | grep -v " \.\|prelabel.*err"
for f in $A/EXIT_*.json $A/JOINT_*.json; do [ -f "$f" ] && { echo "$f"; cut -c1-420 "$f"; }; done
grep -h . $A/2026*.out $A/joint*.out 2>/dev/null | cut -c1-240 | tail -12
cut -c1-700 full/base/run_01/measured.txt 2>/dev/null
ls -la --time-style=+%T full/base/run_01/root/records_* 2>/dev/null | cut -c20-110 | tail -14
ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "trial_$a/code" | grep -v grep | cut -c1-40,150-230
cat full/others_after.txt 2>/dev/null | cut -c1-120
done
echo "== others"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "cl1330_ndp" | grep -v grep | cut -c1-150
