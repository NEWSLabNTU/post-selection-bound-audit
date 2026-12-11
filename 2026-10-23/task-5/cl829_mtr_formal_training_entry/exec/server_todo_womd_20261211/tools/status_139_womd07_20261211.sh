set -u
# Read-only status of the MTR WOMD seed-07 ledgers on 139 (12-11). No writes, no launches, no signals.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
D=/var/tmp/thsxw_mtr_womd07_139_20261210
echo TOP
ls -la --time-style=+%m-%d_%H:%M "$D" 2>&1 | head -40
for s in formal certificate; do
  printf 'NPZ_COUNT %s ' "$s"; find "$D/production/$s/w" -maxdepth 1 -name '*.npz' -printf '.' 2>/dev/null | wc -c
  ls -la --time-style=+%m-%d_%H:%M "$D/production/$s" 2>&1 | head -12
done
echo LOGS
find "$D" -maxdepth 2 \( -name '*.log' -o -name '*.out' \) -printf '%TY-%Tm-%Td_%TH:%TM %s %p\n' 2>/dev/null | sort | tail -10
for f in $(find "$D" -maxdepth 2 \( -name '*.log' -o -name '*.out' \) 2>/dev/null | head -6); do
  echo "== $f"; grep -E 'LEDGER_|READBACK|VERIFY|Refused|Error|rc=|exit' "$f" | grep -v '^LEDGER_PROGRESS' | tail -8 | cut -c1-260
  grep '^LEDGER_PROGRESS' "$f" | tail -1
done
echo PROCS
ps -u thsxw -o pid=,etime=,args= | grep -E 'production_s07|run_womd_s07' | grep -v grep | cut -c1-200
df -B1 --output=target,avail "$D" 2>&1
echo CL829_139_END
