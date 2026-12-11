set -euC
umask 077
T=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PLAN=fa845cb56cb66b898b756263cedd42ecd04251f6a061ce3ca109cce5261eccd2
RELEASE=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
PRE=b6c6dd0919b7ba1dca20cb5d2e17d606644224bd6464b18db8f576efb63b6d3d
cd "$T/deploy/dev35"
printf '%s  %s\n' "$PLAN" "$T/bindings/FORMAL_LAUNCH.json" "$RELEASE" "$T/bindings/RELEASE.json" \
    "$PRE" "$T/audit/FORMAL_PRELAUNCH.json" \
    8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006 "$T/control/formal_serial_controller.py" |
  sha256sum -c -
"$PY" -I -B - "$T" "$PLAN" "$RELEASE" <<'PYEOF'
from pathlib import Path
import json
import os
import socket
import sys
t=Path(sys.argv[1])
p=json.loads((t/'audit/FORMAL_PRELAUNCH.json').read_bytes())
assert socket.gethostname() == p['host'] == 'newslab-server-241'
assert p['launch_plan_sha256'] == sys.argv[2] and p['release_sha256'] == sys.argv[3]
assert p['s4']['result'] == 'pass' and (p['s4']['anchors_matched'], p['s4']['scenes_matched']) == (61,5867)
assert p['layout'] == 'original_check_layout_pass'
assert not any(os.path.lexists(t/n) for n in ('run-root','control/admission.lock','control/ADMISSION.jsonl',
               'capture/controller.out','capture/controller.err','audit/reader.exit'))
PYEOF
setsid nohup /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 /bin/bash --noprofile --norc -c '
  set -Cu
  umask 077
  "$1" -I -B "$2/control/formal_serial_controller.py" "$2/bindings/FORMAL_LAUNCH.json" "$3"
  rc=$?
  printf "%s\n" "$rc" > "$2/audit/reader.exit"
  exit "$rc"
' _ "$PY" "$T" "$PLAN" </dev/null >"$T/capture/controller.out" 2>"$T/capture/controller.err" &
printf 'formal_supervisor_pid=%s\nformal_plan_sha256=%s\nformal_prelaunch_sha256=%s\n' "$!" "$PLAN" "$PRE"
