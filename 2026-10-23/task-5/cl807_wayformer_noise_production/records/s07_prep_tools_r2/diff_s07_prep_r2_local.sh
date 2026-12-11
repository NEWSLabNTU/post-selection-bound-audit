#!/usr/bin/env bash
# CL807 seed 07 release r2: the r1 -> r2 diff of every staged file, paired by role (supplement 03 section 4).
# Byte-identical pairs print "IDENTICAL <sha256>"; the others print their unified diff. The NAS copy receipt (600 KB) is
# compared by digest alone. Writes nothing; run with output redirected to a new records file.
set -u
cd "$(dirname "$0")/.." || exit 2
pairs='run_cl807_production_nas_r4.py:run_cl807_production_nas_r4.py
cl807_nas_input_r1.py:cl807_nas_input_r1.py
cl807_mtr_record_r4.py:cl807_mtr_record_r4.py
run_cl807_resume_memory_v5.py:run_cl807_resume_memory_v5.py
cl807_mig_memory_admission_v5.py:cl807_mig_memory_admission_v5.py
NAS_COPY_RECEIPT_S07.json:NAS_COPY_RECEIPT_S07.json
NAS_INPUT_BINDING_S07_r1.json:NAS_INPUT_BINDING_S07_r2.json
MTR_WATCH_BINDING_S07_RECORD_r1.json:MTR_WATCH_BINDING_S07_RECORD_r1.json
PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json:PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json
PREP_SHA256.txt:PREP_SHA256.txt'
echo "$pairs" | while IFS=: read -r a b; do
    f1="s07_production_prep_r1/$a"; f2="s07_production_prep_r2/$b"
    h1=$(sha256sum "$f1" | cut -d' ' -f1); h2=$(sha256sum "$f2" | cut -d' ' -f1)
    if [ "$h1" = "$h2" ]; then echo "=== $a -> $b: IDENTICAL $h1"; continue; fi
    echo "=== $a -> $b: r1 $h1, r2 $h2"
    case "$a" in NAS_COPY_RECEIPT_S07.json) echo "(compared by digest only)";; *) diff -u "$f1" "$f2";; esac
done
echo "=== end"
