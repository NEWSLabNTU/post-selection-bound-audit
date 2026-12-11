#!/bin/bash
# CL996 on 241, second connection (read-only, no writes): round q241 found HEADER.json (814 bytes) in each of the three
# ledger dirs but my key filter matched no numeric field. This reads only those three HEADER.json files and prints
# their structure: every key path down to depth 5 with its type; integers and floats with their value; strings with
# their length only; lists with their length (numeric lists also sum, min, max); at most 120 lines per file. No other
# file is opened or named. clock, nvidia-smi, free -g first. Every output line passes fm after an on-server self-test.
# P and PY are overrides for the local synthetic smoke only.
set -u
export LC_ALL=C
P=${CL996_PREFIX:-}
PY=${CL996_PY:-/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python}
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg; } | fm
for s in 20261006 20261007 20261008; do
  echo "-- LEDGER_$s HEADER.json"
  env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B - "$P/home/thsxw/cl131/formal_s$s/ledger/HEADER.json" <<'PYEOF' 2>&1 | fm
import json, sys
p = sys.argv[1]
o = json.load(open(p))
out = []
def walk(x, path, depth):
    if len(out) >= 120:
        return
    if isinstance(x, dict):
        out.append('%s: dict, %d keys' % (path or '<top>', len(x)))
        if depth < 5:
            for k in x:
                walk(x[k], (path + '.' if path else '') + str(k), depth + 1)
    elif isinstance(x, list):
        nums = [v for v in x if isinstance(v, (int, float)) and not isinstance(v, bool)]
        if x and len(nums) == len(x):
            out.append('%s: list of %d numbers; sum %s; min %s; max %s' % (path, len(x), sum(nums), min(nums), max(nums)))
        else:
            out.append('%s: list of %d items' % (path, len(x)))
    elif isinstance(x, bool) or x is None:
        out.append('%s: %s' % (path, type(x).__name__))
    elif isinstance(x, (int, float)):
        out.append('%s: %s = %s' % (path, type(x).__name__, x))
    elif isinstance(x, str):
        out.append('%s: str, length %d' % (path, len(x)))
    else:
        out.append('%s: %s' % (path, type(x).__name__))
walk(o, '', 0)
print('\n'.join(out))
print('lines printed: %d' % len(out))
PYEOF
done
echo "== end $(date '+%F %T %z')"
