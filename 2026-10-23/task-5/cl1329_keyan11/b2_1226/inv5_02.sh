# Batch 2 item 5 (design page 7d8f538e section 9 step 1, research 11, 2026-12-26), second read-only look at the four
# WOMD first-read roots on 241: prints small administrative files (exit, wait, status, capture, environment, outer,
# returned, cpu-independent, ADMIN_PRIVATE; each at most 4 KiB, first 1,500 characters), and from larger configuration
# and log files only the lines that name a path with converted/truth/label/annotation, or a time, memory or thread
# setting (at most 40 lines each, 300 characters).  No restricted/ file, no journal/ or reader-journal/ entry, no truth
# file is opened.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
T=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
W=/home/thsxw/WF-MAIN-CL1313-a01
small() {
  for F in "$@"; do
    if [ -f "$F" ]; then
      S=$(stat -c %s "$F")
      if [ "$S" -le 4096 ]; then echo "== SMALL $F bytes=$S"; head -c 1500 "$F" | tr '\n' ' ' | cut -c1-1500; echo; else echo "== SKIP_BIG $F bytes=$S"; fi
    else echo "== ABSENT $F"; fi
  done
}
pick() {
  F=$1
  if [ -f "$F" ]; then
    echo "== PICK $F bytes=$(stat -c %s "$F")"
    grep -n -i -E 'convert|truth|label|annotat|rss|peak|vmhwm|memory|mem_|seconds|elapsed|duration|thread|omp_|mkl_|openblas|taskset|cores|cpu' "$F" | head -40 | cut -c1-300
  else echo "== ABSENT $F"; fi
}
small $N/admin/exit.json $N/admin/environment.json $N/launch/session.json $N/launch/dry_formal.txt
pick $N/admin/child.txt
pick $N/admin/log.jsonl
pick $N/launch/RELEASE.md
small $T/outer $T/returned $T/cpu-independent $T/handoff $T/start $T/spawn $T/prepared $T/go
pick $T/session
pick $T/KIT24.json
pick $T/T1.private
pick $T/facts
small $A/audit/reader.exit $A/run-root/run/STATUS.json $A/capture/20261006.out $A/capture/20261007.out $A/capture/20261008.out $A/capture/joint.out $A/history/20261006.jsonl
pick $A/bindings/config.json
pick $A/bindings/FORMAL_LAUNCH.json
pick $A/audit/FORMAL_PRELAUNCH.json
for s in 06 07 08; do
  small $W/WF-MAIN-CL1313-$s-a01/exit.json $W/WF-MAIN-CL1313-$s-a01/wait.json $W/WF-MAIN-CL1313-$s-a01/start.json $W/WF-MAIN-CL1313-$s-a01/private/ADMIN_PRIVATE.json
done
small $W/internal.json $W/WF-MAIN-CL1313-06-a01/command.json
pick $W/WF-MAIN-CL1313-06-a01/prelog.json
pick $W/WF-MAIN-CL1313-06-a01/transaction.json
echo "DATE $(date '+%F %T %z')"
