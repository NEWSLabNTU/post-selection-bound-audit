# CL447: if the v3 driver has exited, raise v3c to 2 lanes (own control file); report drivers and recent passes
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds
pgrep -af "cl447_wayformer_h5/code/wf_(driver|resume)" | cut -c60-140
if pgrep -f "cl447_wayformer_h5/inputs/wf_config_v5d.json" >/dev/null; then echo V3_ALIVE; else echo V3_GONE; [ "$(cat $S/runtime/LANES_V3E)" = "2" ] || { echo 2 > $S/runtime/LANES_V3E; echo "LANES_V3E set to 2"; }; fi
grep -o '"batch": "[^"]*"[^}]*"status": "[A-Z]*"' $S/runtime/progress.jsonl | tail -4 | cut -c1-200
