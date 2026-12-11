# CL447 read-only: is the old driver alive? prints ALIVE or GONE
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
if pgrep -f "cl447_wayformer_h5/code/wf_driver.py" >/dev/null; then echo ALIVE; else echo GONE; fi
tail -3 /mnt/disk1/thsxw/cl447_wayformer_h5/runtime/progress.jsonl | cut -c1-160
