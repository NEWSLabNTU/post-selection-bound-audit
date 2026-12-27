nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1017-02 section 3, conditions 2 and 3, read-only on 133: who is on each GPU (MTR WOMD 06 certificate on GPU0 is the
# MTR line's; only observed here), free bytes on /mnt/p5plus against the 07 ledger directory, the DenseTNT folders.
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid,user,etime,args -p "$p" --no-headers | cut -c1-220; done
echo "--- load $(cat /proc/loadavg) nproc_all $(grep -c ^processor /proc/cpuinfo)"
df -B1 /mnt/p5plus
du -sb "$W/ledger_densetnt_20261006" "$W/ledger_densetnt_20261007" 2>&1
echo "--- W"; ls -la --time-style=+%m-%d_%H:%M "$W"
echo "--- checkpoints/densetnt"; ls -la --time-style=+%m-%d_%H:%M "$W/checkpoints/densetnt" "$W/checkpoints/densetnt/20261007" 2>&1
echo "--- runtime"; ls -la --time-style=+%m-%d_%H:%M "$W/runtime" 2>&1 | head -20
echo "--- 07 runtime"; ls -la --time-style=+%m-%d_%H:%M "$W/runtime/full_densetnt_20261007" 2>&1 | head -20
ps -u thsxw -o pid,etime,args | grep -E 'predict_ledger|n0_ledger|supervise' | grep -v grep | cut -c1-200
echo "END $(date -Is)"
