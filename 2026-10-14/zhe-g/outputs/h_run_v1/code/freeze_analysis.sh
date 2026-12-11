#!/bin/bash
# h_run_v1 step 4: run the synthetic-data tests of the analysis code and freeze it (before any H forward).
# Refuses to run if a freeze already exists or if any forward attempt has been recorded.
set -u
R=/root/autodl-tmp/h_run_v1; A=$R/analysis_code; PY=/root/autodl-tmp/envs/confirmation/bin/python
[ -e "$A/FREEZE.json" ] && { echo "freeze already exists"; exit 2; }
[ -d "$R/ledger_attempts" ] && [ -n "$(ls -A "$R/ledger_attempts" 2>/dev/null)" ] && { echo "forward attempts exist; refusing to freeze now"; exit 2; }
cd "$R" || exit 2
PYTHONDONTWRITEBYTECODE=1 bash code/reg.sh step4_test_final.log "$PY" analysis_code/test_hstats.py; rc=$?
cp logs/step4_test_final.log "$A/test_output.txt"
[ $rc -ne 0 ] && { echo "TESTS FAILED rc=$rc - not frozen"; exit 1; }
grep -q "FAILED 0" "$A/test_output.txt" || { echo "test summary line missing"; exit 1; }
[ -e "$A/test_tmp" ] && { echo "test_tmp left behind"; exit 1; }
( cd "$A" && sha256sum hstats.py hrecords.py analyze.py test_hstats.py test_output.txt > SHA256SUMS.txt )
T=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '{\n "frozen_utc": "%s",\n "files_sha256": {\n  "hstats.py": "%s",\n  "hrecords.py": "%s",\n  "analyze.py": "%s",\n  "test_hstats.py": "%s",\n  "test_output.txt": "%s"\n },\n "tests": "%s",\n "percentile_rule": "numpy.quantile(replicates, [0.025, 0.975], method=linear); B = 10000; recording-level cluster bootstrap, third stream of SeedSequence(20261013).spawn(3)",\n "forward_attempts_before_freeze": 0\n}\n' \
  "$T" "$(sha256sum "$A/hstats.py" | cut -d' ' -f1)" "$(sha256sum "$A/hrecords.py" | cut -d' ' -f1)" "$(sha256sum "$A/analyze.py" | cut -d' ' -f1)" "$(sha256sum "$A/test_hstats.py" | cut -d' ' -f1)" "$(sha256sum "$A/test_output.txt" | cut -d' ' -f1)" "$(tail -1 "$A/test_output.txt")" > "$A/FREEZE.json"
chmod a-w "$A/hstats.py" "$A/hrecords.py" "$A/analyze.py" "$A/test_hstats.py" "$A/test_output.txt" "$A/SHA256SUMS.txt" "$A/FREEZE.json"
cat "$A/FREEZE.json"; echo "FROZEN"
