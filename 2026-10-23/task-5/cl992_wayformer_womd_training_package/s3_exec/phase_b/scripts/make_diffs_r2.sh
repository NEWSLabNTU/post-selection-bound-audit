#!/bin/bash
# CL992-S3 phase B: unified diffs of each r2 copy against its original (plan r2 section 1), into phase_b/diffs/.
# Writes only new files there (refuses an existing diffs folder).  Each line of diffs/INDEX.txt: copy, original,
# their SHA-256, the diff file, and its count of changed lines.  usage: bash make_diffs_r2.sh PHASE_B_DIR T5_DIR
set -u
B=$1; T=$2; C=$T/cl211_womd_train_repilot/full_code; A=$B/../phase_a/scripts; S=$B/scripts; D=$B/diffs
test ! -e "$D" || { echo "STOP: $D exists"; exit 6; }
mkdir "$D"
pairs="s3_config_wf.py|$C/config_pilot.py
s3_write_wf.py|$C/write_native_pilot.py
s3_read_all_wf.py|$C/final_reader.py
s3_run_shard.sh|$C/run_shard.sh
s3_paths_wf.py|$C/paths_cl208.py
s3_controller_wf.py|$C/controller.py
writer_bindings_142.json|$C/writer_bindings.json
s3checks_r2.py|$A/s3checks.py"
echo "$pairs" | while IFS='|' read -r copy orig; do
  out=$D/${copy}.diff
  diff -u --label "original/$(basename "$orig")" --label "r2/$copy" "$orig" "$S/$copy" > "$out"
  rc=$?
  [ $rc -le 1 ] || { echo "STOP: diff rc $rc for $copy"; exit 7; }
  n=$(grep -c '^[-+][^-+]' "$out")
  printf '%s %s | %s %s | %s changed_lines=%s\n' "$(sha256sum "$S/$copy" | cut -c1-64)" "$copy" \
    "$(sha256sum "$orig" | cut -c1-64)" "$orig" "$(basename "$out")" "$n" >> "$D/INDEX.txt"
done
cat "$D/INDEX.txt"
