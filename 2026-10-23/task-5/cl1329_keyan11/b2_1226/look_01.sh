# Batch 2 (note 47004812 section 3, research 11, 2026-12-26): read-only look.  (1) Names and sizes, not recursive and
# no contents, of the two CL1330 T1 first-read folders (this role's own task folders) and of their restricted/<seed>
# folders, to see whether the first-read records F_statistics (which keep the per-outer-fold choices) sit there.
# (2) State of the batch-2 null run: exit codes, and the RUN / MERGE / STOP / ERROR lines of the NDPNet, AutoBot and
# Wayformer chunk outputs (DenseTNT: exit codes and DT_FILE lines only).  Writes nothing; touches no process.
set -u
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
T=/home/thsxw/cl1329_b2_01/null01
echo "STEP host $(hostname) $(date '+%F %T %z')"
for R in "$N" "$D"; do
  echo "== $R (names, not recursive)"
  ls -la "$R" | cut -c1-200
  echo "== $R/restricted"
  ls -la "$R/restricted" 2>&1 | cut -c1-200
  for S in 20261006 20261007 20261008; do
    echo "== $R/restricted/$S"
    ls -la "$R/restricted/$S" 2>&1 | cut -c1-200
  done
done
echo "== null run"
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
