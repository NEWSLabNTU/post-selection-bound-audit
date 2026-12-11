#!/bin/bash
# CL999E on 243, read-only: entries of the production root's out/ directory (names of directories and of the summary
# files only), how many Task D rows have their converted scene out/scenarios/sd_nuplan_v1.1_<start_token>.pkl, and
# the field names of out/production_manifest.json. Counts and names only; output through the name filter.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
PY=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk -v r="$R" '{ gsub(r, "<ROOT>"); gsub(/split/, "SPL"); l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked ids on " m+0 " lines]" }'; }
{ echo "out entries: $(ls "$R/out" | grep -v '\.pkl$' | tr '\n' ' '); pkl files directly in out: $(ls "$R/out" | grep -c '\.pkl$')"
  echo "out/scenarios entries: $(ls "$R/out/scenarios" 2>/dev/null | wc -l)"
  "$PY" -I -B - "$R" <<'PYEOF'
import json, os, sys
R = sys.argv[1]
rows = json.load(open(R + '/rows/rows.cbound.json'))['rows']
n = sum(os.path.isfile('%s/out/scenarios/sd_nuplan_v1.1_%s.pkl' % (R, r['start_token'])) for r in rows)
print('Task D rows %d; distinct start tokens %d; converted scene present %d' % (len(rows), len({r['start_token'] for r in rows}), n))
m = json.load(open(R + '/out/production_manifest.json'))
print('production_manifest.json top keys %s' % sorted(m))
PYEOF
  echo "== end $(date '+%F %T %z')"; } 2>&1 | fm
