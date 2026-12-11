#!/bin/bash
# CL968 round 12 on 243 (read-only): status and results of the supplement 05 job launched in round 11 (#5901).
# Waits up to 240 s for run/job_end.txt (checking every 15 s; prints the scene count while waiting), then prints:
# marker and rc files; convert stdout/stderr (stderr: last 40 lines); key fields of drive_report.json (status, P2,
# rows, seconds, refused writes, python/numpy, module files and digests, sys.path); compare.out; newer_after.txt;
# whether snap_before/snap_after are identical (diff if not); out/ entry counts; GPU compute processes vs the job's
# process tree. No writes. Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl968_rehearsal
J=$R/run
CP=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; } | fm

echo "== GPU compute processes vs the job process tree"
{ JP=$(cat "$J/job.pid" 2>/dev/null)
  TREE=$(ps -eo pid=,ppid= | awk -v r="$JP" '{p[$1]=$2} END {for (x in p) {y=x; while (y in p && y != r && y > 1) y=p[y]; if (y == r) print x}}' | sort -n | tr '\n' ' ')
  echo "job pid $JP; live processes in its tree: ${TREE:-none}"
  nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>&1 | while read -r line; do
    pid=${line%%,*}; case " $TREE " in *" $pid "*) echo "GPU process IN job tree: $line";; *) echo "GPU process not in job tree: pid $pid";; esac; done
  ps -o pid,etime,ni,pcpu,rss,args -p "$JP" 2>&1 | cut -c1-160; } 2>&1 | fm

for i in $(seq 1 16); do
  [ -f "$J/job_end.txt" ] && break
  echo "waiting: $(date '+%T') scenes written $(ls "$R/out/scenarios" 2>/dev/null | grep -c '\.pkl$')" | fm
  sleep 15
done
echo "== job_end present: $([ -f "$J/job_end.txt" ] && echo yes || echo no)"
{ for f in job_start.txt convert_start.txt convert_end.txt job_end.txt extract.rc p1.rc convert.rc compare.rc job_stopped_at.txt; do
    [ -f "$J/$f" ] && echo "$f: $(cat "$J/$f")"; done
  echo "-- convert_cmdline.txt"; cat "$J/convert_cmdline.txt"
  echo "-- convert.stdout"; cat "$J/convert.stdout" 2>&1
  echo "-- convert.stderr: $(wc -l < "$J/convert.stderr" 2>/dev/null) lines; last 40"; tail -40 "$J/convert.stderr" 2>&1 | cut -c1-300
} 2>&1 | fm

echo "== drive_report.json (key fields)"
nice -n 19 "$CP" -I -B - "$J/drive_report.json" <<'PYEOF' 2>&1 | fm
import json, sys
r = json.load(open(sys.argv[1]))
for k in ('status', 'error', 'rows_converted', 'convert_seconds', 'total_seconds', 'start_local', 'end_local', 'python_version'):
    print('%s: %s' % (k, r.get(k)))
print('p2:', json.dumps(r.get('p2'), sort_keys=True))
print('refused_writes (%d): %s' % (len(r.get('refused_writes', [])), r.get('refused_writes')))
print('result:', json.dumps(r.get('result'), sort_keys=True))
rs = r.get('row_seconds') or []
if rs:
    print('row seconds: n %d, min %.3f, median %.3f, max %.3f, sum %.1f' % (len(rs), min(rs), sorted(rs)[len(rs) // 2], max(rs), sum(rs)))
for name, m in sorted((r.get('modules') or {}).items()):
    print('module %s: file %s sha256 %s version %s' % (name, m.get('file'), m.get('sha256'), m.get('version')))
print('sys.path:', r.get('sys_path'))
PYEOF

echo "== compare.out"; { cat "$J/compare.out" 2>&1; echo "-- compare.err (last 20)"; tail -20 "$J/compare.err" 2>&1 | cut -c1-300; } | fm
echo "== newer_after.txt"; cat "$J/newer_after.txt" 2>&1 | fm
echo "== snapshots before/after"
{ if cmp -s "$J/snap_before.txt" "$J/snap_after.txt"; then echo "identical ($(wc -l < "$J/snap_before.txt") lines)"; else echo "DIFFER"; diff "$J/snap_before.txt" "$J/snap_after.txt" | head -40; fi; } 2>&1 | fm
echo "== out/ entries"
{ echo "depth 1:"; ls -la --time-style=+%T "$R/out" 2>&1; echo "scenario files: $(ls "$R/out/scenarios" 2>/dev/null | wc -l)"
  echo "runtime dirs: $(find "$R/out/.runtime" -mindepth 1 -maxdepth 1 -printf '%f(%s) ' 2>/dev/null)"
  echo "files under .runtime: $(find "$R/out/.runtime" -type f 2>/dev/null | wc -l); under run/xdg_data: $(find "$J/xdg_data" -type f 2>/dev/null | wc -l)"
  du -sb "$R/dbroot" "$R/out" 2>&1; df -h /mnt/disk1; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
