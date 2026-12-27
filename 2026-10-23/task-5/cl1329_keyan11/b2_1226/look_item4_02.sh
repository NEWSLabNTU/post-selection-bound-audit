# Batch 2 item 4 part A, version 02 run (research 11, 2026-12-26): read the run's own output in /home/thsxw/cl1329_b2_01/item4run02
# (run.rc, run.txt; run.txt carries no DenseTNT number) and the name, mode, size and digest of the output files,
# including out/densetnt/item4_densetnt.txt (its content is not printed).  While the run is going, the last 5 lines
# only.  Writes nothing; touches no process.
set -u
S=/home/thsxw/cl1329_b2_01/item4run02
echo "STEP host $(hostname) $(date '+%F %T %z')"
ps -eo pid,etime,rss,args | grep -F "$S/b2_item4_02.py" | grep -v grep | cut -c1-160
echo "RUN_TXT bytes $(stat -c %s "$S/run.txt") sha256 $(sha256sum "$S/run.txt" | awk '{print $1}') lines $(wc -l < "$S/run.txt")"
if [ -f "$S/run.rc" ]; then
  echo "RC $(cat "$S/run.rc")"
  cut -c1-2500 "$S/run.txt"
else
  echo "RC none yet"
  tail -n 5 "$S/run.txt" | cut -c1-300
fi
for F in "$S"/out/* "$S"/out/densetnt/*; do [ -f "$F" ] && echo "F $F $(stat -c '%a %s' "$F") $(sha256sum "$F" | awk '{print $1}')"; done
echo "DATE $(date '+%F %T %z')"
