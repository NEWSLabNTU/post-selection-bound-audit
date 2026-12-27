# Read-only: progress of the seed-08 certificate parts on this host (139 = A, 133 = B), the last rebalance, space and the waiting noise queue.
R=/var/tmp/thsxw_mtr_womd08_139_20261212; P=A; [ -d "$R" ] || { R=/var/tmp/thsxw_mtr_womd08_133_20261212; P=B; }
echo "NOW $(date -Iseconds) $(hostname) part $P"; F=$R/production/certificate_$P/PART_PROGRESS.jsonl
grep -vE 'TRIG_S08|Warning|IntTensor|LEDGER_PROGRESS' "$R/trig/s08.log" | tail -n 5 | cut -c1-240
[ -s "$F" ] && { echo "ROWS $(wc -l < "$F")"; head -n 1 "$F" | cut -c1-330; tail -n 1 "$F" | cut -c1-330; }
for q in /mnt/wd/thsxw/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log /var/tmp/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log; do [ -f "$q" ] && tail -n 2 "$q" | cut -c1-200; done
df -B1 --output=avail,target / | tail -n 1; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo READ_PARTS_END
