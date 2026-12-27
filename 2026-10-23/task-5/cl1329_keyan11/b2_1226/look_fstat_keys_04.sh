# F_statistics opening, step 2 readback 4 (research 11, 2026-12-26): the DenseTNT ROWKEYS lines (unions of row key
# names, seed 20261006) and selection-word lines from the restricted file
# /home/thsxw/cl1329_b2_01/fstatkeys01/out/densetnt/fstat_keys_densetnt.txt.  KEY NAMES ONLY: a line is printed only
# when, after removing known key names that contain digits, 64-hex digests and seed names, it holds no digit; otherwise
# "HELD".  No DenseTNT number reaches this output.  Writes nothing.
set -u
F=/home/thsxw/cl1329_b2_01/fstatkeys01/out/densetnt/fstat_keys_densetnt.txt
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "RESTRICTED $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"
grep -E '^ROWKEYS ' "$F" \
  | awk '{ t=$0; gsub(/[0-9a-f]{64}/, "", t); gsub(/2026100[678]/, "", t);
           gsub(/F0-29|F0-36-weight6|U32|N[1-6]\|F0|N6-1se|N6_[A-Za-z_]+|N6|minADE6|W[1-4]|CG\|F0|C\|F0|Sdonor\|F0|S\|F0|M[12]/, "", t);
           if (t ~ /[0-9]/) print "HELD a line with a digit"; else print $0 }' | cut -c1-900
echo "WORDPATH_LINES $(grep -c '^WORDPATH ' "$F")"
grep -E '^WORDPATH ' "$F" | sed -E 's/ count [0-9]+$//' | awk '{ t=$0; gsub(/2026100[678]/, "", t); if (t ~ /[0-9]/) print "HELD a line with a digit"; else print $0 }' | sort | uniq -c | sed -E 's/^ +[0-9]+ //' | head -60
echo "DATE $(date '+%F %T %z')"
