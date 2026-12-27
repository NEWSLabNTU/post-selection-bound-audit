nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_first_read_trial_a03 || exit 1
date '+%F %T'; echo "cores $(grep -c ^processor /proc/cpuinfo)"; uptime; free -m | sed -n 2p
echo "== console"; cat probe/console.txt
for f in probe/plain probe/refuse probe/person probe/review probe/lasting probe/judged probe/expires probe/by_itself probe/no_C probe/spent probe/parents probe/numbers; do [ -f $f.txt ] && { echo "== $f"; grep -A2 "^FAIL" $f.txt | cut -c1-500; tail -1 $f.txt | cut -c1-200; }; done
[ -f probe/direct.txt ] && { echo "== direct"; grep -v "same" probe/direct.txt | cut -c1-300 | tail -6; }
echo "== full"; ls full; tail -12 full/run.txt | cut -c1-300
for f in full/base/run_01/root/admin/{PRELABEL,EXIT,HANDED,JOINT}_*.json; do [ -f "$f" ] && { echo "$f"; cut -c1-900 "$f"; }; done
tail -n 3 full/base/run_01/root/admin/*.out 2>/dev/null | cut -c1-300
echo "== measured"; cut -c1-600 full/base/run_01/measured.txt 2>/dev/null
echo "== others before"; cat full/others_before.txt; echo "== others after"; cat full/others_after.txt 2>/dev/null
ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "first_read_trial_a03" | grep -v grep | cut -c1-190
df -h /home | tail -1
