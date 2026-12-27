nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
for f in /home/thsxw/cl829_mtr_policy/blindfit_r*/*.log; do echo "== $f"; tail -n 75 $f | cut -c1-300; done
