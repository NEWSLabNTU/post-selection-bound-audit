#!/bin/bash
# Synthetic-data tests of the frozen analysis code, run in the confirmation environment on the server.
# Output is kept as analysis_code/test_output_server.txt and enters FREEZE.json.
set -u
R=/root/autodl-tmp/composition_run_v3
PY=/root/autodl-tmp/envs/confirmation/bin/python
cd "$R/analysis_code" || exit 9
out=test_output_server.txt
[ -e "$out" ] && { echo "test output already exists"; exit 8; }
{ echo "# server test run $(date -u +%FT%TZ)"; "$PY" -c 'import sys,numpy,scipy; print(sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__)'; } > "$out"
"$PY" -m unittest -v test_analysis >> "$out" 2>&1; rc=$?
tail -3 "$out"
grep -q '^OK$' "$out" || rc=7
exit "$rc"
