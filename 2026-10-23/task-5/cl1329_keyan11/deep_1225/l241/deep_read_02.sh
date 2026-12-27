# Read-only (research 11, 2026-12-25): state and output of the deepen batch-1 run in /home/thsxw/cl1329_deep_1225.
# Version 02 of deep_read_01.sh (never sent): the 戊 bin lines (E_BIN) are printed without their absproj field (the
# lowest and highest |N6 projection| in each bin are single windows' values; plan supp01 row X2).  Prints the run's
# own status files and its NDPNet / AutoBot / Wayformer summary lines; for DenseTNT only status lines, file modes, sizes
# and digests (its numbers stay in out/densetnt).  Writes nothing.
set -u
W=/home/thsxw/cl1329_deep_1225
A=$W/admin
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
for F in $(cd "$A" && ls | grep -E '(_ns|\.rc|^K_)' | sort); do echo "ADMIN $F $(cat "$A/$F")"; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/deep_02.py" | grep -v grep | cut -c1-160
echo "== run.txt"
head -c 2000 "$A/run.txt"
echo "== selftest"
grep -v '^SELFTEST PASS' "$A/selftest.txt"
echo "== led status"
for F in $(cd "$A" && ls | grep -E '^led_.*\.txt$' | sort); do
  echo "-- $F"
  grep -E '^(LED|STOP|ERROR|OPEN_CHECK|PROGRAM|SELFTEST [0-9]|PROBE)| \| ' "$A/$F" | cut -c1-400
done
echo "== rec"
sed -E 's/ absproj=[^ ]+//' "$A/rec.txt"
for M in NDPNet AutoBot Wayformer; do
  echo "== merge $M"
  if [ -f "$A/merge_$M.txt" ]; then grep -v '^SELFTEST PASS' "$A/merge_$M.txt"; fi
done
echo "== merge DenseTNT (status only)"
if [ -f "$A/merge_DenseTNT.txt" ]; then grep -E '^(DT_FILE|MERGE|STOP|ERROR|OPEN_CHECK|PROGRAM|SELFTEST [0-9]|PROBE)' "$A/merge_DenseTNT.txt"; fi
echo "== densetnt files"
for F in rec.txt merge_densetnt.txt; do
  if [ -f "$W/out/densetnt/$F" ]; then echo "DT $F $(stat -c '%a %U %s' "$W/out/densetnt/$F") $(sha256sum "$W/out/densetnt/$F" | awk '{print $1}')"; fi
done
stat -c 'DIR %a %U %n' "$W" "$W/out" "$W/out/densetnt" 2>&1
echo "CHUNKS $(ls "$W/out"/*/chunk_* 2>/dev/null | wc -l) MODES $(stat -c '%a' "$W/out"/*/chunk_* 2>/dev/null | sort | uniq -c | tr '\n' ' ')"
date '+DATE %F %T %z'
