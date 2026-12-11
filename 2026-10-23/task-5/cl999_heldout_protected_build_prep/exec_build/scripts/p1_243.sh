#!/bin/bash
# CL999B step 1 on 243 (read-only, no writes). Dispatch section 2 item 2: reachable; available space; the zip dir is
# there; plus the host identity lines property 3 asks the build to record. Section B (extra, read-only, code only):
# where the Task D conversion-list producer lives and whether it is bound to the development split, because the
# converter's row list for new recordings has no rehearsed producer (Task B v3 main() keeps only split
# development_v2_full and requires 146 recordings: ssh_log 5953 stdout lines 244 and 253). No list is opened, no data
# file is read, no recording is named. Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'
  echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg
  echo "== host"; hostname; nproc; grep -m1 'model name' /proc/cpuinfo; uname -sr; grep '^PRETTY_NAME=' /etc/os-release
  echo "== df -B1"; df -B1 /mnt/disk1 /home 2>&1
  echo "== zip dir $P/data/raw/nuplan/zips"
  Z=$P/data/raw/nuplan/zips
  echo "exists $([ -d "$Z" ] && echo yes || echo no), readable $([ -r "$Z" ] && [ -x "$Z" ] && echo yes || echo no)"
  n=0; b=0; for f in "$Z"/*.zip; do [ -f "$f" ] || continue; n=$((n+1)); b=$((b+$(stat -c %s "$f"))); done
  echo "regular .zip files directly inside: $n, total bytes $b (names not printed)"
  echo "== rehearsal root $P/cl999_build_rehearsal: exists $([ -e "$P/cl999_build_rehearsal" ] && echo yes || echo no)"
  echo "== B. Task D conversion-list producer (code only)"
  for d in "$P/code/task_D_dev_conversion_2026-10-23_v1" "$P/runtime/task_D_dev_conversion_2026-10-23_v1"; do
    echo "-- $d: exists $([ -d "$d" ] && echo yes || echo no)"
    [ -d "$d" ] && find "$d" -maxdepth 1 -printf '%y %s %f\n' 2>&1 | sort -k3 | head -60
  done
  C=$P/code/task_D_dev_conversion_2026-10-23_v1
  for f in "$C"/*.py; do
    [ -f "$f" ] || continue
    echo "-- ${f##*/}: $(sha256sum "$f" | cut -c1-64), $(wc -l < "$f") lines"
    echo "   lines with development_v2_full: $(grep -c 'development_v2_full' "$f"); with 2915: $(grep -c '2915' "$f"); with 146: $(grep -cw '146' "$f"); add_argument: $(grep -c 'add_argument' "$f")"
    grep -n 'add_argument\|def main\|map_version\|expected_timestamps_sha256\|expected_tokens_sha256\|dev_anchors\|cbound' "$f" | cut -c1-220 | head -40
  done
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
