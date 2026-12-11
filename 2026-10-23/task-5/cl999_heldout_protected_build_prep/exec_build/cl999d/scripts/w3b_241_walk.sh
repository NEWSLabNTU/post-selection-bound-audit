#!/bin/bash
# CL999D step 1, walk part 3b (read-only on 241).
# Supersedes w3_241_walk.sh, which timed out in its depth-9 find under /home/thsxw before printing anything.
# 1. Leftover processes of #6374: list my processes whose command line holds the exact find patterns of w3 (listed
#    only; the SSH wrapper denies stopping processes, and the finds are read-only and end on their own).
# 2. The dev formal cache command, one token per line (option --split renamed so the line survives the filter).
# 3. The path values of the production plan_a.json.
# 4. bound_seed2.json (the UniTraj source binding the dev ledgers used); no path outside the access block is touched.
# 5. The anchor_keys_v1.py copy in the production inputs (code, printed) and the CL131 city/attribute producers: grep for
#    city_stratum in the feature-table code folder of policy_pipeline_v1_0 (named folder, file names and lines).
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
B=/home/thsxw/cl131
F7=$B/formal_s20261007
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{
echo "== clock $(date '+%F %T %z')"
echo "== leftover finds from #6374 (my user, exact patterns)"
P=$(pgrep -u "$(id -u)" -f "find /home/thsxw -maxdepth (9 -path \*/unitraj/models/autobot/autobot.py|6 -name 0.h5)" || true)
echo "pids: ${P:-none}"
for p in $P; do ps -o pid=,etime=,args= -p "$p"; done
echo "== cache_v2_run.sh, one token per line"
sed 's/--split /--SPLIT_OPT /g' "$F7/cache_v2_run.sh" | tr ' ' '\n' | grep -v '^$'
echo "== plan_a.json path values"
python3 - "$R/inputs/plan/plan_a.json" <<'PY'
import json, sys
o = json.load(open(sys.argv[1], encoding='utf-8'))
for k in ('python', 'unitraj_root', 'scenario_root', 'output_root', 'work_dir', 'e_dir'):
    print(k, o.get(k))
for k in ('read_config', 'provenance_base_dataset', 'scene_manifest', 'dataset_mapping', 'guard', 'cl61_entry'):
    print(k, o[k]['path'], o[k]['sha256'])
for k, v in sorted(o['unitraj_source_sha256'].items()):
    print('unitraj_source', k, v)
print('expected_scene_count', o.get('expected_scene_count'))
PY
echo "== bound_seed2.json"; cat "$F7/code/bound_seed2.json"; echo
echo "== production anchor_keys_v1.py"; sha256sum "$R/inputs/anchor_keys_v1.py"; cat "$R/inputs/anchor_keys_v1.py"
echo "== city_stratum in policy_pipeline_v1_0/code (file names and lines)"
grep -rn --include='*.py' 'city_stratum' "$B/policy_pipeline_v1_0/code" 2>/dev/null | head -40
echo "== policy_pipeline_v1_0 top"; ls -la "$B/policy_pipeline_v1_0" | head -30
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
