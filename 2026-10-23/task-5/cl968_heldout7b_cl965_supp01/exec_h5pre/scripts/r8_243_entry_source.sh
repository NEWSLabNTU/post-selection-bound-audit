#!/bin/bash
# CL968 H5 host precheck, round 8 on 243 (read-only). Supplement 05 (d93a8d6a) step 4 preparation: the conversion
# entry production_entry.py takes --reservation-token / --list / --runtime-root and talks to the cross-stage ledger,
# whose files live outside cl968_rehearsal/. Before any write this round reads, by exact path:
#  - full text of production_entry.py, anchor_81_adapter.py, anchor_backward_velocity_adapter.py (sha256 first);
#  - sha256 of the dev list file(s) in the dev conversion runtime lists/ (compared on the PC with the CL133 copy);
#  - the map tree under data/raw/nuplan/maps (depth 3, names, sizes);
#  - the existing dev scene dir data/scenarionet/task_D_dev_anchors_2026-10-23_v1: file count, non-scenario files
#    with sizes, and 3 scenario file names (sd_nuplan_v1.1_<token>.pkl: tokens, not recording names);
#  - whether cl968_rehearsal/ already exists; df for /mnt/disk1; scheduler socket presence and scheduler processes.
# No writes. Every output passes the name filter fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
T=$P/code/task_C_cross_stage_ledger_v1_0
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }

echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac

{
echo "== clock"; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
echo "== free -g"; free -g 2>&1
echo "== df /mnt/disk1"; df -h /mnt/disk1 2>&1
echo "== cl968_rehearsal present?"; [ -e "$P/cl968_rehearsal" ] && echo "yes" || echo "no"
} | fm

for f in production_entry.py anchor_81_adapter.py anchor_backward_velocity_adapter.py; do
  echo "== $f"
  { sha256sum "$T/$f"; echo "----- begin"; cat -n "$T/$f"; echo "----- end"; } 2>&1 | fm
done

echo "== dev list files in the dev conversion runtime lists/ (sha256 and size only)"
{ for f in "$P"/runtime/task_D_dev_conversion_2026-10-23_v1/lists/*; do [ -f "$f" ] && { stat -c '%s bytes' "$f"; sha256sum "$f"; }; done; } 2>&1 | fm

echo "== map tree data/raw/nuplan/maps (depth 3)"
timeout 120 find "$P/data/raw/nuplan/maps" -maxdepth 3 -printf '%y %s %p\n' 2>&1 | sort -k3 | head -100 | fm

echo "== existing dev scene dir"
D=$P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
{
echo "entries at depth 1: $(find "$D" -mindepth 1 -maxdepth 1 | wc -l), scenario pkl at depth 1: $(find "$D" -mindepth 1 -maxdepth 1 -name 'sd_*.pkl' | wc -l), dirs at depth 1: $(find "$D" -mindepth 1 -maxdepth 1 -type d | wc -l)"
echo "-- non-scenario entries at depth 1 (type, size, name)"
find "$D" -mindepth 1 -maxdepth 1 ! -name 'sd_*.pkl' -printf '%y %s %f\n' | sort -k3 | head -40
echo "-- 3 scenario file names"
find "$D" -mindepth 1 -maxdepth 2 -name 'sd_*.pkl' -printf '%s %P\n' | sort -k2 | head -3
} 2>&1 | fm

echo "== scheduler socket and processes"
{ ls -la "$P/runtime/cross_stage_scheduler_v1/" 2>&1 | head -20; ps -eo pid,etime,args | grep -E 'cross_stage|production_entry|scheduler' | grep -v grep | cut -c1-200; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
