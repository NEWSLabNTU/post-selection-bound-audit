#!/usr/bin/env bash
# CL807 seed 08, step 6: the seed-07 signed r2 -> seed-08 diff of every staged file, paired by role, plus the seed-bound
# gate script (code/run_cl807_s07.py -> run_cl807_s08.py) and the MTR query (s07 -> s08 tool).
# Byte-identical pairs print "IDENTICAL <sha256>"; the others print their unified diff. The NAS copy receipt (600 KB) is
# compared by digest alone. Writes nothing; run with output redirected to a new records file.
set -u
cd "$(dirname "$0")/.." || exit 2
pairs='s07_production_prep_r2/run_cl807_production_nas_r4.py:s08_production_prep_r1/run_cl807_production_nas_r4.py
s07_production_prep_r2/cl807_nas_input_r1.py:s08_production_prep_r1/cl807_nas_input_r1.py
s07_production_prep_r2/cl807_mtr_record_r4.py:s08_production_prep_r1/cl807_mtr_record_r4.py
s07_production_prep_r2/run_cl807_resume_memory_v5.py:s08_production_prep_r1/run_cl807_resume_memory_v5.py
s07_production_prep_r2/cl807_mig_memory_admission_v5.py:s08_production_prep_r1/cl807_mig_memory_admission_v5.py
s07_production_prep_r2/NAS_COPY_RECEIPT_S07.json:s08_production_prep_r1/NAS_COPY_RECEIPT_S08.json
s07_production_prep_r2/NAS_INPUT_BINDING_S07_r2.json:s08_production_prep_r1/NAS_INPUT_BINDING_S08_r1.json
s07_production_prep_r2/MTR_WATCH_BINDING_S07_RECORD_r1.json:s08_production_prep_r1/MTR_WATCH_BINDING_S08_RECORD_r1.json
s07_production_prep_r2/PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json:s08_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json
s07_production_prep_r2/PREP_SHA256.txt:s08_production_prep_r1/PREP_SHA256.txt
../code/run_cl807_s07.py:../code/run_cl807_s08.py
s07_prep_tools/read_s07_mtr_identity_142.sh:s08_prep_tools/read_s08_mtr_identity_142.sh'
echo "$pairs" | while IFS=: read -r f1 f2; do
    h1=$(sha256sum "$f1" | cut -d' ' -f1); h2=$(sha256sum "$f2" | cut -d' ' -f1)
    if [ "$h1" = "$h2" ]; then echo "=== $f1 -> $f2: IDENTICAL $h1"; continue; fi
    echo "=== $f1 -> $f2: 07 $h1, 08 $h2"
    case "$f1" in *NAS_COPY_RECEIPT_S07.json) echo "(compared by digest only)";; *) diff -u "$f1" "$f2";; esac
done
echo "=== end"
