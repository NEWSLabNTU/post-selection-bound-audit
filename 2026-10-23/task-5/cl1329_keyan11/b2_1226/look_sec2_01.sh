# Batch 2 group 2 (research 11, 2026-12-26): read the finished group-2 run's own output.  Prints run.txt of
# /home/thsxw/cl1329_b2_01/sec2run01 after a check that no line names DenseTNT (its lines went to the 0600 file; if any
# printed line named it, the script prints a count only and stops), and the name, size and digest of the files in
# out/densetnt (contents not shown).  Writes nothing; touches no process.
set -u
S=/home/thsxw/cl1329_b2_01/sec2run01
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "RC $(cat "$S/run.rc")"
N=$(grep -c 'DenseTNT' "$S/run.txt")
echo "LINES_NAMING_DENSETNT $N"
if [ "$N" != "0" ]; then echo "STOP run.txt names DenseTNT"; exit 1; fi
echo "RUN_TXT bytes $(stat -c %s "$S/run.txt") sha256 $(sha256sum "$S/run.txt" | awk '{print $1}') lines $(wc -l < "$S/run.txt")"
cut -c1-900 "$S/run.txt"
echo "== out/densetnt (name, mode, bytes, sha256; contents not shown)"
for F in "$S"/out/densetnt/*; do [ -f "$F" ] && echo "F $(basename "$F") $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"; done
echo "DATE $(date '+%F %T %z')"
