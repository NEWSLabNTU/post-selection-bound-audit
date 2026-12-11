#!/bin/bash
# CL999D A9 on the PC (run from T5 with Git bash): how often the list recording ids occur in every CL999D file
# (code, scripts, records, transfer public files, plan) and in my 29 CL999D SSH calls (request, stdout, stderr, meta).
# Then the self-test: the same counter on the list itself must find more than 0.
# Also counts, per file, lines that carry a window-id-form anchor timestamp ("|" + 16 digits + "|"); ids are not printed.
set -u
E=cl999_heldout_protected_build_prep/exec_build/cl999d
S=cl131_post_seed2_tools/phase_b/ssh_log
LIST="$1"
CALLS="6372 6373 6374 6376 6377 6378 6379 6383 6384 6385 6386 6387 6388 6389 6390 6392 6393 6395 6399 6401 6402 6405 6407 6410 6414 6422 6428 6429 6430"
FILES=()
for f in "$E"/ACCEPTANCE_PLAN_CL999D.md "$E"/code/* "$E"/scripts/* "$E"/records/* "$E"/transfer/*; do [ -f "$f" ] && FILES+=("$f"); done
for c in $CALLS; do for f in "$S/${c}_10.4.42.241"/*; do [ -f "$f" ] && FILES+=("$f"); done; done
echo "files ${#FILES[@]}; calls $(echo $CALLS | wc -w)"
python -I -B cl999_heldout_protected_build_prep/exec_build/scripts/count_ids_in_records.py "$LIST" "${FILES[@]}"
echo "== self-test (must be more than 0)"
python -I -B cl999_heldout_protected_build_prep/exec_build/scripts/count_ids_in_records.py "$LIST" "$LIST" | tail -n 1
echo "== files with window-id-form timestamp lines"
for f in "${FILES[@]}"; do n=$(grep -cE '\|[0-9]{16}\|' "$f"); [ "$n" != 0 ] && echo "$f: $n lines"; done
echo "== end"
