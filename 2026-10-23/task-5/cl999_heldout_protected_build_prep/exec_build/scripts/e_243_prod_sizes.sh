#!/bin/bash
# CL999C steps 5 and 7 on 243 (read-only): bytes of the conversion output that 241 pulls (out/scenarios and the two
# dataset pkl), number of scene files, bytes of the whole production root, df /mnt/disk1. Integers only; the root path
# is replaced by <ROOT> before the name filter.
set -u
export LC_ALL=C
R=/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
{ echo "== clock $(date '+%F %T %z')"
  echo "scene files $(find "$R/out/scenarios" -maxdepth 1 -type f -name '*.pkl' | wc -l)"
  echo "scenarios bytes $(du -sb "$R/out/scenarios" | cut -f1)"
  a=$(stat -c %s "$R/out/dataset_summary.pkl"); b=$(stat -c %s "$R/out/dataset_mapping.pkl"); echo "dataset pkl bytes $((a+b))"
  echo "root bytes $(du -sb "$R" | cut -f1)"
  echo "available $(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')"; df -B1 /mnt/disk1; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
