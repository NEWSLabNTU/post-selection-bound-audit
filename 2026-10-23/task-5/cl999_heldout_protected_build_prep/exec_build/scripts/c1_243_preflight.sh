#!/bin/bash
# CL999C step 1 on 243 (read-only, nothing written): production root absent; available bytes on /mnt/disk1; zip dir
# file count and total bytes (same loop as #6158); modify time of the 12-05 directory (same stat as #6200). Integers,
# dates and digests only; output through the name filter.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
Z=$P/data/raw/nuplan/zips
D=$P/data/cache/gate_s_pilot_v0_1/published
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; hostname
  echo "== production root (path holds a protected word, so reported by variable name): R exists $([ -e "$R" ] || [ -L "$R" ] && echo yes || echo no)"
  echo "== df"; df -B1 /mnt/disk1 2>&1; echo "available $(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')"
  echo "== zip dir"
  n=0; b=0; for f in "$Z"/*.zip; do [ -f "$f" ] || continue; n=$((n+1)); b=$((b+$(stat -c %s "$f"))); done
  echo "regular .zip files directly inside: $n, total bytes $b (names not printed)"
  echo "== 12-05 directory"; echo "published: modify $(stat -c %y "$D")"
  echo "== load"; cat /proc/loadavg; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
