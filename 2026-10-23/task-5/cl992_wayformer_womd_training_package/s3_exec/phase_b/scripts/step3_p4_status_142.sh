set -u
# CL992-S3 phase B step 3 on 142: read-only status after the P4/X2 call #2286 was cut by the PC wrapper's 3600 s timeout.
# Prints: whether any step-3 P4/X2 process still runs (own processes only, by command line); per-shard P4 receipts
# (count, last line, those without RESULT P4 PASS, part manifests without a receipt); whether receipts/X2.txt exists;
# the mode bits of converted/ and one shard folder; df and load.  Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
P=$W/receipts/P4
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "== own step-3 processes (s3checks_r2.py manifest/pinned, step-3 bash)"
ps -u "$(id -u)" -o pid=,etimes=,stat=,args= | grep -E 's3checks_r2\.py (manifest|pinned)|receipts/P4' | grep -v grep || echo "NONE"
echo "== receipts/P4"
ls -la --time-style=+%FT%T%z "$P" | tail -n 8
echo "receipt_txt_count $(ls "$P"/*.txt 2>/dev/null | wc -l)"
echo "part_manifest_count $(ls "$P"/manifests/*.sha256 2>/dev/null | wc -l)"
np=0; nn=0
for f in "$P"/*.txt; do
  [ -e "$f" ] || continue
  last=$(grep -v '^[[:space:]]*$' "$f" | tail -1)
  if [ "$last" = "RESULT P4 PASS" ]; then np=$((np + 1)); else nn=$((nn + 1)); echo "NOPASS $(basename "$f") size=$(stat -c %s "$f") mtime=$(stat -c %y "$f") last=[$last]"; fi
done
echo "receipts_pass $np receipts_nopass $nn"
for m in "$P"/manifests/*.sha256; do
  [ -e "$m" ] || continue
  s=$(basename "$m" .sha256)
  [ -e "$P/$s.txt" ] || echo "PART_WITHOUT_RECEIPT $s mtime=$(stat -c %y "$m")"
done
for s in 00970 00975 00980 00987 00994; do
  echo "SHARD $s receipt=$( [ -e "$P/$s.txt" ] && echo yes || echo no ) part=$( [ -e "$P/manifests/$s.sha256" ] && echo yes || echo no )"
  [ -e "$P/$s.txt" ] && { echo "-- $s.txt (last 3 lines)"; tail -n 3 "$P/$s.txt"; }
done
echo "== X2"
ls -la --time-style=+%FT%T%z "$W/receipts" | grep -E 'X2|total' || true
[ -e "$W/receipts/X2.txt" ] && echo "X2_EXISTS" || echo "X2_ABSENT"
echo "== modes"
stat -c '%A %n' "$W/converted" "$W/converted/00008" "$W/converted/00994"
echo "== df -B1 /tmp3"; df -B1 /tmp3
echo "== loadavg"; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
