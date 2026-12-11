set -eu
date --iso-8601=seconds
hostname
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
uptime
df -h /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
for f in /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/supervisor.log /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_supervisor.log; do
 printf '\nFILE %s\n' "$f"
 tail -n 12 "$f"
done
for s in 20261006 20261007; do
 for f in /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/$s/gpu_memory.jsonl /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_$s.log /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_$s.complete.json; do
  if test -f "$f"; then printf '\nFILE %s\n' "$f"; tail -n 3 "$f"; fi
 done
done
ps -eo pid,ppid,etime,args | grep -E 'seed_control|seed_worker|formal_06_07|train_womd|predict_ledger' | grep -v grep || true