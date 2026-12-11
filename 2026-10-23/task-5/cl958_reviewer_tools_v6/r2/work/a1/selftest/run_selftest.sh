#!/bin/bash
# commit_gate v5 self-test: each case has an expected exit code; the script exits 1 if any outcome differs.
cd "$(dirname "$0")" && rm -f work_* out_* CLAIMS_work_* *.nowfill results.tmp 2>/dev/null; : > results.tmp
declare -A EXP=( [good_input.md]=0 [g02_no_truth_readonly.md]=0 [b01_no_claims.md]=1 [b02_invented_tag.md]=1 [b03_text_after.md]=1 [b04_no_tier.md]=1 [b05_tier_low_for_action.md]=1 [b06_approve_no_exec.md]=1 [b07_outside.md]=1 [b08_protected.md]=1 [b09_digest_wrong_tag.md]=1 [b10_typed_time.md]=1 [b11_only_untagged.md]=1 [b12_run_empty_claims.md]=1 [b13_glob_protected.md]=1 [b14_no_action.md]=1 [g03_scope_only.md]=0 [b15_status_untagged.md]=1 [g04_status_tagged.md]=0 [b16_code_assert_untagged.md]=1 [b17_code_assert_impossible.md]=1 [b18_nocode_undefined.md]=1 [b19_nocode_empty_reason.md]=1 [g05_code_assert_tagged.md]=0 [g06_code_assert_nocode.md]=0 [g07_code_in_fence.md]=0 )
bad=0
for f in "${!EXP[@]}"; do
  cp "$f" "work_$f"; T5_ROOT="$PWD/tree" python3 ../commit_gate.py "work_$f" > "out_$f.txt"; got=$?
  [ "$got" = "${EXP[$f]}" ] && s=ok || { s=MISMATCH; bad=1; }
  echo "$s $f expected=${EXP[$f]} got=$got $(grep -m1 -E '^(no |text|claim|tier|action|line [0-9]+:)' "out_$f.txt")" >> results.tmp
done
sort results.tmp; rm -f results.tmp 2>/dev/null; : > results.tmp
T5_ROOT="$PWD/tree" python3 ../commit_gate.py work_good_input.md > out_rerun_good.txt; g=$?
[ "$g" = 0 ] && echo "ok rerun of filled good expected=0 got=$g" || { echo "MISMATCH rerun of filled good got=$g"; bad=1; }
sed -i -E 's/^(Written )[0-9-]+ [0-9:]+/\12026-01-01 00:00/' work_good_input.md
T5_ROOT="$PWD/tree" python3 ../commit_gate.py work_good_input.md > out_edited_time.txt; e=$?
[ "$e" = 1 ] && echo "ok edited filled time expected=1 got=$e" || { echo "MISMATCH edited filled time got=$e"; bad=1; }
cp good_input.md work_stale.md
T5_ROOT="$PWD/tree" python3 ../commit_gate.py work_stale.md --expect-sha 0000000000000000000000000000000000000000000000000000000000000000 > out_stale.txt; s=$?
[ "$s" = 2 ] && echo "ok stale draft refused before checking expected=2 got=$s" || { echo "MISMATCH stale draft got=$s"; bad=1; }
exit $bad
