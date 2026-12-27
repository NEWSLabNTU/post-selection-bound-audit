set -u
# CL1017-07 read-only: which staged copies on the NAS can feed 133, and can 133 reach 139 by SSH. No writes.
date -Iseconds
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
for d in s07_139_full_inputs_20261210 s06_133_replay_20261210; do
  echo "== $d"; timeout 60 ls -la --time-style=+%m-%d_%H:%M "$N/$d" 2>&1 | head -20
  for s in $(timeout 30 ls "$N/$d" 2>/dev/null); do [ -d "$N/$d/$s" ] && echo "   $s: $(timeout 60 ls "$N/$d/$s" 2>/dev/null | wc -l) entries"; done
done
echo == ssh 133 to 139
timeout 15 ssh -o BatchMode=yes -o ConnectTimeout=8 thsxw@10.4.42.139 'echo SSH133_TO_139_OK' 2>&1 | tail -1
echo == gpu
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo CL1017_07_SURVEY2_END
