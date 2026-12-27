# F_statistics opening, step 2 readback (research 11, 2026-12-26): the key-name run's own output in
# /home/thsxw/cl1329_b2_01/fstatkeys01 (run.rc, run.txt: key names, NDPNet row-key counts, digests; no value) and the
# name, mode, size and digest of out/densetnt/fstat_keys_densetnt.txt (its content is not printed).  Writes nothing.
set -u
S=/home/thsxw/cl1329_b2_01/fstatkeys01
echo "STEP host $(hostname) $(date '+%F %T %z')"
[ -f "$S/run.rc" ] && echo "RC $(cat "$S/run.rc")" || echo "RC none yet"
echo "RUN_TXT bytes $(stat -c %s "$S/run.txt") sha256 $(sha256sum "$S/run.txt" | awk '{print $1}') lines $(wc -l < "$S/run.txt")"
cut -c1-400 "$S/run.txt" | head -1500
for F in "$S"/out/densetnt/*; do [ -f "$F" ] && echo "F $F $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"; done
echo "DATE $(date '+%F %T %z')"
