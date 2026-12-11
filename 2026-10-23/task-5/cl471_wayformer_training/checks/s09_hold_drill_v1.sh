#!/usr/bin/env bash
# CL522 section 4: stand-in drill of "hold the sums with one regular *.running file".  Local only; 142 is not touched.
# usage: bash checks/s09_hold_drill_v1.sh NEW_DIR_NAME_UNDER_records
# Runs a copy of remote/repack_daemon.sh with two substitutions: /tmp3/thsxw_wf -> the stand-in, sleep 120 -> sleep 1.
# No transfer markers exist, so no repack job runs: only lines 18-31 are exercised.  Expectations are written here, before the run.
# Compared per case: exit code, number of sums lines, whether the .part exists.  Not covered: jobs, hashing time, the formal daemon, ENOSPC.
set -C
H="$(cd "$(dirname "$0")/.." && pwd)"
R="$H/records/$1"
mkdir "$R" || exit 2
echo "repack_daemon $(sha256sum < "$H/remote/repack_daemon.sh" | cut -c1-64)"
bad=0
total=0
world() {  # $1 case name, $2 the batch numbers as product suffixes
  W="$R/$1"
  mkdir -p "$W/repack/lzf" "$W/repack/markers" "$W/repack/logs" "$W/xfer/markers"
  for p in $2; do
    mkdir "$W/repack/lzf/$p"
    echo x > "$W/repack/lzf/$p/0.h5"
    echo y > "$W/repack/lzf/$p/file_list.pkl"
    echo ok > "$W/repack/markers/$p.ok"
  done
  sed -e "s#/tmp3/thsxw_wf#$W#g" -e "s#sleep 120#sleep 1#" "$H/remote/repack_daemon.sh" > "$W/repack_daemon_copy.sh"
}
judge() {  # $1 case, $2 rc, $3 expected rc, $4 expected sums lines
  S="$R/$1/repack/lzf/SHA256SUMS_LZF.txt"
  n=0
  [ -f "$S" ] && n=$(wc -l < "$S")
  part=no
  [ -e "$S.part" ] && part=yes
  total=$((total + 1))
  if [ "$2" = "$3" ] && [ "$n" = "$4" ] && [ "$part" = no ]; then r=OK; else r=DIFF; bad=$((bad + 1)); fi
  echo "$r $1 rc=$2/$3 sums_lines=$n/$4 part=$part"
}
P20=$(for i in $(seq -w 1 20); do echo "train-s02-batch-00$i-wayformer-full"; done)
DUP=$(for i in $(seq -w 1 19); do echo "train-s02-batch-00$i-wayformer-full"; done; echo train-s02-batch-0007-wayformer-full-a2)

world no_hold "$P20"
timeout 40 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1
judge no_hold $? 0 40

world hold_file "$P20"
echo hold > "$W/repack/markers/HOLD_CL522.running"
timeout 8 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1
judge hold_file $? 124 0

world hold_empty_dir_is_no_hold "$P20"
mkdir "$W/repack/markers/HOLD_CL522.running"
timeout 40 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1
judge hold_empty_dir_is_no_hold $? 0 40

world hold_then_release "$P20"
echo hold > "$W/repack/markers/HOLD_CL522.running"
timeout 60 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1 &
c=$!
sleep 5
if [ -e "$W/repack/lzf/SHA256SUMS_LZF.txt" ]; then echo "DIFF hold_then_release sums before the release"; bad=$((bad + 1)); fi
mv -n "$W/repack/markers/HOLD_CL522.running" "$W/repack/markers/HOLD_CL522.released"
wait $c
judge hold_then_release $? 0 40

world duplicate_attempt_without_0020 "$DUP"
timeout 40 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1
judge duplicate_attempt_without_0020 $? 0 40

world duplicate_attempt_with_hold "$DUP"
echo hold > "$W/repack/markers/HOLD_CL522.running"
timeout 8 bash "$W/repack_daemon_copy.sh" > "$W/out" 2>&1
judge duplicate_attempt_with_hold $? 124 0

if [ $bad = 0 ]; then echo "HOLD_DRILL cases=$total differences=0 PASS"; exit 0; fi
echo "HOLD_DRILL cases=$total differences=$bad FAIL"
exit 1
