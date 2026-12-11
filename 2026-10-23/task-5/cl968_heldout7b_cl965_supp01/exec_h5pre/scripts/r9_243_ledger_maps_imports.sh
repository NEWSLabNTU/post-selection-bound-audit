#!/bin/bash
# CL968 round 9 on 243 (read-only). Supplement 05 step 4 preparation, after round 8 (#5898):
# production_entry.convert_scenarios needs LedgerConfig.load(--config) and a ledger writer session (live scheduler).
# The rehearsal will call that same function with the ledger session replaced by a local stub, so this round reads:
#  - cross_stage_ledger.py: imports and the LedgerConfig class (what load() reads/validates; whether it touches sqlite);
#  - ledger_client.py and native_h5_ledger_adapter.py: module-level code (import side effects);
#  - nuplan-devkit gpkg_mapsdb.py: lines about locks, writes, caches (round 8 showed maps/.../.maplocks);
#  - where nuplan, scenarionet, metadrive resolve in the convert_nuplan env (importlib find_spec, no import);
#  - the dev-conversion runtime logs dir listing (names, sizes) for any recorded convert command.
# No writes. Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
T=$P/code/task_C_cross_stage_ledger_v1_0
CP=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1; echo "== free -g"; free -g 2>&1; } | fm

echo "== cross_stage_ledger.py: imports and class LedgerConfig"
{ sha256sum "$T/cross_stage_ledger.py"
  grep -nE '^(import|from) ' "$T/cross_stage_ledger.py"
  s=$(grep -n '^class LedgerConfig' "$T/cross_stage_ledger.py" | head -1 | cut -d: -f1)
  e=$(awk -v s="$s" 'NR>s && /^(class|def) /{print NR; exit}' "$T/cross_stage_ledger.py")
  echo "-- lines $s..$((e-1))"; sed -n "${s},$((e-1))p" "$T/cross_stage_ledger.py" | cat -n
  echo "-- module-level statements (non-def/class/import, column 0)"; grep -nvE '^(\s|#|$|def |class |import |from |@|\)|\]|\})' "$T/cross_stage_ledger.py" | head -40
} 2>&1 | fm

for f in ledger_client.py native_h5_ledger_adapter.py; do
  echo "== $f: sha256, imports, module-level statements"
  { sha256sum "$T/$f"; grep -nE '^(import|from) ' "$T/$f"; grep -nvE '^(\s|#|$|def |class |import |from |@|\)|\]|\})' "$T/$f" | head -30; } 2>&1 | fm
done

echo "== nuplan-devkit gpkg_mapsdb.py: lock / write / cache lines"
G=$P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/database/maps_db/gpkg_mapsdb.py
{ sha256sum "$G"; grep -nE 'lock|Lock|open\(|write|makedirs|mkdir|cache|Cache|tmp|TMP' "$G" | head -60; } 2>&1 | fm

echo "== module origins in convert_nuplan (find_spec only, no import)"
nice -n 19 "$CP" -I -B - <<'PYEOF' 2>&1 | fm
import importlib.util, sys
print('executable', sys.executable)
for m in ('nuplan', 'scenarionet', 'metadrive', 'numpy'):
    s = importlib.util.find_spec(m)
    print(m, None if s is None else (s.origin, list(s.submodule_search_locations or [])))
PYEOF

echo "== dev-conversion runtime: logs and top-level names (sizes, mtimes)"
{ ls -la --time-style=+%F_%T "$P/runtime/task_D_dev_conversion_2026-10-23_v1/" "$P/runtime/task_D_dev_conversion_2026-10-23_v1/logs/" 2>&1 | head -60; } | fm
echo "== end $(date '+%F %T %z')"
