#!/bin/bash
# CL968 H5 host precheck, round 1 on 243 (read-only discovery).
# Dispatch DISPATCH_CL968_H5_HOST_PRECHECK.md 6f94ee19 section 1 items 1-3.
# No writes on the server: output goes to stdout only (kept by ssh_log on the PC).
# Names containing protected words are dropped by fh() before printing; only their count is shown.
# Every listing command has a timeout (basis: plain ls/stat on local disk takes < 1 s; 30-120 s is a wide margin;
# a timeout is reported as rc 124 and not retried).
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
PY=$P/env/miniforge3/envs/unitraj_cu128/bin/python
fh() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) n++; else print } END { print "   [hidden by name filter: " n+0 "]" }'; }
lsf() { echo "-- ls $1"; timeout 30 nice -n 19 ls -la --time-style=+%F_%T "$1" 2>&1 | fh; echo "   [ls rc ${PIPESTATUS[0]}]"; }

echo "== host / clock"; hostname; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi
echo "== free -g"; free -g
echo "== df -h (all mounts)"; timeout 60 df -h; echo "[df rc $?]"
echo "== cpu"; lscpu | grep -E '^(Architecture|Model name|CPU\(s\)|Thread\(s\) per core|Core\(s\) per socket|Socket\(s\))'
echo "== avx512 flags in /proc/cpuinfo (first cpu)"; grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\n' | grep '^avx512' | sort | tr '\n' ' '; echo
echo "== os"; grep -E '^(PRETTY_NAME|VERSION_ID)=' /etc/os-release; uname -sr

echo "== top-level directories"
lsf /mnt/disk1/thsxw
lsf $P
lsf $P/data
lsf $P/data/scenarionet
lsf $P/code
lsf $P/runtime

echo "== dev scene dir and conversion runtime"
D=$P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
C=$P/runtime/task_D_dev_conversion_2026-10-23_v1
echo "-- $D: entries other than *.pkl"; timeout 60 nice -n 19 ls -la --time-style=+%F_%T "$D" 2>&1 | grep -v '\.pkl$' | fh
echo "-- $D: pkl count"; timeout 60 nice -n 19 find "$D" -maxdepth 1 -name '*.pkl' | wc -l
echo "-- find $C (maxdepth 3, first 300 lines)"; timeout 120 nice -n 19 find "$C" -maxdepth 3 -printf '%y %10s %TY-%Tm-%Td_%TH:%TM:%TS %p\n' 2>&1 | fh | head -n 300
echo "-- find $C total entries"; timeout 120 nice -n 19 find "$C" | wc -l

echo "== bound files: sha256 and size"
for f in $P/runtime/task_CL75_h5_serial/serial_config_v4.json \
         $P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
         $D/production_manifest.json $D/dataset_summary.pkl $D/dataset_mapping.pkl; do
  stat -c '%s %y %n' "$f"; sha256sum "$f"
done
echo "-- production_manifest.json (first 20000 bytes)"; head -c 20000 $D/production_manifest.json; echo
echo "-- serial_config_v4.json (first 20000 bytes)"; head -c 20000 $P/runtime/task_CL75_h5_serial/serial_config_v4.json; echo

echo "== dev_scene_manifest.json structure (bound env python, -I -B, no writes)"
nice -n 19 "$PY" -I -B - "$P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json" <<'PYEOF'
import json, sys
m = json.load(open(sys.argv[1], encoding='utf-8'))
def show(o, pre='', depth=0):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                print('%s%s: %s len=%d' % (pre, k, type(v).__name__, len(v)))
                if depth < 1:
                    show(v, pre + '  ', depth + 1)
            else:
                print('%s%s = %r' % (pre, k, v))
    elif isinstance(o, list) and o:
        print('%s[0] of %d:' % (pre, len(o)))
        show(o[0], pre + '  ', depth + 1)
show(m)
PYEOF
echo "[manifest python rc $?]"

echo "== 243 bound env versions"
nice -n 19 "$PY" -I -B - <<'PYEOF'
import sys, numpy, h5py
print('python', sys.version.replace('\n', ' '))
print('executable', sys.executable)
print('numpy', numpy.__version__, numpy.__file__)
print('h5py', h5py.__version__)
try:
    from numpy._core._multiarray_umath import __cpu_features__ as F
    print('numpy cpu features AVX512 true:', sorted(k for k, v in F.items() if v and k.startswith('AVX512')))
except Exception as e:
    print('numpy cpu features: n/a', repr(e))
PYEOF
echo "[env python rc $?]"
echo "== end $(date '+%F %T %z')"
