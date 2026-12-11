#!/bin/bash
# CL968 round 10 on 243 (read-only). Supplement 05 step 4 preparation, after round 9 (#5899).
# Reason: the 10-23 smoke traceback (records/r3_243_console.txt line 790) imported scenarionet from
# repos/ScenarioNet, while round 9 find_spec under -I resolves it to env/.../convert_nuplan/src/ScenarioNet.
# This round reads, by exact path:
#  - what each ScenarioNet / MetaDrive copy is (readlink -f, mtime, git HEAD + porcelain status, read-only git);
#  - whether the two scenarionet package trees differ (diff -rq, __pycache__ excluded) and the same for metadrive;
#  - how the convert_nuplan env puts them on sys.path (.pth / __editable__ / egg-link files in site-packages);
#  - the map tree for a copy into cl968_rehearsal: files at depth <= 3 under maps/extracted/nuplan-maps-v1.0
#    with sizes, du per city folder, and the .maplocks listing;
#  - nuplan-devkit gpkg_mapsdb.py lines 60-100 and 220-260, local_store.py save_to_disk (where it writes).
# No writes. Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
export GIT_OPTIONAL_LOCKS=0
P=/mnt/disk1/thsxw/unitraj_av2_v1
E=$P/env/miniforge3/envs/convert_nuplan
M=$P/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1; echo "== free -g"; free -g 2>&1; } | fm

echo "== ScenarioNet / MetaDrive copies"
{ for d in "$P/repos/ScenarioNet" "$E/src/ScenarioNet" "$P/repos/MetaDrive" "$E/src/MetaDrive"; do
    echo "-- $d"; ls -ld --time-style=+%F_%T "$d" 2>&1; echo "readlink -f: $(readlink -f "$d")"
    git -C "$d" --no-optional-locks rev-parse HEAD 2>&1 | head -2
    echo "porcelain lines: $(git -C "$d" --no-optional-locks status --porcelain 2>/dev/null | wc -l)"
    git -C "$d" --no-optional-locks status --porcelain 2>&1 | head -10
  done; } | fm

echo "== diff -rq scenarionet package trees (repos vs env src), __pycache__ excluded"
{ diff -rq -x __pycache__ "$P/repos/ScenarioNet/scenarionet" "$E/src/ScenarioNet/scenarionet" 2>&1 | head -40
  echo "diff rc=${PIPESTATUS[0]}"
  for f in converter/nuplan/utils.py converter/nuplan/type.py __init__.py; do
    sha256sum "$P/repos/ScenarioNet/scenarionet/$f" "$E/src/ScenarioNet/scenarionet/$f" 2>&1; done; } | fm
echo "== diff -rq metadrive package trees (repos vs env src), __pycache__ and assets excluded"
{ diff -rq -x __pycache__ -x assets "$P/repos/MetaDrive/metadrive" "$E/src/MetaDrive/metadrive" 2>&1 | head -40
  echo "diff rc=${PIPESTATUS[0]}"
  sha256sum "$P/repos/MetaDrive/metadrive/scenario/scenario_description.py" "$E/src/MetaDrive/metadrive/scenario/scenario_description.py" 2>&1; } | fm

echo "== convert_nuplan site-packages path hooks"
SP=$E/lib/python3.9/site-packages
{ ls -la --time-style=+%F_%T "$SP"/*.pth "$SP"/*.egg-link "$SP"/__editable__* 2>&1 | head -30
  for f in "$SP"/*.pth "$SP"/*.egg-link; do [ -f "$f" ] && { echo "-- $f"; head -c 600 "$f"; echo; }; done
  for f in "$SP"/__editable__*finder.py; do [ -f "$f" ] && { echo "-- $f"; grep -n 'MAPPING' "$f" | head -3; }; done; } 2>&1 | fm

echo "== map tree for the copy: files at depth <= 3, du per top-level entry, .maplocks"
{ timeout 120 find "$M" -maxdepth 3 -printf '%y %s %P\n' | sort -k3 | head -80
  echo "-- du -sb"; du -sb "$M"/* "$M"/.maplocks 2>&1
  echo "-- .maplocks (depth 1)"; ls -la --time-style=+%F_%T "$M/.maplocks" 2>&1 | head -30; } 2>&1 | fm

echo "== gpkg_mapsdb.py lines 60-100 and 220-260; local_store.py"
G=$E/src/nuplan-devkit/nuplan/database/maps_db/gpkg_mapsdb.py
L=$E/src/nuplan-devkit/nuplan/database/common/blob_store/local_store.py
{ sed -n '60,100p' "$G" | cat -n | sed 's/^/   g+59 /'; echo "-----"; sed -n '220,260p' "$G" | cat -n | sed 's/^/   g+219 /'
  echo "-- $L"; sha256sum "$L"; cat -n "$L" | head -90; } 2>&1 | fm
echo "== df /mnt/disk1"; df -h /mnt/disk1 2>&1 | fm
echo "== end $(date '+%F %T %z')"
