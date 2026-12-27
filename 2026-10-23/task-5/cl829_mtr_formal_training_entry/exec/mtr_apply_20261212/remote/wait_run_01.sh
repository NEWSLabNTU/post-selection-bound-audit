nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_apply/run_01
for i in $(seq 1 100); do grep -q WORLD_END WORLD.log && break; sleep 5; done
date -Is
cut -c1-600 WORLD.log
