# Batch 2 (research 11, 2026-12-26): state of the batch-2 null run and the group-2 run only (exit codes; RUN / MERGE /
# NULL / TIGHT / SUMMARY / STOP / ERROR lines of NDPNet, AutoBot, Wayformer; DenseTNT exit codes and DT_FILE lines only;
# group-2 run: exit code and LOADED / MATRIX / COMMON / DRAWS / STOP / ERROR lines).  Writes nothing; touches no process.
set -u
T=/home/thsxw/cl1329_b2_01/null01
S=/home/thsxw/cl1329_b2_01/sec2run01
echo "STEP host $(hostname) $(date '+%F %T %z')"
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
for M in NDPNet AutoBot Wayformer; do
  for F in "$T"/admin/run_${M}_*.txt "$T"/admin/merge_$M.txt; do
    [ -f "$F" ] && grep -H -E '^(RUN|MERGE|NULL|TIGHT|SUMMARY_FILE|STOP|ERROR|OPEN_CHECK)' "$F" | sed 's#.*/admin/##' | cut -c1-260
  done
done
for F in "$T"/admin/run_DenseTNT_*.txt "$T"/admin/merge_DenseTNT.txt; do
  [ -f "$F" ] && grep -H -E '^(DT_FILE|STOP|ERROR|OPEN_CHECK|RUN checks)' "$F" | sed 's#.*/admin/##' | cut -c1-260
done
[ -f "$S/run.rc" ] && echo "SEC2_RC $(cat "$S/run.rc")"
[ -f "$S/run.txt" ] && grep -E '^(LOADED|MATRIX|COMMON|DRAWS|KS_MODEL seconds|CROSS|DONE|DT_FILE|STOP|ERROR|OPEN_CHECK)' "$S/run.txt" | cut -c1-260
ps -eo pid,psr,etime,rss,args | grep -F /home/thsxw/cl1329_b2_01/ | grep -v grep | awk '{print $1, $2, $3, $4, $7, $8, $9, $10}' | cut -c1-200
echo "MEM_AVAIL_KIB $(awk '/MemAvailable/{print $2}' /proc/meminfo)"
date '+DATE %F %T %z'
