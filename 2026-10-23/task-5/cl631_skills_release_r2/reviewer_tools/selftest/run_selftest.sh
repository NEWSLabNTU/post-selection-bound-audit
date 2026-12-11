#!/bin/bash
# Reproduces the commit_gate v2 self-test: 1 PASS case, 11 REFUSE cases (one intended reason each), 1 rerun.
cd "$(dirname "$0")" && rm -f work_* out_* CLAIMS_work_* *.nowfill
for f in good_input.md b*.md; do cp "$f" "work_$f"; T5_ROOT="$PWD/tree" python3 ../commit_gate.py "work_$f" > "out_$f.txt"; echo "$f exit=$? $(grep '^RESULT' "out_$f.txt")"; done
T5_ROOT="$PWD/tree" python3 ../commit_gate.py work_good_input.md > out_rerun_good.txt; echo "rerun good exit=$?"
