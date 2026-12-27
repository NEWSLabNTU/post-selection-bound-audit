nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cd /home/thsxw/cl829_mtr_apply/run_04
cut -c1-600 WORLD.log
