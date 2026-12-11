#!/usr/bin/env bash
# CL807 seed 07, step 6: the derivation diff the owner asked for. Writes records/S06_TO_S07_PRODUCTION_PREP.diff (new file,
# noclobber): diff -u of each seed-06 file against its seed-07 counterpart in records/s07_production_prep_r1 (five code
# files, the NAS binding, the MTR binding, the approved release against the unsigned candidate), and cmp of the NAS copy
# receipt. Prints the changed-line count per pair and the diff's digest. Runs after build_s07_prep_materials.py.
set -u
task="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$task"
p=records/s07_production_prep_r1
out=records/S06_TO_S07_PRODUCTION_PREP.diff
pairs=(
  "code/run_cl807_production_nas_r4.py $p/run_cl807_production_nas_r4.py"
  "code/cl807_nas_input_r1.py $p/cl807_nas_input_r1.py"
  "code/cl807_mtr_record_r4.py $p/cl807_mtr_record_r4.py"
  "code/run_cl807_resume_memory_v5.py $p/run_cl807_resume_memory_v5.py"
  "code/cl807_mig_memory_admission_v5.py $p/cl807_mig_memory_admission_v5.py"
  "NAS_INPUT_BINDING_S06_r1.json $p/NAS_INPUT_BINDING_S07_r1.json"
  "MTR_WATCH_BINDING_S06_RECORD_r4.json $p/MTR_WATCH_BINDING_S07_RECORD_r1.json"
  "PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json $p/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json"
)
set -o noclobber
: > "$out" || exit 1
for pair in "${pairs[@]}"; do
  set -- $pair
  diff -u "$1" "$2" >> "$out"
  n=$(diff "$1" "$2" | grep -c -E '^[<>]')
  echo "DIFF_PAIR $1 -> $2 changed_lines $n"
done
if cmp -s NAS_COPY_RECEIPT_S06.json "$p/NAS_COPY_RECEIPT_S07.json"; then
  echo "CMP NAS_COPY_RECEIPT_S06.json -> $p/NAS_COPY_RECEIPT_S07.json identical"
else
  echo "CMP NAS_COPY_RECEIPT_S06.json -> $p/NAS_COPY_RECEIPT_S07.json DIFFERENT"
fi
sha256sum "$out"
