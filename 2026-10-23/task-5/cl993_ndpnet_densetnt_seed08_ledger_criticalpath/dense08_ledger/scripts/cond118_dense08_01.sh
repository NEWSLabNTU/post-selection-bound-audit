nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1017-02 section 3, condition 1, read-only: DenseTNT 08 training on 118 GPU0 (completion record not expected yet).
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
ps -o pid,etime,pcpu,args -p 704273,704281 | cut -c1-200
echo "--- run dir"; ls -la --time-style=full-iso "$D"
echo "--- formal_supervisor.log tail"; tail -3 "$D/formal_supervisor.log" | cut -c1-300
echo "--- formal_20261008.log epoch lines (last 3)"; grep '"epoch"' "$D/formal_20261008.log" | tail -3 | cut -c1-260
stat -c '%y %n' "$D/formal_20261008.log"
test -e "$D/formal_20261008.complete.json" && { echo "--- complete.json"; cat "$D/formal_20261008.complete.json" | cut -c1-600; } || echo "COMPLETE_JSON absent"
echo "--- 07 run dir checkpoint files (for the copy pattern)"; ls -la --time-style=full-iso /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007 | head -30
df -B1 / /mnt/renegade
echo "END $(date -Is)"
