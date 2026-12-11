#!/bin/bash
# CL968 supplement 08, round 25 on 241 (read-only, no writes).
# (a) clock, nvidia-smi, free -g, load;
# (b) item 1: which parts of the three side files differ between build 1 (h5/) and build 2 (h5_b/): build_receipt.json
#     and writer_identity.json -> names of the top-level keys whose values differ; file_list.pkl -> whether the two
#     objects are equal after every string '<T>/h5_b' in build 2 is read as '<T>/h5', and the count of strings that
#     differ before that substitution. Key names, counts and booleans only; no value is printed. The python below is a
#     fixed part of this script (run from stdin by the bound interpreter), not typed at a prompt.
# (c) item 3, the lab drive: /home/thsxw/labdrive_home is an sshfs mount (round 23 line 44) inside the /home/thsxw tree
#     that round 23 searched (0 hits, 137 error lines). Here: entries directly in labdrive_home (count; readable count);
#     whether labdrive_home/thsxw exists and is readable; a second find for the 11 names restricted to labdrive_home
#     (nice 19, ionice idle, 900 s), its error lines counted by where they fall (labdrive_home/thsxw, other entries of
#     labdrive_home) and by kind (permission denied, other); the count of regular files find visited under
#     labdrive_home/thsxw. No names other than 'thsxw' are printed.
# Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
T=/home/thsxw/cl968_h5rehearsal
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LD=/home/thsxw/labdrive_home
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
echo "== (b) side files of build 1 and build 2"
env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B - "$T" <<'PYEOF' 2>&1 | fm
import json, pickle, sys
T = sys.argv[1]
for n in ('build_receipt.json', 'writer_identity.json'):
    a = json.load(open('%s/h5/%s' % (T, n))); b = json.load(open('%s/h5_b/%s' % (T, n)))
    ks = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    print('%s: top-level keys %d / %d; keys whose values differ: %s' % (n, len(a), len(b), ', '.join(ks)))
    for k in ks:
        if isinstance(a.get(k), dict) and isinstance(b.get(k), dict):
            sub = sorted(s for s in set(a[k]) | set(b[k]) if a[k].get(s) != b[k].get(s))
            print('  %s: sub-keys whose values differ: %s' % (k, ', '.join(sub)))
a = pickle.load(open('%s/h5/file_list.pkl' % T, 'rb')); b = pickle.load(open('%s/h5_b/file_list.pkl' % T, 'rb'))
cnt = {'strings_differing_before': 0}
def norm(x, y):
    if isinstance(x, str) and isinstance(y, str):
        if x != y:
            cnt['strings_differing_before'] += 1
        return x == y.replace(T + '/h5_b', T + '/h5')
    if type(x) is not type(y):
        return False
    if isinstance(x, dict):
        return set(x) == set(y) and all(norm(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)):
        return len(x) == len(y) and all(norm(p, q) for p, q in zip(x, y))
    return x == y
eq = norm(a, b)
print('file_list.pkl: type %s; equal after reading %s/h5_b as %s/h5: %s; strings differing before: %d'
      % (type(a).__name__, '<T>', '<T>', eq, cnt['strings_differing_before']))
PYEOF
echo "== (c) lab drive"
{ findmnt -rn -o TARGET,FSTYPE "$LD"
  N=$(find "$LD" -mindepth 1 -maxdepth 1 2>/dev/null | wc -l); R=0
  while IFS= read -r e; do [ -r "$e" ] && [ -x "$e" ] && R=$((R + 1)); done < <(find "$LD" -mindepth 1 -maxdepth 1 2>/dev/null)
  echo "entries directly in labdrive_home: $N; readable and enterable: $R"
  if [ -d "$LD/thsxw" ]; then echo "labdrive_home/thsxw: exists yes, readable $([ -r "$LD/thsxw" ] && echo yes || echo no)"; else echo "labdrive_home/thsxw: absent"; fi
} 2>&1 | fm
S0=$(date +%s)
R=$(timeout 900 nice -n 19 ionice -c3 find "$LD" \( -name 'nuplan-v1.1_test.zip' -o -name 'nuplan-v1.1_train_boston.zip' \
  -o -name 'nuplan-v1.1_train_pittsburgh.zip' -o -name 'nuplan-v1.1_train_singapore.zip' -o -name 'nuplan-v1.1_train_vegas_1.zip' \
  -o -name 'nuplan-v1.1_train_vegas_2.zip' -o -name 'nuplan-v1.1_train_vegas_3.zip' -o -name 'nuplan-v1.1_train_vegas_4.zip' \
  -o -name 'nuplan-v1.1_train_vegas_5.zip' -o -name 'nuplan-v1.1_train_vegas_6.zip' -o -name 'nuplan-v1.1_val.zip' \) \
  -printf 'HIT\t%y\t%s\t%p\n' 2>&1; echo "RC $?")
{ echo "find in labdrive_home: rc $(printf '%s\n' "$R" | awk '$1=="RC"{print $2}' | tail -1) (124 = timed out), seconds $(( $(date +%s) - S0 ))"
  echo "hits: $(printf '%s\n' "$R" | awk -F'\t' '$1=="HIT"' | wc -l)"
  printf '%s\n' "$R" | awk -F'\t' '$1=="HIT" {print "  hit type " $2 " size " $3 " path " $4}'
  printf '%s\n' "$R" | awk -F'\t' -v ld="$LD" '$1!="HIT" && $1 !~ /^RC / {
      w = index($0, ld "/thsxw") ? "labdrive_home/thsxw" : (index($0, ld "/") ? "other entries of labdrive_home" : "elsewhere");
      k = ($0 ~ /Permission denied/) ? "permission denied" : "other"; c[w " / " k]++ }
      END { for (x in c) print "  error lines: " x ": " c[x]; if (length(c) == 0) print "  error lines: 0" }'
  echo "regular files visited under labdrive_home/thsxw: $(timeout 600 nice -n 19 ionice -c3 find "$LD/thsxw" -type f 2>/dev/null | wc -l)"
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
