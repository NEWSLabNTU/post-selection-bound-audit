#!/bin/bash
# CL996 on 241 (read-only, no writes). One connection: clock, nvidia-smi, free -g, load; then for each path of the
# dispatch: du -sb (bytes), find -type f | wc -l (files); for the three ledger dirs also the action-row field of the
# ledger's own header file (files at depth 1 of the ledger dir whose name contains 'header' or 'manifest'; JSON:
# numeric scalar fields, top level and one level down, whose key name contains row / action / count / n_ / num /
# total / len; plain text: key=value or key: value lines of those keys). No data file is opened, no other file name
# is printed. Then df -B1 for /home, /mnt/evo, /mnt/disk1. Every output line passes fm after an on-server self-test.
# P (empty on the server) prefixes every path, only for the local synthetic smoke; PY likewise.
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
measure() { # LABEL DIR
  local L=$1 D=$P$2 S0 B BR F FR
  if [ ! -d "$D" ]; then echo "SIZE $L: directory absent or not a directory: $2"; return; fi
  S0=$(date +%s)
  B=$(timeout 1500 nice -n 19 ionice -c3 du -sb "$D" 2>/dev/null); BR=$?; B=${B%%[[:space:]]*}
  F=$(timeout 1500 nice -n 19 ionice -c3 find "$D" -type f 2>/dev/null | wc -l)
  echo "SIZE $L: path $2; du -sb bytes ${B:-none}; files $F; du rc $BR; seconds $(( $(date +%s) - S0 )); at $(date '+%F %T %z')"
}
echo "== sizes"
{ measure H5_DEV /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
  measure CACHE_V2 /home/thsxw/cl131/formal_s20261007/cache_v2
  measure F0_FEATURES /home/thsxw/cl131/policy_pipeline_v1_0/features
  for s in 20261006 20261007 20261008; do measure LEDGER_$s /home/thsxw/cl131/formal_s$s/ledger; done; } 2>&1 | fm
echo "== ledger header row fields"
for s in 20261006 20261007 20261008; do
  echo "-- LEDGER_$s"
  env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B - "$P/home/thsxw/cl131/formal_s$s/ledger" <<'PYEOF' 2>&1 | fm
import json, os, re, sys
d = sys.argv[1]
K = re.compile(r'row|action|count|^n_|_n$|num|total|len', re.I)
c = sorted(n for n in os.listdir(d) if os.path.isfile(os.path.join(d, n)) and re.search(r'header|manifest', n, re.I))
print('header candidates at depth 1: %d' % len(c))
for n in c:
    p = os.path.join(d, n); print('  file %s; bytes %d' % (n, os.path.getsize(p)))
    if n.lower().endswith('.json'):
        try:
            o = json.load(open(p))
        except Exception as e:
            print('    json not parsed: %s' % type(e).__name__); continue
        hits = []
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, (int, float)) and not isinstance(v, bool) and K.search(k): hits.append((k, v))
                if isinstance(v, dict):
                    for k2, v2 in v.items():
                        if isinstance(v2, (int, float)) and not isinstance(v2, bool) and K.search(k2): hits.append((k + '.' + k2, v2))
        print('    top-level type %s; matching numeric fields %d' % (type(o).__name__, len(hits)))
        for k, v in hits: print('    field %s = %s' % (k, v))
    elif n.lower().endswith(('.txt', '.tsv', '.csv', '.md')):
        m = 0
        for line in open(p, errors='replace'):
            r = re.match(r'\s*([A-Za-z_][\w.]*)\s*[:=]\s*(-?\d+)\s*$', line)
            if r and K.search(r.group(1)): print('    field %s = %s' % r.groups()); m += 1
        print('    text key-value fields matching: %d' % m)
    else:
        print('    not parsed (suffix %s)' % os.path.splitext(n)[1])
PYEOF
done
echo "== df -B1"
{ for m in /home /mnt/evo /mnt/disk1; do echo "-- $m"; df -B1 --output=target,size,used,avail "$P$m" 2>&1; done; } | fm
echo "== end $(date '+%F %T %z')"
