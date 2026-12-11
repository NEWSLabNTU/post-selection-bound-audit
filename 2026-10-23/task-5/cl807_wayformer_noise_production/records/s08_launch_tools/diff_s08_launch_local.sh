#!/usr/bin/env bash
# diff_s08_launch_local.sh: PC-only diffs of the seed-08 launch scripts against their seed-07 sources.
# Writes four new files in records/ (noclobber: an existing name stops the script) and prints, per pair,
# the numbers of '<' and '>' lines. diff exit 1 (files differ) is expected; exit 2 stops.
set -u
set -o noclobber
R="D:/Codex/2026-10-23/task-5/cl807_wayformer_noise_production/records"
pair() {
  local a="$1" b="$2" out="$R/$3" rc
  diff "$a" "$b" > "$out"; rc=$?
  if [ "$rc" -gt 1 ]; then echo "STOP diff rc $rc for $3"; exit 2; fi
  printf '%s rc=%s old_lines=%s new_lines=%s\n' "$3" "$rc" "$(grep -c '^<' "$out")" "$(grep -c '^>' "$out")"
}
pair "$R/start_s07_production_r2_142.sh" "$R/start_s08_production_r1_142.sh" DIFF_START_S07_TO_S08_PRODUCTION.txt
pair "$R/start_s08_production_r1_142.sh" "$R/start_s08_production_r1_endaware_142.sh" DIFF_START_S08_PLAIN_TO_ENDAWARE.txt
pair "$R/read_s07_production_progress_142.sh" "$R/read_s08_production_progress_142.sh" DIFF_READ_PROGRESS_S07_TO_S08.txt
pair "$R/s07_prep_tools_r2/watch_s07_production_r1.sh" "$R/s08_launch_tools/watch_s08_production_r1.sh" DIFF_WATCH_S07_TO_S08.txt
echo DIFF_S08_LAUNCH_DONE
