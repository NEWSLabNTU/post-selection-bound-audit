#!/bin/bash
# CL999E step 1 on 243 (read-only, nothing written; python runs from stdin). Reports:
#   A  df, load, write target absent
#   B  training-side inputs of the dev census script (run_db_anchor_census.py 4f3f150e) against its pinned digests,
#      including the digests nested in P1_P2_RESULT.json; the nuPlan SDK file digest; DB root presence
#   C  the dev census outputs on 243 (SAFE_HIT_KEYS.json, SAFE_WINDOW_AND_DAY_STATES.json.gz) and their digests
#   D  held-out side under the production root R: top-level entries, decrypted list digest and row count, Task B and
#      Task D outputs (field names, row counts, digests), DB root file count, how many Task D member paths exist
#      under the DB root, scene manifest candidates and digests
# Integers, field names and digests only; every line passes the name filter (R replaced by <ROOT> first; the field
# name "split" printed as SPL).
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
PJ=/mnt/disk1/thsxw/cl417_exposure
DEVRUN=$PJ/tight_wide_01/db_anchor_census_01
W3=$P/cl999_ho7b_exposure
PY=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk -v r="$R" '{ gsub(r, "<ROOT>"); gsub(/split/, "SPL"); l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++;
  if (gsub(/\|[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]\|/, "|<TS>|")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked ids or timestamps on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic tokens)"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001.db\n%s/a\nsecret_confirm_name\n2000.01.01_veh-0 split\n' "$R" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001.db'*'<ROOT>/a'*'<DAY> SPL'*'dropped 1 protected-word lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== A clock $(date '+%F %T %z') $(hostname)"
  echo "available /mnt/disk1 $(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' '); load $(cut -d' ' -f1-3 /proc/loadavg)"
  echo "write target exists: $([ -e "$W3" ] && echo yes || echo no)"
  echo "python exists: $([ -x "$PY" ] && echo yes || echo no)"
  echo "== C dev census outputs"
  for f in SAFE_HIT_KEYS.json SAFE_WINDOW_AND_DAY_STATES.json.gz CENSUS_SUMMARY.json closed.json; do
    [ -f "$DEVRUN/$f" ] && echo "$f $(sha256sum "$DEVRUN/$f" | cut -c1-64)" || echo "$f missing"; done
  echo "dev run inputs: $(ls "$DEVRUN/inputs" 2>&1 | tr '\n' ' ')"
  echo "== D production root entries: $(ls "$R" 2>&1 | tr '\n' ' ')"
  echo "inputs entries: $(ls "$R/inputs" 2>&1 | wc -l); plan entries: $(ls "$R/inputs/plan" 2>&1 | tr '\n' ' ')"
  echo "list.csv sha $(sha256sum "$R/inputs/list.csv" | cut -c1-64); expected file $(cat "$R/inputs/expected_list_sha256.txt" 2>&1 | cut -c1-64); data rows $(($(wc -l < "$R/inputs/list.csv") - 1))"
  echo "task_b entries: $(ls "$R/task_b" 2>&1 | tr '\n' ' ')"
  echo "rows entries: $(ls "$R/rows" 2>&1 | tr '\n' ' ')"
  for f in task_b/dev_anchors.csv rows/rows.cbound.json inputs/plan/manifest.json; do
    [ -f "$R/$f" ] && echo "$f sha $(sha256sum "$R/$f" | cut -c1-64) bytes $(stat -c %s "$R/$f")" || echo "$f missing"; done
  echo "manifest-like json files (depth 3): $(find "$R" -maxdepth 3 -name '*manifest*.json' 2>/dev/null | sed "s|$R|<ROOT>|" | tr '\n' ' ')"
  echo "dbroot regular files $(find "$R/dbroot" -type f -name '*.db' 2>/dev/null | wc -l); dbroot bytes $(du -sb "$R/dbroot" 2>/dev/null | cut -f1)"
  echo "== B and D details (python from stdin)"
  "$PY" -I -B - "$P" "$PJ" "$R" <<'PYEOF'
import csv, gzip, hashlib, json, os, sys, collections
P, PJ, R = sys.argv[1:4]
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()
def chk(name, path, want):
    if not os.path.isfile(path):
        print('B %s: missing' % name); return False
    ok = sha(path) == want
    print('B %s: digest equals pinned: %s' % (name, 'yes' if ok else 'no')); return ok
