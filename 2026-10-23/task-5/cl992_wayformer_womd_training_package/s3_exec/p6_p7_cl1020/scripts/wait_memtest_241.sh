# read-only: wait until the small allocator test has ended, or the batch-128 test has its first result
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
while ! grep -q '"kind": "done"' $W/memtest_small.console.txt && ! grep -q '"kind": "run"' $W/memtest_b128.console.txt && pgrep -f memtest_small.py > /dev/null; do sleep 30; done
cat $W/memtest_small.console.txt; echo ==B128; cat $W/memtest_b128.console.txt
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
