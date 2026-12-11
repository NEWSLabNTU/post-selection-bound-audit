#!/bin/bash
# CL996 on 243 (read-only, no writes). One connection: clock, nvidia-smi, free -g, load; then du -sb and
# find -type f | wc -l for the dev scene dir and the rehearsal conversion output out_h0_a; for the dev scene dir also
# the counts of directories and files directly inside it (counts only, no names; a recording count is not derived);
# then df -B1 for /home, /mnt/evo, /mnt/disk1. Every output line passes fm after an on-server self-test.
# P (empty on the server) prefixes every path, only for the local synthetic smoke.
set -u
export LC_ALL=C
P=${CL996_PREFIX:-}
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg; } | fm
measure() { # LABEL DIR
  local L=$1 D=$P$2 S0 B BR F
  if [ ! -d "$D" ]; then echo "SIZE $L: directory absent or not a directory: $2"; return; fi
  S0=$(date +%s)
  B=$(timeout 1500 nice -n 19 ionice -c3 du -sb "$D" 2>/dev/null); BR=$?; B=${B%%[[:space:]]*}
  F=$(timeout 1500 nice -n 19 ionice -c3 find "$D" -type f 2>/dev/null | wc -l)
  echo "SIZE $L: path $2; du -sb bytes ${B:-none}; files $F; du rc $BR; seconds $(( $(date +%s) - S0 )); at $(date '+%F %T %z')"
}
DEV=/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
echo "== sizes"
{ measure SCENES_DEV "$DEV"
  echo "SCENES_DEV depth 1: directories $(find "$P$DEV" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | wc -l); files $(find "$P$DEV" -mindepth 1 -maxdepth 1 -type f 2>/dev/null | wc -l)"
  echo "SCENES_DEV depth 2: directories $(find "$P$DEV" -mindepth 2 -maxdepth 2 -type d 2>/dev/null | wc -l); files $(find "$P$DEV" -mindepth 2 -maxdepth 2 -type f 2>/dev/null | wc -l)"
  measure REHEARSAL_OUT_H0_A /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/out_h0_a; } 2>&1 | fm
echo "== df -B1"
{ for m in /home /mnt/evo /mnt/disk1; do echo "-- $m"; df -B1 --output=target,size,used,avail "$P$m" 2>&1; done; } | fm
echo "== end $(date '+%F %T %z')"
