# On 133, by GATE CL1067 (3db80e42...) section 2: the DenseTNT item of the noise space reserve goes to 0, because the DenseTNT seed-08
# main ledger ended with exit code 0 and passed its read-back (DELIVERY_DENSE08_LEDGER_FINAL_20261213.md d80531db...).
# Files: RESERVE.json of the three seed folders, then every reg_*/amp* set copy that exists. Seed folder first, because a driver that
# meets a new set copies the seed folder's file. Key name kept, nothing else in the file. Every file is checked BEFORE the first
# change (known digest, no earlier backup or temporary file); one mismatch = nothing is changed. Old bytes stay as
# RESERVE.json.before_cl1067; the new file is written beside it, synced, and renamed over the old one, so a reader sees the old
# or the new file, never a part. The queue keeps running; no HOLD file, no signal, no deletion, no label, nothing of DenseTNT is opened.
B=${1:?base folder}; cd "$B" || exit 3; umask 077
OLD=8fa0199dcf5e9a6c9605e2696644e2df1a001abcb4c4aa4bed149adc3c59581a; NEW='{"components": {"dense_08_ledger": 0}}'
sha() { sha256sum < "$1" | cut -d' ' -f1; }; now() { date +%Y-%m-%dT%H:%M:%S.%N%:z; }
[ -n "${TEST_STUB:-}" ] || dense() { pgrep -u "$(id -un)" -f '[r]un_ledger_133|[p]redict_ledger_133' | wc -l; }
list() { for s in 06 07 08; do echo "thsxw_mtr_womd${s}_133_curves_20261212/RESERVE.json"; done; ls -d thsxw_mtr_womd0[678]_133_curves_20261212/{reg_,amp}*/RESERVE.json 2>/dev/null; }
one() { # $1 file: backup, temporary file, rename, read back
  local f=$1 t
  cp -p "$f" "$f.before_cl1067" && [ "$(sha "$f.before_cl1067")" = "$OLD" ] || { echo "SET_FAILED backup $f"; exit 5; }
  echo "$NEW" > "$f.tmp_cl1067" && [ "$(cat "$f.tmp_cl1067")" = "$NEW" ] && { sync "$f.tmp_cl1067" 2>/dev/null || sync; } || { echo "SET_FAILED temporary file $f"; exit 5; }
  [ "$(sha "$f")" = "$OLD" ] || { echo "SET_FAILED $f changed meanwhile"; exit 5; }
  echo "BEFORE $f $(sha "$f") $(cat "$f")"; mv -T "$f.tmp_cl1067" "$f" || { echo "SET_FAILED rename $f"; exit 5; }; t=$(now)
  echo "AFTER  $f $(sha "$f") $(cat "$f") at $t backup $(sha "$f.before_cl1067")"; [ "$(cat "$f")" = "$NEW" ] || { echo "SET_FAILED readback $f"; exit 5; }; }
echo "SET_START $(now) $(hostname)"; n=$(dense); [ "$n" = 0 ] || { echo "SET_REFUSED a DenseTNT ledger process of ours is alive ($n): nothing changed"; exit 3; }
F=$(list); bad=0
for f in $F; do [ -f "$f" ] && [ "$(sha "$f")" = "$OLD" ] || { echo "SET_MISMATCH $f $(sha "$f" 2>/dev/null) $(cat "$f" 2>/dev/null)"; bad=1; }
  for x in "$f.before_cl1067" "$f.tmp_cl1067"; do [ -e "$x" ] && { echo "SET_MISMATCH exists already $x"; bad=1; }; done; done
[ $bad = 0 ] || { echo "SET_REFUSED nothing changed"; exit 3; }
for f in $F; do one "$f"; done
[ -n "${TEST_RACE:-}" ] && eval "$TEST_RACE"
for f in $(list); do [ "$(sha "$f")" = "$OLD" ] && { echo "SET_LATE_COPY $f"; one "$f"; }; done # a set folder that a driver made from the old file meanwhile
k=0; for f in $(list); do [ "$(cat "$f")" = "$NEW" ] || { echo "SET_FAILED end check $f"; exit 5; }; k=$((k+1)); done; echo "SET_OK files $k $(now)"
# The space gate program itself on the new files (it only reads and prints). "." = the seed folder, which a new set takes its copy from.
for g in "07 reg_0p1m 3750 4500" "07 reg_0p1m 3000 3750" "07 . 5250 5858" "06 . 5250 5858"; do set -- $g; D=$PWD/thsxw_mtr_womd${1}_133_curves_20261212
  echo "GATE_NOW seed $1 root $2 $( "$D/runtime/bin/python" -I -B "$D/tools/space_gate_r2.py" "$D" "$2" "$3" "$4" 2>&1; echo "rc $?")"; done
echo "SET_END $(now)"
