#!/bin/bash
# CL999B supplement 01, fetch on 243 (read-only, no writes): the bytes of the two original programs to be copied
# (Task B v3 enumerate_dev_anchors.py, Task D build_c_bound_lists.py) and the Task B config, as base64 with sha256, so
# the copies are made from the exact files; plus names (fm-filtered) in the Task B run dir and the Task D lists/logs/
# reports dirs and the sha256 of the original dev outputs, to bind the positive-control references. No data row is
# printed, no list is opened. Every output line passes fm after an on-server self-test.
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
B=$P/code/task_B_dev_manifest_2026-10-23_v3
BR=$P/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1
D=$P/code/task_D_dev_conversion_2026-10-23_v1
DR=$P/runtime/task_D_dev_conversion_2026-10-23_v1
{ echo "== clock"; date '+%F %T %z'
  echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1
  for f in "$B/enumerate_dev_anchors.py" "$B/task_B_config.json" "$D/build_c_bound_lists.py"; do
    echo "== FILE ${f##*/} sha256 $(sha256sum "$f" | cut -c1-64) bytes $(stat -c %s "$f")"
    echo "-- BEGIN BASE64"; base64 -w 76 "$f"; echo "-- END BASE64"
  done
  echo "== Task B code dir and run dir (names, sizes)"; find "$B" "$BR" -maxdepth 1 -type f -printf '%s %p\n' | sort -k2
  echo "== sha256 of Task B run outputs"; ( cd "$BR" && sha256sum dev_anchors.csv dev_anchors.json run_result.json count_summary.json 2>&1 )
  echo "== Task D runtime subdirs (names, sizes, depth 2)"; find "$DR/lists" "$DR/logs" "$DR/reports" -maxdepth 2 -printf '%y %s %p\n' 2>&1 | sort -k3 | head -80
  echo "== sha256 of Task D lists"; for f in "$DR"/lists/*; do [ -f "$f" ] && sha256sum "$f"; done
  echo "== Task D logs mentioning build_c_bound_lists (file names, first 5 matching lines each)"
  grep -l 'build_c_bound_lists' "$DR"/logs/* "$DR"/reports/* 2>/dev/null | while read -r f; do echo "-- $f"; grep -n 'build_c_bound_lists' "$f" | cut -c1-400 | head -5; done
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
