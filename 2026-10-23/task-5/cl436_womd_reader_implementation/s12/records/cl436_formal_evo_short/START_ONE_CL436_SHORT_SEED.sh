set -eu
T=/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PREFLIGHT="$T/review/PREP_RECEIPT.json"
CPIN=8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
cd "$T"
printf '%s  %s\n' \
  3049cae98206c43be8516bf7a60a04694dba990b502aae564f994126d34c7060 "$PREFLIGHT" \
  "$CPIN" "$T/control/formal_serial_controller.py" | sha256sum -c -
PLAN_PIN=$("$PY" -I -S -B - <<'PYEOF'
from hashlib import sha256
import json
import os
from pathlib import Path
t=Path.cwd()
r=json.loads((t/'review/PREP_RECEIPT.json').read_bytes())
assert all(r[k] is True for k in ('standin_release_verified','cfg_inputs_formal_exact','files_equal','versions_equal'))
assert r['fixture_cached']==160 and r['full_sweep_was_previously_bounded_by_seconds']<10800
plan=t/'review/STANDIN_LAUNCH.json'
assert {'path':str(plan),'sha256':sha256(plan.read_bytes()).hexdigest()}==r['plan']
doc=json.loads(plan.read_bytes())
assert doc['mode']=='standin' and doc['phases']==['20261006'] and doc['run_root']==str(t/'run-root')
assert not any(os.path.lexists(t/p) for p in ('audit/reader.exit','capture/controller.out','capture/controller.err',
                                           'control/ADMISSION.jsonl','run-root'))
print(r['plan']['sha256'])
PYEOF
)
set -C
setsid nohup nice -n 19 ionice -c2 -n7 bash -c '
  set -C
  "$1" -I -B "$2/control/formal_serial_controller.py" "$2/review/STANDIN_LAUNCH.json" "$3"
  rc=$?
  printf "%s\n" "$rc" > "$2/audit/reader.exit"
  exit "$rc"
' _ "$PY" "$T" "$PLAN_PIN" </dev/null >"$T/capture/controller.out" 2>"$T/capture/controller.err" &
printf 'standin_supervisor=%s\n' "$!"
printf 'standin_plan_sha256=%s\n' "$PLAN_PIN"
