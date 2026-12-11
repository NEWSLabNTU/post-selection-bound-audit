#!/bin/bash
# CL999D walk part 5 (read-only on 241): the vehicle_day and city_stratum columns of the bound DEV folds file
# (40 rows, dev data), for a per-day join on the PC against the dev list's city column. Writes nothing on 241.
set -u
export LC_ALL=C
F=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/folds.csv
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
{ sha256sum "$F"; cut -d, -f1,2 "$F"; } 2>&1 | fm
