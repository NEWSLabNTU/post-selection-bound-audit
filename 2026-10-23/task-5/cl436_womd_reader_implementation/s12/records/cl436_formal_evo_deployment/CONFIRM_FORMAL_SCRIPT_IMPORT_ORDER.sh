set -eu
umask 077
T=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
P="$T/deploy/dev35"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENTRY="$T/tools/formal_evo_entry.py"
PROBE="$T/tools/formal_runtime_identity_probe.py"
test "$(realpath -- "$P")" = "$P"
test "$(realpath -- "$ENTRY")" = "$ENTRY"
printf '%s  %s\n' 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee "$ENTRY" | sha256sum -c -
set -C
cat >"$PROBE" <<'PYEOF'
from pathlib import Path
import json
import os
import sys

package = Path.cwd()
tools = Path(__file__).resolve().parent
before = list(sys.path)
expected = [str(tools), str(package/'frozen'), str(package/'cl298'),
            '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code']
assert before[:4] == expected and str(package) not in before
assert not any(name == 'womdr' or name.startswith('womdr.') for name in sys.modules)
sys.path[0] = str(package)
print(json.dumps({'kind':'actual_script_context','cwd':str(package),'actual_python':sys.executable,
                  'resolved_python':os.path.realpath(sys.executable),'version':sys.version,
                  'actual_script_prefix':before[:4],'effective_entry_order':sys.path,
                  'bytecode_writes_disabled':sys.dont_write_bytecode,'candidate_imported':False},sort_keys=True))
PYEOF
cd "$P"
nice -n 19 ionice -c2 -n7 env -i PATH=/usr/bin:/bin LANG=C.UTF-8 PYTHONNOUSERSITE=1 \
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$P/frozen:$P/cl298:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code" \
  "$PY" -B "$PROBE" </dev/null
