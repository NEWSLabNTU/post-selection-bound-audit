# read-only: wait for the first result of the batch-128 allocator test, or for the nuPlan fit's exit
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
while ! grep -q '"kind": "run"' $W/memtest_b128.console.txt && pgrep -f memtest_b128.py > /dev/null && [ ! -e /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json ]; do sleep 60; done
cat $W/memtest_b128.console.txt
ls -l /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
