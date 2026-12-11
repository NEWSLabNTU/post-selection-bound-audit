#!/bin/bash
# Rehearsal of review_partition.sh before its first real use (CL566 section 3).  Sends nothing, writes nothing.
# Why, written before this runs: the script derives the headroom window from the stage lines of RAW.txt.  For the five
# reviewed partitions the expected window is the 'values: stage A to B' line of each saved check output (printed by
# check_partition.py from the same stage log, by other code).  Also: bad arguments are refused (exit 96, "usage"), and
# run mode refuses an already reviewed partition before running anything (exit 95, no run log created).
# usage: rehearse_review_partition.sh
set -u
cd "$(dirname "$0")" || exit 96
R=../records
fail=0
for P in N1_0 N1_1 N1_2 N1_3 N1b_0; do
  M=${P%_*}; A=${P##*_}
  got=$(bash review_partition.sh --window "$M" "$A"); rc=$?
  v=$(tr -d '\r' < "$R/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt" | grep -E '^values: stage ' | cut -d' ' -f3,5 | tr -d ',:-' | tr T _)
  want="window $P $v"
  if [ "$rc" = 0 ] && [ "$got" = "$want" ]; then echo "PASS window $P: $got"
  else echo "DIFFERENT window $P: rc $rc got '$got' want '$want'"; fail=$((fail + 1)); fi
done
for args in "N2 2" "N3 0" "N1b" "" "N1b 1 x" "--window N2 2" "--window"; do
  # shellcheck disable=SC2086
  got=$(bash review_partition.sh $args); rc=$?
  if [ "$rc" = 96 ] && [ "$got" = usage ]; then echo "PASS refused '$args': rc 96"
  else echo "DIFFERENT refused '$args': rc $rc output '$got'"; fail=$((fail + 1)); fi
done
before=$(ls "$R" | wc -l)
got=$(bash review_partition.sh N1_3 2>&1); rc=$?
[ "$rc" = 96 ] && [ "$got" = usage ] && echo "PASS refused 'N1_3' (one argument): rc 96" || { echo "DIFFERENT 'N1_3': rc $rc '$got'"; fail=$((fail + 1)); }
got=$(bash review_partition.sh N1 3 2>&1); rc=$?
after=$(ls "$R" | wc -l)
if [ "$rc" = 95 ] && [ "$got" = "STOP: exists: records/review_pos_20261008_N1_3 (nothing run)" ] && [ "$before" = "$after" ] \
   && [ ! -e "$R/REVIEW_PARTITION_N1_3_RUN_LOG.txt" ]; then echo "PASS run mode refuses reviewed N1_3: rc 95, records entries $before -> $after"
else echo "DIFFERENT run mode N1_3: rc $rc output '$got' records entries $before -> $after"; fail=$((fail + 1)); fi
echo "rehearsal cases different $fail"
exit $((fail > 0))
