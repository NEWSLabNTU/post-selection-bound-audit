#!/usr/bin/env bash
# CL471 repack daemon on 142: for each product with a transfer marker and no repack marker, run lzf repack then element-wise verify
# (nice -n 19), up to MAXJ products at once.  Marker <product>.ok is written only if verify rc=0; <product>.FAILED stops the daemon.
# When 20 .ok markers exist, writes /d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/repack/lzf/SHA256SUMS_LZF.txt (sha256 of every file in the 20 lzf dirs).
MAXJ=${MAXJ:-6}
V=/home/thsxw/cl464/venv310/bin; T=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/tools; D=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/data; L=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/repack/lzf
XM=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/xfer/markers; RM=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/repack/markers; LOG=/d/Codex/2026-10-23/task-5/cl471_wayformer_training/records/s09_hold_drill_1/duplicate_attempt_without_0020/repack/logs
mkdir -p $RM $LOG
export PYTHONDONTWRITEBYTECODE=1
job() { p=$1; f=$LOG/repack_$p.log
  { echo "start $(date -Iseconds)"; mkdir -p $L/$p; cp -p $D/$p/file_list.pkl $L/$p/file_list.pkl
    nice -n 19 $V/python -B $T/repack_h5.py $D/$p/0.h5 $L/$p/0.h5 lzf; echo "repack rc=$?"
    nice -n 19 $V/python -B $T/verify_repack.py $D/$p/0.h5 $L/$p/0.h5; vr=$?; echo "verify rc=$vr"
    echo "end $(date -Iseconds)"; } > $f 2>&1
  if grep -q '^verify rc=0$' $f && grep -q '"differences": 0' $f; then grep -h 'REPACK\|VERIFY' $f > $RM/$p.ok; else cp $f $RM/$p.FAILED; fi
  rm -f $RM/$p.running; }
while true; do
  [ -n "$(ls $RM/*.FAILED 2>/dev/null)" ] && { echo "STOP: a repack failed verification $(date -Iseconds)"; exit 3; }
  for m in $(ls $XM/*.verified 2>/dev/null); do
    p=$(basename $m .verified)
    [ -e $RM/$p.ok ] || [ -e $RM/$p.running ] && continue
    [ "$(ls $RM/*.running 2>/dev/null | wc -l)" -ge $MAXJ ] && break
    [ -e $L/$p/0.h5 ] && { echo "stale partial $L/$p/0.h5 -> moved aside"; mv $L/$p/0.h5 $L/$p/0.h5.stale.$(date +%s); }
    touch $RM/$p.running; echo "launch $p $(date -Iseconds)"; job $p &
  done
  n=$(ls $RM/*.ok 2>/dev/null | wc -l)
  if [ "$n" -ge 20 ] && [ ! -e $L/SHA256SUMS_LZF.txt ] && [ -z "$(ls $RM/*.running 2>/dev/null)" ]; then
    echo "all 20 ok; writing SHA256SUMS_LZF $(date -Iseconds)"
    (cd $L && nice -n 19 sha256sum $(ls -d train-s02-batch-*/ | sed 's#/$##' | while read d; do echo $d/0.h5 $d/file_list.pkl; done) > SHA256SUMS_LZF.txt.part && mv SHA256SUMS_LZF.txt.part SHA256SUMS_LZF.txt)
    echo "SHA256SUMS_LZF written $(date -Iseconds)"; wc -l $L/SHA256SUMS_LZF.txt; exit 0
  fi
  sleep 1
done
