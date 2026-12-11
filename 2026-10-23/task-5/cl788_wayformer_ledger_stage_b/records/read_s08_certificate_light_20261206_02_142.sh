#!/usr/bin/env bash
# CL462 successor, 2026-12-06: read-only light status of the 08 certificate on 142.
# Why a light read: the full reader read_s07_disposition_s08_first_progress_20261206_01_142.sh
# loads every committed ledger JSON and timed out at 60 s (ssh142 #2162, 15:58). This one only
# names files, counts JSON/NPZ pairs by name and reads /proc state; it opens no ledger payload.
# Writes nothing on 142. Run with --timeout 120: the 15:59 one-liner (#2163) took under 1 s;
# listing about 6,000 names is cheap; 120 s leaves a wide margin.
set -u
R=/tmp3/thsxw_wf/cl788/full02_20261130_r6
C=$R/continuation_20261206_01
A=$R/seed_20261008/certificate_r7_a01
echo "=== date"; date -Iseconds
echo "=== terminal files"
for f in "$A/terminal.json" "$C/S08_CERTIFICATE_CONTINUATION.terminal.json"; do
  if test -f "$f"; then echo "present $f"; cat "$f"; echo; else echo "absent $f"; fi
done
echo "=== parents (continuation 101371, certificate 102935)"
ps -p 101371,102935 -o pid,ppid,stat,etimes,comm
echo "=== r7 worker processes for 20261008"
ps -u thsxw -o pid,ppid,stat,etimes,args | grep -F 'run_full_ledger02_r7.py' | grep -F '20261008' | grep -v -F 'grep' | cut -c1-260
echo "=== certificate attempt top level"
ls -la --time-style=full-iso "$A"
echo "=== ledger pair count (64-hex .json with matching .npz), denominator 2915"
cd "$A/ledger" || exit 3
json=$(ls -1 | grep -E '^[0-9a-f]{64}\.json$' | wc -l)
npz=$(ls -1 | grep -E '^[0-9a-f]{64}\.npz$' | wc -l)
pairs=$(ls -1 | grep -E '^[0-9a-f]{64}\.json$' | sed 's/\.json$//' | while read -r k; do test -f "$k.npz" && echo "$k"; done | wc -l)
echo "json=$json npz=$npz pairs=$pairs expected_windows=2915"
echo "=== newest 3 ledger entries"
ls -lt --time-style=full-iso | head -4
echo "=== oldest 2 ledger entries"
ls -ltr --time-style=full-iso | grep -E '[0-9a-f]{64}\.json$' | head -2
echo "=== gpu compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
echo "=== date end"; date -Iseconds
