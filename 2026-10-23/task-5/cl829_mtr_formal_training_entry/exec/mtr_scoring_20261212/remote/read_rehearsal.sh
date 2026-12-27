nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring
for f in $W/rehearsal_*.log; do echo "== $f"; tail -n 90 $f | cut -c1-900; done
