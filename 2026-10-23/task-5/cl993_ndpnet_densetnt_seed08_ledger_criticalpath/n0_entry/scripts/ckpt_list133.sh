nvidia-smi --query-gpu=uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Read-only: list model checkpoints and ledgers under the eval-prep root on 133 (12-11, for the server-work list). Writes nothing.
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
echo "DATE $(date -Is)"
find "$W/checkpoints" -maxdepth 3 -printf '%TY-%Tm-%Td %TH:%TM %10s %p\n' 2>&1 | sort -k4 | head -40
ls -la --time-style=+%m-%d_%H:%M "$W" | head -40
for d in "$W"/ledger_*; do echo "$d: $(ls -la --time-style=+%m-%d_%H:%M "$d" | grep -c sqlite) sqlite; $(du -sb "$d" | cut -f1) B"; done
