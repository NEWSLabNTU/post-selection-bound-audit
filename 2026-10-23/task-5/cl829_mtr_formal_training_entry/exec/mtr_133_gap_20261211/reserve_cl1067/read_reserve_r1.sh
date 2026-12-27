# Read-only, on 133: every RESERVE.json that the remaining segments can read (the three seed folders and their set folders), the queue's
# last lines, the last space-gate line per driver log, free space, the card, and whether one of our DenseTNT ledger processes is alive.
cd /var/tmp || exit 3; echo "READ_START $(date -Iseconds) $(hostname)"
for s in 06 07 08; do D=thsxw_mtr_womd${s}_133_curves_20261212; find "$D" -maxdepth 2 -name 'RESERVE.json*' | sort | while read -r f; do
  echo "RESERVE_FILE $f $(stat -c '%s %a %U %y' "$f") $(sha256sum < "$f" | cut -d' ' -f1) $(tr '\n' ' ' < "$f")"; done; echo "SETS $s $(cd $D && ls -d reg_* amp* 2>/dev/null | tr '\n' ' ')"; done
Q=thsxw_mtr_womd_share_pkg_20261212/queue.log; echo "QUEUE_LINES $(wc -l < $Q)"; tail -n 30 $Q | cut -c1-400
for f in $(ls -tr thsxw_mtr_womd0[678]_133_curves_20261212/logs/sq_*.log | tail -n 8); do echo "LOG $f $(stat -c %y "$f" | cut -c1-19)"; grep -E '^(SPACE_GATE|NOISE_DRIVER_(SPACE|HOLD|STOP|DENSE|GPU|REFUSED)|NOISE_SEGMENT_(START|EXIT))' "$f" | cut -c1-900; done
echo "DENSE_OWN $(pgrep -u "$(id -un)" -f '[r]un_ledger_133|[p]redict_ledger_133' | wc -l)"; df -B1 --output=avail,target /var/tmp | tail -n 1
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "SPACE_LOW_LINES $(grep -c SQ_SPACE_LOW $Q)"; echo "READ_END $(date -Iseconds)"
