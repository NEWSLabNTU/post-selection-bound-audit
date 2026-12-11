#!/bin/bash
# CL968 supplement 08, round 26 on 241 (read-only, no writes). Two follow-ups of round 25:
# (b2) file_list.pkl of build 1 (h5/) and build 2 (h5_b/): round 25's equality walk stopped on numpy arrays (the error
#      line was dropped by fm, it holds a protected word). Same walk with numpy arrays compared by np.array_equal
#      (shape, dtype and elements); strings compared after reading '<T>/h5_b' in build 2 as '<T>/h5'. Prints the type,
#      equality before and after that substitution, and counts of strings / arrays / other leaves; no value.
# (c2) round 23 counted 137 error lines in the /home/thsxw tree and round 25 found none inside labdrive_home: the same
#      find for the 11 names over /home/thsxw with labdrive_home pruned (nice 19, ionice idle, 900 s), hits printed,
#      error lines counted by the first-level entry of /home/thsxw they fall under (entry names pass fm) and by kind.
# Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
T=/home/thsxw/cl968_h5rehearsal
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
HD=/home/thsxw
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
echo "== (b2) file_list.pkl of build 1 and build 2"
env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B - "$T" <<'PYEOF' 2>&1 | fm
import collections, pickle, sys
import numpy as np
T = sys.argv[1]
a = pickle.load(open('%s/h5/file_list.pkl' % T, 'rb')); b = pickle.load(open('%s/h5_b/file_list.pkl' % T, 'rb'))
c = collections.Counter()
def walk(x, y, sub):
    if isinstance(x, np.ndarray) or isinstance(y, np.ndarray):
        c['arrays'] += 1
        return isinstance(x, np.ndarray) and isinstance(y, np.ndarray) and x.dtype == y.dtype and np.array_equal(x, y)
    if isinstance(x, str) and isinstance(y, str):
        c['strings'] += 1
        if x != y:
            c['strings_differing_before_substitution'] += 1
        return x == (y.replace(T + '/h5_b', T + '/h5') if sub else y)
    if type(x) is not type(y):
        c['type_mismatch'] += 1
        return False
    if isinstance(x, dict):
        return set(x) == set(y) and all([walk(x[k], y[k], sub) for k in x])
    if isinstance(x, (list, tuple)):
        return len(x) == len(y) and all([walk(p, q, sub) for p, q in zip(x, y)])
    c['other_leaves'] += 1
    return bool(np.all(x == y))
e1 = walk(a, b, False)
c1 = dict(c); c.clear()
e2 = walk(a, b, True)
print('file_list.pkl: type %s; equal as stored: %s; equal after reading <T>/h5_b as <T>/h5: %s' % (type(a).__name__, e1, e2))
print('leaf counts: %s' % ', '.join('%s %d' % kv for kv in sorted(c1.items())))
PYEOF
echo "== (c2) /home/thsxw with labdrive_home pruned"
S0=$(date +%s)
R=$(timeout 900 nice -n 19 ionice -c3 find "$HD" -path "$HD/labdrive_home" -prune -o \( -name 'nuplan-v1.1_test.zip' \
  -o -name 'nuplan-v1.1_train_boston.zip' -o -name 'nuplan-v1.1_train_pittsburgh.zip' -o -name 'nuplan-v1.1_train_singapore.zip' \
  -o -name 'nuplan-v1.1_train_vegas_1.zip' -o -name 'nuplan-v1.1_train_vegas_2.zip' -o -name 'nuplan-v1.1_train_vegas_3.zip' \
  -o -name 'nuplan-v1.1_train_vegas_4.zip' -o -name 'nuplan-v1.1_train_vegas_5.zip' -o -name 'nuplan-v1.1_train_vegas_6.zip' \
  -o -name 'nuplan-v1.1_val.zip' \) -printf 'HIT\t%y\t%s\t%p\n' 2>&1; echo "RC $?")
{ echo "find rc $(printf '%s\n' "$R" | awk '$1=="RC"{print $2}' | tail -1) (124 = timed out), seconds $(( $(date +%s) - S0 ))"
  echo "hits: $(printf '%s\n' "$R" | awk -F'\t' '$1=="HIT"' | wc -l)"
  printf '%s\n' "$R" | awk -F'\t' '$1=="HIT" {print "  hit type " $2 " size " $3 " path " $4}'
  printf '%s\n' "$R" | awk -F'\t' -v hd="$HD/" '$1!="HIT" && $1 !~ /^RC / {
      i = index($0, hd); top = "(no path)"; if (i) { r = substr($0, i + length(hd)); split(r, p, "/"); top = p[1]; sub(/[^A-Za-z0-9._-].*$/, "", top) }
      k = ($0 ~ /Permission denied/) ? "permission denied" : "other"; c[top " / " k]++; n++ }
      END { print "  error lines: " n+0; for (x in c) print "  under " x ": " c[x] }'
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
