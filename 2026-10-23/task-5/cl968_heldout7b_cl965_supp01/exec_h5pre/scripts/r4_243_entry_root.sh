#!/bin/bash
# CL968 H5 host precheck, round 4 on 243 (read-only). Supplement 01 (eeca5674) section 2 items 1-2.
# Round 3 (ssh_log #5865) found the conversion entry in logs/smoke.stderr.log of the dev conversion runtime:
#   code/task_C_cross_stage_ledger_v1_0/production_entry.py (args.dbroot, args.map_root), adapters
#   anchor_81_adapter.py, anchor_backward_velocity_adapter.py, env envs/convert_nuplan (nuplan-devkit).
# This round opens those named files and the ledger config named in CL82 REPORT section 3.1, by exact path.
# No directory walk, no writes; interpreters run with -I -B and only print versions.
# Same name filter as round 3 (fm), with an on-server self-test that aborts before any other output.
# Timeouts: a few files; 30-60 s is a wide margin; a timeout prints rc 124 and is not retried.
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

echo "== clock"; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "== free -g"; free -g

echo "== entry and adapters: size, mtime, sha256"
for f in production_entry.py anchor_81_adapter.py anchor_backward_velocity_adapter.py cross_stage_ledger.py; do
  stat -c '%s bytes, mtime %y  %n' "$T/$f" 2>&1; sha256sum "$T/$f" 2>&1
done
echo "-- production_entry.py: argument definitions, defaults and lines naming roots or interpreters"
timeout 30 grep -nE 'add_argument|dbroot|map_root|db_root|default=|python|sys\.executable|subprocess|NUPLAN|environ' "$T/production_entry.py" 2>&1 | fm
echo "-- anchor_81_adapter.py: lines naming roots"
timeout 30 grep -nE 'dbroot|db_root|map_root|member_path|NUPLAN|environ|data/cache' "$T/anchor_81_adapter.py" 2>&1 | fm

echo "== ledger config named in CL82 REPORT section 3.1"
F=$P/configs/task_C_cross_stage_ledger_v1_0/production.json
stat -c '%s bytes, mtime %y  %n' "$F" 2>&1; sha256sum "$F" 2>&1
timeout 30 head -c 40000 "$F" 2>&1 | fm

echo "== convert_nuplan env versions (-I -B, version prints only)"
ls -la "$CP" 2>&1
nice -n 19 "$CP" -I -B - <<'PYEOF' 2>&1 | fm
import sys
print('python', sys.version.replace('\n', ' '))
print('executable', sys.executable)
try:
    import numpy
    print('numpy', numpy.__version__, numpy.__file__)
except Exception as e:
    print('numpy import failed', repr(e))
PYEOF
echo "[convert_nuplan python rc ${PIPESTATUS[0]}]"
echo "== end $(date '+%F %T %z')"
