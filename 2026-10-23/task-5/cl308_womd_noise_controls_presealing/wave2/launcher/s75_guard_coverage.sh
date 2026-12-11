nvidia-smi --query-gpu=index,uuid,memory.free --format=csv,noheader
# CL308 wave-2 supplement 01: what the launcher's two process patterns match on the real process table.  Read-only.
date -Ins
echo "--- GPU compute apps against the pattern cl417.*train_entry"
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | while IFS=', ' read -r u p; do
  c=$(tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null)
  if printf '%s' "$c" | grep -q "cl417.*train_entry"; then m=MATCH; else m=no-match; fi
  echo "$u pid=$p user=$(ps -o user= -p "$p") $m cmd=$(printf '%s' "$c" | cut -c1-150)"
done
echo "--- own processes matched by the launcher's CL308 paths"
T=/home/thsxw/cl131/cl308_womd_noise_w1
ps -o pid,ppid,args -u thsxw --no-headers | grep -E "$T/code/(chain\.sh|cl308_cpu\.py|cl308_gpu\.py)" | grep -v grep | cut -c1-170
date -Ins
echo "=== end"
