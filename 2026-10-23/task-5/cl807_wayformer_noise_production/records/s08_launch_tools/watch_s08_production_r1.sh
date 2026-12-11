#!/usr/bin/env bash
# watch_s08_production_r1.sh: read-only status reads of seed-08 production, at least 15 min apart.
# Each read runs records/read_s08_production_progress_142.sh through ssh142 into a new raw file
# (exclusive name). The loop exits, waking the session, when a read shows launcher_alive not true
# or exit_code not null (exit 0), when a read has no progress line (exit 2: 142 unreachable or
# read failed), or when the next raw name already exists (exit 3). It signals nothing on 142.
# Usage: watch_s08_production_r1.sh <next read index> <epoch seconds of the last read start>
set -u
T5="D:/Codex/2026-10-23/task-5"
P="$T5/cl807_wayformer_noise_production/records"
n=${1:?next read index}
last=${2:?epoch seconds of the last read start}
cd "$T5" || exit 4
while :; do
  now=$(date +%s)
  wait=$(( last + 905 - now ))
  [ "$wait" -gt 0 ] && sleep "$wait"
  out=$(printf "%s/CL807_S08_PRODUCTION_PROGRESS_%02d_RAW.txt" "$P" "$n")
  if [ -e "$out" ]; then echo "exists $out"; exit 3; fi
  last=$(date +%s)
  { echo "=== local start $(date '+%F %T')"
    PYTHONIOENCODING=utf-8 python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 \
      --script "$P/read_s08_production_progress_142.sh" --timeout 300
    echo "rc=$?"
    echo "=== local end $(date '+%F %T')"; } > "$out" 2>&1
  line=$(grep '^CL807_S08_ACTUAL_PRODUCTION_PROGRESS ' "$out")
  if [ -z "$line" ]; then echo "read $n $(date '+%T'): no progress line"; exit 2; fi
  fin=$(printf '%s' "$line" | grep -o '"finished_shares": [0-9]*')
  echo "read $n $(date '+%T') $fin"
  if ! printf '%s' "$line" | grep -q '"launcher_alive": true' || ! printf '%s' "$line" | grep -q '"exit_code": null'; then
    echo "state change at read $n"; exit 0
  fi
  n=$((n + 1))
done
