#!/bin/bash
# CL999D step 1, walk part 4 (read-only on 241): how the dev per-window city column was produced.
# The dev attribute stand-in took city = eval_windows.csv city_stratum (prep_rehearsal_inputs_02.py:82); features_v1.py
# copies city_stratum from the folds rows. This reads: stage1.sh of policy_pipeline_v1_0 (the feature-table command),
# features_v1.py lines 340-410, the folds-file header and the distinct city_stratum values with counts (dev data), and
# greps the named code folders for the producer of a city_stratum column. Writes nothing. Output passes the name filter.
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
B=/home/thsxw/cl131
P=$B/policy_pipeline_v1_0
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{
echo "== clock $(date '+%F %T %z')"
echo "== stage1.sh, one token per line"; tr ' ' '\n' < "$P/stage1.sh" | grep -v '^$' | sed 's/split/SPL/g'
echo "== features_v1.py 340-410"; sed -n '340,410p' "$P/code/cl162/features_v1.py"
for f in "$P/features/eval_windows.csv" "$B/policy_pipeline_v1_2_cl224/supp01/code/inputs/folds.csv"; do
  echo "== $f"; sha256sum "$f"; head -1 "$f"
  python3 - "$f" <<'PY'
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline='')))
print('rows', len(rows))
if rows and 'city_stratum' in rows[0]:
    print('city_stratum counts', sorted(collections.Counter(r['city_stratum'] for r in rows).items()))
PY
done
echo "== producers of a city_stratum column (named code folders)"
for d in "$P/code" "$B/policy_pipeline_v1_2_cl224/supp01/code" "$B/policy_pipeline_v1_2_cl224/code"; do
  grep -rln --include='*.py' "city_stratum" "$d" 2>/dev/null | head -20; done
echo "== lines that assign city_stratum or read city/city_status"
for d in "$P/code" "$B/policy_pipeline_v1_2_cl224/supp01/code" "$B/policy_pipeline_v1_2_cl224/code"; do
  grep -rn --include='*.py' -E "city_status|\['city'\]|'city_stratum':|city_stratum =" "$d" 2>/dev/null | grep -v '/tests/' | head -30; done
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