p1p = PJ + '/p1/P1_P2_RESULT.json'
ok = chk('P1_P2_RESULT.json', p1p, '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d')
p1 = json.load(open(p1p))
n = 0; good = 0
n += 1; good += chk('train_pool_v2_recordings.csv', PJ + '/p1/work/train_pool_v2_recordings.csv', p1['inputs']['train_pool_v2_recordings.csv'])
n += 1; good += chk('formal manifest', p1['formal_manifest'][0], p1['formal_manifest'][1])
n += 1; good += chk('M_X frozen manifest', PJ + '/mx/inputs/frozen/frozen_h_manifest.jsonl', p1['arms']['M_X']['frozen_manifest_sha256'])
n += 1; good += chk('M_Y frozen manifest', PJ + '/my/inputs/frozen/frozen_h_manifest.jsonl', p1['arms']['M_Y']['frozen_manifest_sha256'])
roots = 0; rgood = 0
for root in p1['per_root']:
    roots += 1; it = root['scene_manifest']
    rgood += os.path.isfile(it['path']) and sha(it['path']) == it['sha256']
print('B per-root scene manifests %d; digests equal %d' % (roots, rgood))
n += 1; good += chk('P1 index', p1['index'][0], p1['index'][1])
sh = '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
n += 1; good += chk('Task A train anchors', P + '/code/task_D_batch6_recovery_v0_5/inputs/by_sha/%s/train_anchors_stride_02s_cap500.csv.gz' % sh, sh)
n += 1; good += chk('dev Task B anchors', P + '/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1/dev_anchors.csv', 'fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890')
n += 1; good += chk('dev Task D cbound', P + '/runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json', '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d')
n += 1; good += chk('dev scene manifest', P + '/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json', '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75')
print('B single inputs %d; digests equal %d' % (n, good))
try:
    from nuplan.database.nuplan_db import nuplan_scenario_queries as sdk
    print('B nuPlan SDK file digest equals pinned: %s' % ('yes' if sha(sdk.__file__) == 'f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71' else 'no'))
except Exception as e:
    print('B nuPlan SDK import failed: %s' % type(e).__name__)
dbr = P + '/data/extracted/nuplan_v1.1_split_v2'
print('B training DB root is a directory: %s' % ('yes' if os.path.isdir(dbr) else 'no'))
# D: held-out side
with open(R + '/inputs/list.csv', encoding='utf-8-sig', newline='') as f:
    rd = csv.DictReader(f); rows = list(rd)
print('D list columns %s; rows %d; city_status values %s' % (rd.fieldnames, len(rows), sorted(collections.Counter(r['city_status'] for r in rows).items())))
print('D list distinct vehicle days %d; cities %s' % (len({r['vehicle_day'] for r in rows}), sorted(collections.Counter(r['city'] for r in rows).items())))
with open(R + '/task_b/dev_anchors.csv', encoding='utf-8-sig', newline='') as f:
    rd = csv.DictReader(f); tb = list(rd)
print('D Task B columns %s; rows %d' % (rd.fieldnames, len(tb)))
cb = json.load(open(R + '/rows/rows.cbound.json'))
print('D Task D top keys %s; rows %d; row fields %s' % (sorted(cb), len(cb['rows']), sorted(cb['rows'][0])))
print('D Task D map_version counts %s' % sorted(collections.Counter(r.get('map_version') for r in cb['rows']).items()))
ex = sum(os.path.isfile(os.path.join(R, 'dbroot', r['member_path'].replace('\\', '/'))) for r in cb['rows'])
print('D Task D member paths existing under the DB root: %d of %d; distinct member paths %d' % (ex, len(cb['rows']), len({r['member_path'] for r in cb['rows']})))
mp = R + '/inputs/plan/manifest.json'
if os.path.isfile(mp):
    m = json.load(open(mp))
    print('D plan manifest top keys %s; scenes %d; scene fields %s' % (sorted(m), len(m['scenes']), sorted(m['scenes'][0])))
PYEOF
  echo "== end $(date '+%F %T %z')"; } 2>&1 | fm
