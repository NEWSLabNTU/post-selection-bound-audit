nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cd /home/thsxw/cl829_mtr_apply/run_01
cut -c1-600 WORLD.log
echo ==DEV
cut -c1-600 DEV.log
