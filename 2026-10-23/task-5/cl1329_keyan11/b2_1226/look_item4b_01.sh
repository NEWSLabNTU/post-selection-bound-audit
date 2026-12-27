# Batch 2 item 4 part B (research 11, 2026-12-26): read-only status of run item4b01 (own folder only): the process,
# run.rc, the size of run.txt and its lines that carry no DenseTNT number (part B lines, checks, stops, errors).
# Writes nothing; touches no process.
set -u
S=/home/thsxw/cl1329_b2_01/item4b01
echo "STEP host $(hostname) $(date '+%F %T %z')"
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$S/b2_item4b_01.py" | grep -v grep | cut -c1-160
[ -f "$S/run.rc" ] && echo "RUN_RC $(cat "$S/run.rc")"
echo "RUN_TXT_BYTES $(stat -c %s "$S/run.txt") LINES $(wc -l < "$S/run.txt")"
grep -n -E "^(I4B_|STOP|ERROR|Traceback|DONE|DRAWS|OPEN_|DT_FILE|  File|[A-Za-z]*Error)" "$S/run.txt" | head -80 | cut -c1-400
tail -3 "$S/run.txt" | cut -c1-300
ls -la "$S/out" "$S/out/densetnt" 2>/dev/null | cut -c1-120
echo "DATE $(date '+%F %T %z')"
