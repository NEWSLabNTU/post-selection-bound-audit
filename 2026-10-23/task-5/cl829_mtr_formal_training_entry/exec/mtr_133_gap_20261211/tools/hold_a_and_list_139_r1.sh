set -eu
# On 139 (owner's instruction 2026-12-12, item 5 and its supplement). Two things, nothing deleted or moved:
# 1. R8/STOP_A (the package's own stop file for certificate part A) is created empty, so part A computes no window until
#    the space gate takes it away; the formal ledger does not read it.
# 2. A detached job lists every file of the four seed-07 0.1 m noise segments (windows 0-3000) with full path, size and a
#    freshly computed SHA-256, compares each with the segment's SHA256SUMS.txt of 12-12 01:28-03:12, and writes the list to
#    N/nas_transfer_20261212/LOCAL_LIST.tsv. Column 1 is DATA (shards n1|n1b|n2 /w/*.npz, the only files that may later be
#    deleted) or KEEP (ledger lines and receipts, stay here in any case).
umask 077
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
R8=/var/tmp/thsxw_mtr_womd08_139_20261212
cd "$N"; echo "BEGIN $(date -Iseconds)"
if [ -e "$R8/STOP_A" ]; then echo "STOP_A_ALREADY"; else : > "$R8/STOP_A"; echo "STOP_A_PLACED $(date -Iseconds)"; fi
test ! -e nas_transfer_20261212; mkdir nas_transfer_20261212
cat > nas_transfer_20261212/list_job.sh <<'JOBEOF'
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212; W=$N/nas_transfer_20261212
echo "LIST_START $(date -Iseconds)"
: > "$W/LOCAL_LIST.tsv.tmp"; bad=0
for s in seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000; do
  d=$N/noise/$s
  [ -d "$d" ] && [ ! -L "$d" ] && [ -s "$d/SEG_VERIFIED.json" ] || { echo "LIST_BAD $s missing, a link or not verified"; bad=1; continue; }
  o=$(find "$d" ! -type f ! -type d | wc -l); [ "$o" = 0 ] || { echo "LIST_BAD $s has $o entries that are not plain files"; bad=1; }
  (cd "$d" && find . -type f -printf '%P\n' | LC_ALL=C sort | xargs -d '\n' -P 4 -n 40 nice -n 10 sha256sum | LC_ALL=C sort -k2) > "$W/$s.sums"
  LC_ALL=C sort -k2 "$d/SHA256SUMS.txt" > "$W/$s.recorded"
  grep -v '  SHA256SUMS.txt$' "$W/$s.sums" | grep -v '  SEG_VERIFIED.json$' > "$W/$s.cmp"
  if cmp -s "$W/$s.cmp" "$W/$s.recorded"; then echo "LIST_MATCHES_RECORDED $s files $(wc -l < "$W/$s.cmp")"; else echo "LIST_BAD $s differs from its SHA256SUMS.txt"; bad=1; fi
  while read -r h f; do
    case "$f" in n1/w/*.npz|n1b/w/*.npz|n2/w/*.npz) k=DATA;; *) k=KEEP;; esac
    printf '%s\t%s\t%s\t%s\n' "$k" "$d/$f" "$(stat -c %s "$d/$f")" "$h"
  done < "$W/$s.sums" >> "$W/LOCAL_LIST.tsv.tmp"
done
[ "$bad" = 0 ] && mv "$W/LOCAL_LIST.tsv.tmp" "$W/LOCAL_LIST.tsv"
awk -F'\t' '{n[$1]++; b[$1]+=$3} END {for (k in n) printf "LIST_TOTAL %s files %d bytes %.0f\n", k, n[k], b[k]}' "$W"/LOCAL_LIST.tsv*
sha256sum "$W"/LOCAL_LIST.tsv* | cut -c1-120
echo "LIST_END bad $bad $(date -Iseconds)"
JOBEOF
bash -n nas_transfer_20261212/list_job.sh
nohup setsid bash nas_transfer_20261212/list_job.sh > nas_transfer_20261212/list_job.log 2>&1 < /dev/null &
sleep 3; ls -l --time-style=full-iso "$R8/STOP_A" | cut -c1-200; cat nas_transfer_20261212/list_job.log
tail -n 2 "$R8/trig/s08.log" | cut -c1-200
echo HOLD_LIST_END
