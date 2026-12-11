#!/bin/bash
# CL999B: write the two registered sources that CL965 run_a5_241.sh (24db6bf5) passes by environment
# (REGISTERED_ELIGIBILITY_SOURCE, REGISTERED_COUNTS_SOURCE, base64) into files, and check their sha256 against the
# values protected_eligibility.py pins (lines 71-72). usage: bash extract_registered_sources.sh <exec_build dir>
set -u
E=$1; A=$E/../../cl965_heldout7b_apply_entry/exec2/run_a5_241.sh
echo "run_a5_241.sh sha256 $(sha256sum "$A" | cut -c1-64)"
mkdir -p "$E/registered"
grep -m1 "^export REGISTERED_ELIGIBILITY_SOURCE='" "$A" | sed "s/^export REGISTERED_ELIGIBILITY_SOURCE='//; s/'\$//" | base64 -d > "$E/registered/eligibility_v1_0_1.py"
grep -m1 "^export REGISTERED_COUNTS_SOURCE='" "$A" | sed "s/^export REGISTERED_COUNTS_SOURCE='//; s/'\$//" | base64 -d > "$E/registered/registered_counts.py"
for f in eligibility_v1_0_1.py:0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945 registered_counts.py:c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9; do
  n=${f%%:*}; w=${f#*:}; g=$(sha256sum "$E/registered/$n" | cut -c1-64)
  [ "$g" = "$w" ] && echo "$n sha MATCH $g" || echo "$n sha MISMATCH $g (want $w)"; done
