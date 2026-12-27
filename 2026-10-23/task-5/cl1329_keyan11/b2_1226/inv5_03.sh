# Batch 2 item 5 (design page 7d8f538e section 9 step 1, research 11, 2026-12-26), third read-only look: from the
# four first-read roots' configuration, release and admission files, prints only the quoted strings that are absolute
# paths (deduplicated, at most 60 per file) and the values of keys naming code roots, digests of code and memory; the
# truth files these paths name are not opened.  AutoBot history lines are filtered to event names and times.  No
# restricted/, journal/ or reader-journal/ entry is opened.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
T=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
W=/home/thsxw/WF-MAIN-CL1313-a01
paths() {
  F=$1
  if [ -f "$F" ]; then
    echo "== PATHS $F"
    grep -o -E '"/(home|mnt)/[^"]{1,240}"' "$F" | sort -u | head -60
  else echo "== ABSENT $F"; fi
}
keys() {
  F=$1; shift
  if [ -f "$F" ]; then
    echo "== KEYS $F"
    for k in "$@"; do grep -o -E "\"$k\": ?(\"[^\"]{0,200}\"|[0-9.e+-]{1,30}|true|false|null)" "$F" | head -6; done
  else echo "== ABSENT $F"; fi
}
paths $N/launch/session.json
paths $N/launch/RELEASE.md
keys $N/launch/session.json truth_root label_root code_root worker_bytes kernel_memory_bytes
paths $T/session
paths $T/facts
paths $T/T1.private
paths $T/KIT24.json
keys $T/facts code_root reader truth_root label_root
paths $A/bindings/config.json
keys $A/bindings/config.json annotation_path truth_root label_root blas_threads threads omp_num_threads
paths $A/bindings/FORMAL_LAUNCH.json
paths $A/audit/FORMAL_PRELAUNCH.json
for s in 20261006 20261007 20261008; do
  echo "== HISTORY $s"
  grep -o -E '"(event|step|path_identity|time|state|category|peak[a-z_]*|maxrss[a-z_]*|vm[a-z]*)": ?("[^"]{0,80}"|[0-9]+|null|true|false)' $A/history/$s.jsonl | tr '\n' ' ' | cut -c1-1500; echo
done
paths $W/WF-MAIN-CL1313-06-a01/prelog.json
paths $W/WF-MAIN-CL1313-06-a01/transaction.json
paths $W/WF-MAIN-CL1313-06-a01/command.json
paths $W/WF-MAIN-CL1313-06-a01/intent.json
paths $W/prelabel/command.json
keys $W/WF-MAIN-CL1313-06-a01/transaction.json deployment code code_root
echo "DATE $(date '+%F %T %z')"
