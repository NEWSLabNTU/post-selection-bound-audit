# Batch 2 second part (research 11, 2026-12-26): read the 115-window identifier run's own output in
# /home/thsxw/cl1329_b2_01/k115run01 (run.rc, run.txt; NDPNet and Wayformer identifiers only, no values) and the
# name, size and digest of out/k115_windows.txt.  Writes nothing; touches no process.
set -u
S=/home/thsxw/cl1329_b2_01/k115run01
echo "STEP host $(hostname) $(date '+%F %T %z')"
ps -eo pid,etime,rss,args | grep -F "$S/b2_k115_01.py" | grep -v grep | cut -c1-160
[ -f "$S/run.rc" ] && echo "RC $(cat "$S/run.rc")" || echo "RC none yet"
echo "RUN_TXT bytes $(stat -c %s "$S/run.txt") sha256 $(sha256sum "$S/run.txt" | awk '{print $1}') lines $(wc -l < "$S/run.txt")"
cut -c1-1500 "$S/run.txt"
for F in "$S"/out/*; do [ -f "$F" ] && echo "F $(basename "$F") $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"; done
echo "DATE $(date '+%F %T %z')"
