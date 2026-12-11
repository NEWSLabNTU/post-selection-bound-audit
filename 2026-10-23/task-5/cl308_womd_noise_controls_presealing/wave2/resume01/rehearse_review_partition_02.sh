#!/bin/bash
# Rehearsal of review_partition_02.sh before its first real use.  Supersedes rehearse_review_partition.sh (kept
# unchanged; its output REVIEW_PARTITION_REHEARSAL_OUTPUT.txt stays).  Sends nothing.
# Why, written before this runs: the same window and argument cases for the new file, plus its new refusals.  Run mode
# is tried only where it must stop before step 1 whatever the time: N1_3 and N1b_0 (not in the run list: usage, no log)
# and N1b_2 / N2_1 (the previous partition has no status record yet: exit 93 after step 0, which also exercises the
# --strict frozen lists).  Each of those two writes only its own per-attempt run log in records/ (listed below).
# N1b_1 is NOT tried: if it ended during this rehearsal the script would really fetch it.
# usage: rehearse_review_partition_02.sh
set -u
cd "$(dirname "$0")" || exit 96
R=../records
S=review_partition_02.sh
fail=0
for P in N1_0 N1_1 N1_2 N1_3 N1b_0; do
  M=${P%_*}; A=${P##*_}
  got=$(bash "$S" --window "$M" "$A"); rc=$?
  v=$(tr -d '\r' < "$R/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt" | grep -E '^values: stage ' | cut -d' ' -f3,5 | tr -d ',:-' | tr T _)
  want="window $P $v"
  if [ "$rc" = 0 ] && [ "$got" = "$want" ]; then echo "PASS window $P: $got"
  else echo "DIFFERENT window $P: rc $rc got '$got' want '$want'"; fail=$((fail + 1)); fi
done
for args in "N2 2" "N3 0" "N1b" "" "N1b 1 x" "--window N2 2" "--window" "N1_3"; do
  # shellcheck disable=SC2086
  got=$(bash "$S" $args); rc=$?
  if [ "$rc" = 96 ] && [ "$got" = usage ]; then echo "PASS refused '$args': rc 96"
  else echo "DIFFERENT refused '$args': rc $rc output '$got'"; fail=$((fail + 1)); fi
done
before=$(ls "$R" | wc -l)
for args in "N1 3" "N1b 0"; do
  # shellcheck disable=SC2086
  got=$(bash "$S" $args); rc=$?
  if [ "$rc" = 96 ] && [ "$got" = "usage (run mode: N1b 1-3, N2 0-1)" ]; then echo "PASS run mode refuses '$args': rc 96"
  else echo "DIFFERENT run mode '$args': rc $rc output '$got'"; fail=$((fail + 1)); fi
done
after=$(ls "$R" | wc -l)
[ "$before" = "$after" ] && echo "PASS no file made by the two usage refusals ($before entries)" || { echo "DIFFERENT records entries $before -> $after"; fail=$((fail + 1)); }
got=$(bash ./review_partition_02.sh --window N1b 0 2>&1); rc=$?
[ "$rc" = 0 ] && echo "PASS run through ./ path: rc 0" || { echo "DIFFERENT ./ path: rc $rc '$got'"; fail=$((fail + 1)); }
for args in "N1b 2:N1b_1" "N2 1:N2_0"; do
  a=${args%:*}; prev=${args##*:}
  # shellcheck disable=SC2086
  got=$(bash "$S" $a); rc=$?
  last=$(printf '%s\n' "$got" | tail -n 1); log=$(printf '%s\n' "$got" | sed -n 's/^partition .* log \(records\/[^ ]*\)$/\1/p')
  if [ "$rc" = 93 ] && [ "$last" = "STOP: previous partition $prev has no status record (nothing sent)" ] \
     && printf '%s\n' "$got" | grep -q -x "step 0 frozen lists OK"; then echo "PASS run mode '$a' stops at 93 after step 0; log $log"
  else echo "DIFFERENT run mode '$a': rc $rc last '$last'"; fail=$((fail + 1)); fi
done
echo "rehearsal cases different $fail"
exit $((fail > 0))
