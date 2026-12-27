# Batch 2 (research 11, 2026-12-26): state of the batch-2 null run only (exit codes; RUN / MERGE / STOP / ERROR lines of
# NDPNet, AutoBot, Wayformer; DenseTNT exit codes and DT_FILE lines only).  Writes nothing; touches no process.
set -u
T=/home/thsxw/cl1329_b2_01/null01
echo "STEP host $(hostname) $(date '+%F %T %z')"
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
for M in NDPNet AutoBot Wayformer; do
  for F in "$T"/admin/run_${M}_*.txt "$T"/admin/merge_$M.txt; do
    [ -f "$F" ] && grep -H -E '^(RUN|MERGE|STOP|ERROR|OPEN_CHECK)' "$F" | sed 's#.*/admin/##' | cut -c1-260
  done
done
for F in "$T"/admin/run_DenseTNT_*.txt "$T"/admin/merge_DenseTNT.txt; do
  [ -f "$F" ] && grep -H -E '^(DT_FILE|STOP|ERROR|OPEN_CHECK|RUN checks)' "$F" | sed 's#.*/admin/##' | cut -c1-260
done
ps -eo pid,psr,etime,rss,args | grep -F /home/thsxw/cl1329_b2_01/b2_null_run_01.py | grep -v grep | awk '{print $1, $2, $3, $4, $9, $10, $13}'
echo "MEM_AVAIL_KIB $(awk '/MemAvailable/{print $2}' /proc/meminfo)"
date '+DATE %F %T %z'
