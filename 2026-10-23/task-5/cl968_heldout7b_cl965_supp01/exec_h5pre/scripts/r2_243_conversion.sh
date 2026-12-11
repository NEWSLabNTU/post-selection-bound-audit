#!/bin/bash
# CL968 H5 host precheck, round 2 on 243 (read-only). Dispatch 6f94ee19 section 1 items 2-3.
# Reads the dev conversion runtime records and code dir found in round 1 (ssh_log #5863),
# and lists directories only (no file names) under the candidate raw-data roots.
# No writes on the server. Protected names are dropped by fh() before printing.
# Timeouts: reading a few KB files and listing directories takes < 1 s; 30-180 s is a wide margin; a timeout prints rc 124 and is not retried.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
C=$P/runtime/task_D_dev_conversion_2026-10-23_v1
K=$P/code/task_D_dev_conversion_2026-10-23_v1
D=$P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
fh() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) n++; else print } END { print "   [hidden by name filter: " n+0 "]" }'; }
show() { echo "-- $1"; stat -c '%s bytes, mtime %y' "$1"; sha256sum "$1"; timeout 30 head -c 30000 "$1"; echo; echo "-- [end $1]"; }

echo "== clock"; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "== free -g"; free -g

echo "== dev conversion runtime records"
for f in dev.pid dev_reservation.json ledger_before_dev.json logs/dev.stdout.log logs/dev.stderr.log reports/dev_final_reconciliation.json; do show "$C/$f"; done

echo "== dev conversion code dir"
echo "-- ls $K"; timeout 30 ls -la --time-style=+%F_%T "$K" 2>&1 | fh
echo "-- sha256 of every file in $K (maxdepth 1)"; (cd "$K" && timeout 60 find . -maxdepth 1 -type f -print0 | sort -z | xargs -0 sha256sum | fh)
echo "-- lines naming roots, interpreters, db or zip in $K (first 200 matching lines)"
(cd "$K" && timeout 60 grep -nE 'NUPLAN|nuplan|/mnt/|_root|ROOT|\.db\b|\.zip|python|sys\.executable|data_root|raw' -- * 2>/dev/null | fh | head -n 200)

echo "== dev scene dir .runtime (directories, maxdepth 2)"
timeout 30 find "$D/.runtime" -maxdepth 2 -printf '%y %10s %TY-%Tm-%Td_%TH:%TM %p\n' 2>&1 | fh | head -n 100

echo "== candidate raw-data roots: directories only (maxdepth 4), no file names"
for r in $P/data/raw $P/data/extracted $P/extracted $P/data/cache $P/data/converted; do
  echo "-- dirs under $r"
  timeout 180 nice -n 19 find "$r" -maxdepth 4 -type d -printf '%TY-%Tm-%Td %p\n' 2>&1 | fh | head -n 120
  echo "   [find rc ${PIPESTATUS[0]}]"
done
echo "== end $(date '+%F %T %z')"
