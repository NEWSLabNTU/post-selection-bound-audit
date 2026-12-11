set -u
# Read-only status of the MTR WOMD seed-06 certificate tail segment on 133 (12-11). No writes, no launches, no signals.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
for D in /mnt/p5plus/thsxw/mtr_womd06_certificate_tail_5109_5858_20261210 /mnt/p5plus/thsxw/mtr_womd06_certificate_133_replay_20261210; do
  echo "TOP $D"
  ls -la --time-style=+%m-%d_%H:%M "$D" 2>&1 | head -30
  find "$D" -maxdepth 3 -type d -name w -printf '%p ' 2>/dev/null -exec sh -c 'find "$1" -maxdepth 1 -name "*.npz" -printf . | wc -c' _ {} \;
  for f in $(find "$D" -maxdepth 2 \( -name '*.log' -o -name '*.out' -o -name '*.txt' \) 2>/dev/null | head -6); do
    echo "== $f $(stat -c '%s %y' "$f")"; grep -vE 'UserWarning|IntTensor' "$f" | tail -6 | cut -c1-260
  done
done
echo PROCS
ps -u thsxw -o pid=,etime=,args= | grep -E 'segment\.py|mtr_womd06' | grep -v grep | cut -c1-200
echo CL829_133_END
