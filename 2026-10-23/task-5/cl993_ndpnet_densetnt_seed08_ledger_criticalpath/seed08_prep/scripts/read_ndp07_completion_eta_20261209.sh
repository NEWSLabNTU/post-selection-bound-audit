set -eu
date -Is
R=/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07
p="$(cat "$R/20261007.pid")"
ps -p "$p" -o pid=,stat=,lstart=,etime=,args= || true
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
tail -n 7 "$R/supervisor.log"
tail -c 32000 "$R/20261007.log" | grep -E 'ADAMW_UPDATED|FIT_END|Traceback|Error|epoch' | tail -n 12 | cut -c1-220
tail -n 6 "$R/20261007/gpu_memory.jsonl"
find "$R/20261007" -maxdepth 2 -type f -name '*.ckpt' -printf '%T@ %p %s\n' | sort -n | tail -n 8
stat -c 'LAST_LOG %y' "$R/20261007.log"
