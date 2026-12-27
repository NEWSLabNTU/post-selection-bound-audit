# F_statistics opening, step 2 readback 3 (research 11, 2026-12-26): from the restricted file
# /home/thsxw/cl1329_b2_01/fstatkeys01/out/densetnt/fstat_keys_densetnt.txt, KEY NAMES ONLY: the ROWKEYS lines (unions
# of row key names) and the ROWSIG lines with their row counts cut out ("rows N" removed), plus the FILE lines with the
# byte size cut out (name and digest).  No DenseTNT number reaches this output: lines are passed through a filter that
# keeps them only when, after the cuts, they hold no digit outside the 64-hex digests and the seed names.  Writes nothing.
set -u
F=/home/thsxw/cl1329_b2_01/fstatkeys01/out/densetnt/fstat_keys_densetnt.txt
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "RESTRICTED $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"
grep -E '^(ROWKEYS|ROWSIG|FILE) ' "$F" | sed -E 's/ rows [0-9]+ / /; s/ bytes [0-9]+ / /; s/ members [0-9]+$//' \
  | awk '{ t=$0; gsub(/[0-9a-f]{64}/, "", t); gsub(/2026100[678]/, "", t); gsub(/F0-29|F0-36|U32|N[1-6]|minADE6|W[1-4]/, "", t); if (t ~ /[0-9]/) print "HELD a line with a digit"; else print $0 }' | cut -c1-600
echo "DATE $(date '+%F %T %z')"
