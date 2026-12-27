nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only poll of 133 GPU0 and disks for the DenseTNT 08 ledger (tools/wait08_r2.py, CL1017-11). No signal, no write.
# Supersedes scripts/poll133_08.sh: each compute process is listed with the uid owning /proc/<pid> (UNKNOWN if unreadable),
# plus the free memory of GPU0, this account's uid, and (information only) this account's processes naming mtr_.
G=GPU-d009f623-6933-aef3-659f-46d609b322b8
echo "NOW $(date -Is)"
echo "SELF_UID $(id -u)"
echo "FREE_MIB $(nvidia-smi --id=$G --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
echo "APPS_BEGIN"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader | while IFS=, read -r uuid pid mem name; do
  pid=$(echo "$pid" | tr -d ' ')
  owner=$(stat -c '%u %U' "/proc/$pid" 2>/dev/null || echo "UNKNOWN UNKNOWN")
  echo "APP pid=$pid uid=${owner% *} user=${owner#* } mem=$(echo "$mem" | tr -d ' ') gpu=$(echo "$uuid" | tr -d ' ') name=$(echo "$name" | cut -c1-120)"
done
echo "APPS_END"
echo "OWN_MTR_PROCS $(pgrep -u "$(id -u)" -f 'mtr_' | wc -l)"
pgrep -u "$(id -u)" -af 'mtr_' | cut -c1-160 | head -5 | sed 's/^/  MTR /'
echo "AVAIL_ROOT $(df -B1 --output=avail /var/tmp | tail -1 | tr -d ' ')"
echo "AVAIL_P5PLUS $(df -B1 --output=avail /mnt/p5plus | tail -1 | tr -d ' ')"
