set -u
# CL1017-10 read-only on 139: bytes and action count of the seed-07 formal and certificate ledgers so far, to size the
# 133 reserve for the 08 certificate B part; plus the certificate progress line. No writes, no launches, no signals.
date -Iseconds
D=/var/tmp/thsxw_mtr_womd07_139_20261210
for s in formal certificate; do
  n=$(find "$D/production/$s/w" -maxdepth 1 -name '*.npz' -printf '.' 2>/dev/null | wc -c)
  by=$(find "$D/production/$s/w" -maxdepth 1 -name '*.npz' -printf '%s\n' 2>/dev/null | awk '{s+=$1} END {printf "%d", s}')
  echo "SIZE $s npz $n bytes $by dir_bytes $(du -sb "$D/production/$s" 2>/dev/null | cut -f1)"
  [ -f "$D/production/$s/LEDGER.jsonl" ] && echo "LEDGER_LINES $s $(wc -l < "$D/production/$s/LEDGER.jsonl") actions $(grep -o '"n_actions": *[0-9]*' "$D/production/$s/LEDGER.jsonl" | awk -F: '{s+=$2} END {printf "%d", s}')"
done
for f in $(find "$D" -maxdepth 2 -name '*.log' 2>/dev/null | head -6); do grep '^LEDGER_PROGRESS' "$f" | tail -1 | cut -c1-300; grep -E '^(LEDGER_STAGE|READBACK)' "$f" | tail -3 | cut -c1-200; done
echo CL1017_10_139_SIZE_END
