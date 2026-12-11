# CL447: if the old v2 driver has exited, raise the v3 driver to 3 lanes (control file in our own dir); report state
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds
if pgrep -f "cl447_wayformer_h5/code/wf_driver.py " >/dev/null; then echo OLD_ALIVE; else echo OLD_GONE; [ "$(cat $S/runtime/LANES_V3)" = "3" ] || { echo 3 > $S/runtime/LANES_V3; echo "LANES_V3 set to 3"; }; fi
cat $S/runtime/LANES_V3
grep -o '"batch": "[^"]*"[^}]*"status": "[A-Z]*"' $S/runtime/progress.jsonl | tail -4
