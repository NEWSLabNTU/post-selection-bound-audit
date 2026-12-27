nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118: ask the waiter and both lanes to start nothing new (the running pass ends by itself). Writes one empty file.
J=/home/thsxw/cl1147_118_abd; date -Is > "$J/YIELD"; ls -l "$J/YIELD"
