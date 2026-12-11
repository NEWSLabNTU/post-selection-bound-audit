#!/bin/bash
# CL968 round 14 on 243 (read-only). Round 12 (#5902, records/r12_243_console.txt lines 163-164) found the directory
# maps/extracted/nuplan-maps-v1.0/us-ma-boston/9.12.1817 newer than the conversion start (18:59:38.54), while no file
# under the map dir was newer and the map snapshot was unchanged. All 55 subset rows use us-nv-las-vegas-strip.
# This round reads: stat (mtime, ctime, ns) of the 4 city dirs and 4 version dirs; full listing (incl. hidden) of each
# version dir; the SQLite header bytes 18-19 of each map.gpkg (1 = rollback journal, 2 = WAL; read with od, no open by
# sqlite); the .maplocks dir. Conversion window from the round 12 markers: 18:59:38.54 - 19:01:14.96.
# No writes. Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
M=/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; } | fm
{ echo "== stat of map dirs (name | mtime | ctime)"
  stat -c '%n | %y | %z' "$M" "$M/.maplocks" "$M"/*/ "$M"/*/*/ 2>&1
  for v in "$M"/*/*/; do echo "-- listing $v"; ls -la --time-style=full-iso "$v" 2>&1; done
  echo "== SQLite header bytes 18-19 of each map.gpkg (1 1 = rollback journal, 2 2 = WAL)"
  for g in "$M"/*/*/map.gpkg; do echo "$g: $(od -An -tu1 -j18 -N2 "$g" 2>&1)"; done
  echo "== .maplocks"; ls -la --time-style=full-iso "$M/.maplocks" 2>&1; } | fm
echo "== end $(date '+%F %T %z')"
