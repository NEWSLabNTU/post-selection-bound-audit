nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: give the cards back. The running root is finished, then each lane ends by itself; the waiter ends too. Sends no signal, deletes nothing.
J=/home/thsxw/cl1148_ctrain; date -Is > $J/YIELD; sleep 45; tail -5 $J/full.log; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; tmux ls
