set -u
# Read-only on 139 (12-11 evening): GPU, disk, the seed-07 runtime folder inventory (names and sizes, no ledger
# contents), certificate progress line, ledger folder sizes, NAS mount. Writes nothing, sends no signal.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
date -Iseconds
D=/var/tmp/thsxw_mtr_womd07_139_20261210
echo "== df"; df -B1 --output=target,avail,size /var/tmp | tail -n 1
echo "== top level"; ls -la --time-style=+%m-%d_%H:%M "$D" | head -n 60
echo "== production"; ls -la --time-style=+%m-%d_%H:%M "$D/production" "$D/production/formal" "$D/production/certificate" 2>&1 | grep -v ' w$' | head -n 30
echo "== ledger sizes (bytes)"; du -sb "$D/production/formal" "$D/production/certificate" "$D/full_inputs" "$D/shared" "$D/runtime" 2>&1
echo "== certificate shard count"; ls "$D/production/certificate/w" 2>/dev/null | wc -l
echo "== launcher log tail"; for f in "$D"/*.log "$D"/*.out "$D"/nohup*; do [ -f "$f" ] && { echo "-- $f"; tail -n 3 "$f" | cut -c1-300; }; done
echo "== mounts"; findmnt -rno TARGET,SOURCE,FSTYPE | grep -i -E 'labdrive|sshfs|nfs|cifs' | head -n 10
echo "== processes of this account on the GPU"; ps -o pid,etimes,args -u "$(id -un)" | grep -E 'production_s07|run_womd' | grep -v grep | cut -c1-200
echo CL829_READ_END
