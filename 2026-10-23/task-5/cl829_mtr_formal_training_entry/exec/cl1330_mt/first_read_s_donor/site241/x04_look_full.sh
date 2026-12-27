nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl1344_full_a01
cd "$D" || exit 1
date '+%F %T'; uptime; free -m | sed -n 2p; df -h /home | tail -1
cat full/console.txt; ls full
echo "== set"; cat full/set.txt; echo "== run"; cut -c1-700 full/run.txt
R=$(ls -d full/base/run_* | tail -1)/root
echo "== receipts"; for f in $R/admin/PRELABEL_*.json $R/admin/EXIT_*.json $R/admin/STATE_*.json $R/admin/CHECK_*.json $R/admin/HANDED_*.json $R/admin/JOINT_step_*.json $R/admin/HOLD*; do [ -f "$f" ] && { echo "-- $(basename $f)"; cut -c1-1500 "$f"; echo; }; done
echo "== measured"; cut -c1-500 "$(dirname $R)/measured.txt" 2>/dev/null
echo "== size on disk"; du -sh "$R" full/base/set 2>/dev/null; find $R/records_20261006 -type f -printf '%s %f\n' 2>/dev/null | sort -rn | head -14
echo "== processes"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344_full" | grep -v grep | cut -c1-170 | head
