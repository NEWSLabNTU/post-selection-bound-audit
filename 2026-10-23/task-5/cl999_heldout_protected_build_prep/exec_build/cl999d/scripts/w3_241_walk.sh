#!/bin/bash
# CL999D step 1, walk part 3 (read-only on 241): the dev formal cache command one argument per line (the option name
# --split renamed so the line survives the name filter; any value holding a protected word is still dropped), the
# path values of the production plan_a.json, and whether copies of the UniTraj AutoBot source and of the dev H5 exist
# under /home/thsxw (names, sizes and digests of small files only; find limited by depth). Writes nothing.
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
B=/home/thsxw/cl131
F7=$B/formal_s20261007
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{
echo "== clock $(date '+%F %T %z')"
echo "== cache_v2_run.sh, one token per line"
sed 's/--split /--SPLIT_OPT /g' "$F7/cache_v2_run.sh" | tr ' ' '\n' | grep -v '^$'
echo "== cache_v2.log line 1 count of lines that are not window lines"; grep -vc '|ego cached\||ego no_h5\||ego t1_fail' "$F7/cache_v2.log"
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
echo "== autobot.py copies under /home/thsxw (depth 9) with digests"
find /home/thsxw -maxdepth 9 -path '*/unitraj/models/autobot/autobot.py' -printf '%p\n' 2>/dev/null | head -30 | while read -r f; do echo "$(sha256sum "$f" | cut -c1-64) $f"; done
echo "== 0.h5 files under /home/thsxw (depth 6), names and sizes"
find /home/thsxw -maxdepth 6 -name '0.h5' -printf '%p %s\n' 2>/dev/null | head -30
echo "== dev scene manifest copy in sevena"; sha256sum "$F7/sevena/dev_scene_manifest_241paths.json"
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
