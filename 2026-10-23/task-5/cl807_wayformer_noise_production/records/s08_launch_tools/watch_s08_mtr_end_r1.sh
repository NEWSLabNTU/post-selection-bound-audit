#!/usr/bin/env bash
# watch_s08_mtr_end_r1.sh: local loop for the owner's 21:42 MTR end check (read-only on 142).
# Every read is at least 15 min after the previous one: poll_s08_mtr_end_142.sh through ssh142 into
# records/CL807_S08_MTR_END_POLL_NN_RAW.txt (exclusive name). When a poll shows the end record present, it waits
# 60 s (the trainer creates the record and then writes it), runs check_s08_mtr_end_142.sh once into
# records/CL807_S08_MTR_END_CHECK_RAW.txt and exits 0 (check passed) or 1 (check failed).
# Other exits: 2 a poll without the expected lines (142 unreachable or read failed); 3 an output name exists;
# 5 the MTR process is gone or replaced with no end record (report, no check). It signals nothing on 142.
# Usage: watch_s08_mtr_end_r1.sh <next poll index> <epoch seconds of the last 142 read start, 0 for none>
set -u
T5="D:/Codex/2026-10-23/task-5"
P="$T5/cl807_wayformer_noise_production/records"
TOOLS="$P/s08_launch_tools"
n=${1:?next poll index}
last=${2:?epoch seconds of the last read start}
cd "$T5" || exit 4
while :; do
  now=$(date +%s)
  wait=$(( last + 905 - now ))
  [ "$wait" -gt 0 ] && sleep "$wait"
  out=$(printf "%s/CL807_S08_MTR_END_POLL_%02d_RAW.txt" "$P" "$n")
  if [ -e "$out" ]; then echo "exists $out"; exit 3; fi
  last=$(date +%s)
  { echo "=== local start $(date '+%F %T')"
    PYTHONIOENCODING=utf-8 python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 \
      --script "$TOOLS/poll_s08_mtr_end_142.sh" --timeout 120
    echo "rc=$?"
    echo "=== local end $(date '+%F %T')"; } > "$out" 2>&1
  rec=$(grep -o '^MTR_END_RECORD [a-z]*' "$out")
  pid=$(grep -o '^MTR_PID 632320 [a-z_ ]*' "$out" | sed 's/ *$//')
  echo "poll $n $(date '+%T') ${rec:-none} / ${pid:-none}"
  if [ -z "$rec" ] || [ -z "$pid" ]; then echo "poll $n: expected lines missing"; exit 2; fi
  if [ "$rec" = "MTR_END_RECORD present" ]; then
    check="$P/CL807_S08_MTR_END_CHECK_RAW.txt"
    if [ -e "$check" ]; then echo "exists $check"; exit 3; fi
    sleep 60
    { echo "=== local start $(date '+%F %T')"
      PYTHONIOENCODING=utf-8 python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 \
        --script "$TOOLS/check_s08_mtr_end_142.sh" --timeout 300
      echo "rc=$?"
      echo "=== local end $(date '+%F %T')"; } > "$check" 2>&1
    if grep -q '"result": "PASS"' "$check" && grep -q '^S08_FOLDER_LISTING_UNCHANGED' "$check"; then
      echo "check PASS $(date '+%T')"; exit 0
    fi
    echo "check FAIL $(date '+%T')"; exit 1
  fi
  if [ "$pid" != "MTR_PID 632320 alive same_process" ]; then
    echo "MTR process gone or replaced with no end record at poll $n"; exit 5
  fi
  n=$((n + 1))
done
