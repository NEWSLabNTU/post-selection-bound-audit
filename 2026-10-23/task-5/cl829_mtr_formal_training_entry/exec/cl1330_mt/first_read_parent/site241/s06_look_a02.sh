nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_first_read_trial_a02/full || exit 1
date '+%F %T'; ls FINISHED 2>/dev/null; cat console.txt; echo "== run"; tail -40 run.txt | cut -c1-300
echo "== others before"; cat others_before.txt; echo "== others after"; cat others_after.txt 2>/dev/null
echo "== records"; for f in base/run_01/root/admin/{PRELABEL,EXIT,HANDED,JOINT}_*.json; do [ -f "$f" ] && { echo "$f"; cut -c1-700 "$f"; }; done
echo "== measured"; cut -c1-500 base/run_01/measured.txt 2>/dev/null; cut -c1-300 base/run_01/opened_labels.txt 2>/dev/null
du -sm base/set base/run_01/root 2>/dev/null; df -h /home | tail -1
