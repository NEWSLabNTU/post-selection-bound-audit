nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_first_read_trial_a01/probe || exit 1
date '+%F %T'; ls FINISHED 2>/dev/null; cat console.txt
for k in plain refuse person by_itself no_C spent parents direct; do echo "== $k"; [ -f $k.txt ] && { grep -a "FAIL" $k.txt | head -5 | cut -c1-400; grep -a "Traceback" -A12 $k.txt | tail -14 | cut -c1-300; tail -2 $k.txt | cut -c1-300; }; done
