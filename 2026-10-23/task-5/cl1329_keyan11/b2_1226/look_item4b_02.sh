# Batch 2 item 4 part B (research 11, 2026-12-26): read-back of run item4b01 (own folder only).  Prints run.txt whole
# (it holds no DenseTNT number: DenseTNT lines go to out/densetnt only) and, from the restricted DenseTNT file, counts of
# check outcomes only (lines with match=yes, match=no, I4B_STOP; no value); digests and sizes.  Writes nothing.
set -u
S=/home/thsxw/cl1329_b2_01/item4b01
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "RUN_RC $(cat "$S/run.rc")"
sha256sum "$S/run.txt" "$S/b2_item4b_01.py" "$S/selftest.txt" "$S/out/densetnt/item4_densetnt.txt" | sed "s|$S/||"
stat -c '%n %s %a' "$S/out/densetnt/item4_densetnt.txt" | sed "s|$S/||"
F=$S/out/densetnt/item4_densetnt.txt
echo "DT_CHECK_LINES $(grep -c '^I4B_CHECK DenseTNT' "$F") MATCH_YES $(grep -c '^I4B_CHECK DenseTNT .*match=yes' "$F") MATCH_NO $(grep -c '^I4B_CHECK DenseTNT .*match=no' "$F") STOP $(grep -c '^I4B_STOP DenseTNT' "$F") LAYER_LINES $(grep -c '^I4B_LAYER DenseTNT' "$F") MENU_LINES $(grep -c '^I4B_MENU DenseTNT' "$F")"
echo "== run.txt"
cat "$S/run.txt"
echo "DATE $(date '+%F %T %z')"
