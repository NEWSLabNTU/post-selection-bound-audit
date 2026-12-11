#!/bin/bash
# CL968 round 16 on 243 (read-only): status and results of the supplement 06 job launched in round 15 (#5905).
# Waits up to 420 s for run06/job_end.txt (checking every 15 s), then prints: GPU compute processes vs the job's process
# tree; marker and rc files; per pass the command line, stdout, stderr (last 25 lines) and key fields of the drive report;
# the capture files (only the PYTHONHASHSEED line of environ, the resolved map root, open map files seen); the checker
# outputs (S06-P1/P2/P3, COPY, X1-MAP, X1-DEV, COPY-AFTER-RUNS); newer_after.txt; snap_before vs snap_after; the three
# comparisons and the byte diagnostic if it ran; disk use. No writes. Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl968_rehearsal
J=$R/run06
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

for i in $(seq 1 28); do
  [ -f "$J/job_end.txt" ] && break
  echo "waiting: $(date '+%T') rc files: $(ls "$J" | grep -c '\.rc$') scenes a $(ls "$R/out_h0_a/scenarios" 2>/dev/null | grep -c '\.pkl$') b $(ls "$R/out_h0_b/scenarios" 2>/dev/null | grep -c '\.pkl$')" | fm
  sleep 15
done
echo "== job_end present: $([ -f "$J/job_end.txt" ] && echo yes || echo no)"
{ for f in job_start.txt overrides.txt p1pre.rc copy_start.txt copy_end.txt copy.rc convert_start_a.txt convert_end_a.txt convert_a.rc \
           convert_start_b.txt convert_end_b.txt convert_b.rc pcheck.rc compare_AB.rc compare_AD.rc compare_A5.rc bytediag_AB.rc \
           job_end.txt job_stopped_at.txt; do
    [ -f "$J/$f" ] && echo "$f: $(cat "$J/$f")"; done
  echo "-- convert_params.txt"; cat "$J/convert_params.txt"
  for p in a b; do
    echo "-- pass $p: convert_cmdline_$p.txt"; cat "$J/convert_cmdline_$p.txt"
    echo "-- pass $p: convert_$p.stdout"; cat "$J/convert_$p.stdout" 2>&1
    echo "-- pass $p: convert_$p.stderr: $(wc -l < "$J/convert_$p.stderr" 2>/dev/null) lines; last 25"; tail -25 "$J/convert_$p.stderr" 2>&1 | cut -c1-300
    echo "-- pass $p: capture"
    echo "captured_at: $(cat "$J/cap_$p/captured_at.txt" 2>/dev/null)"; cat "$J/cap_$p/capture_missed.txt" 2>/dev/null
    echo "exe: $(cat "$J/cap_$p/exe.txt" 2>/dev/null)"
    echo "environ lines: $(wc -l < "$J/cap_$p/environ.txt" 2>/dev/null); PYTHONHASHSEED lines: $(grep '^PYTHONHASHSEED=' "$J/cap_$p/environ.txt" 2>/dev/null | tr '\n' ' ')"
    echo "mapres: $(cat "$J/cap_$p/mapres.txt" 2>/dev/null)"
    echo "fdseen: $(wc -l < "$J/cap_$p/fdseen.txt" 2>/dev/null) distinct"; cat "$J/cap_$p/fdseen.txt" 2>/dev/null
  done
} 2>&1 | fm

for p in a b; do
  echo "== drive_report_$p.json (key fields)"
  nice -n 19 "$CP" -I -B - "$J/drive_report_$p.json" <<'PYEOF' 2>&1 | fm
import json, sys
r = json.load(open(sys.argv[1]))
for k in ('status', 'error', 'rows_converted', 'convert_seconds', 'total_seconds', 'start_local', 'end_local', 'python_version'):
    print('%s: %s' % (k, r.get(k)))
print('p2:', json.dumps(r.get('p2'), sort_keys=True))
print('refused_writes (%d): %s' % (len(r.get('refused_writes', [])), r.get('refused_writes')))
print('result:', json.dumps(r.get('result'), sort_keys=True))
print('entry_args map_root:', (r.get('entry_args') or {}).get('map_root'))
rs = r.get('row_seconds') or []
if rs:
    print('row seconds: n %d, min %.3f, median %.3f, max %.3f, sum %.1f' % (len(rs), min(rs), sorted(rs)[len(rs) // 2], max(rs), sum(rs)))
for name in ('production_entry', 'anchor_81_adapter', 'anchor_backward_velocity_adapter', 'scenarionet', 'numpy'):
    m = (r.get('modules') or {}).get(name) or {}
    print('module %s: file %s sha256 %s version %s' % (name, m.get('file'), m.get('sha256'), m.get('version')))
PYEOF
done

echo "== checker outputs"
{ for f in p1pre.out snap_src0.out snap_src1.out snap_copy1.out snap_dev0.out snap_src2.out snap_dev1.out snap_copy2.out \
           p3.out copycheck.out x1_map.out x1_dev.out copy_after.out pcheck.out; do
    echo "-- $f"; cat "$J/$f" 2>&1; done
  echo "-- newer_after.txt"; cat "$J/newer_after.txt" 2>&1
  echo "-- snap_before vs snap_after"
  if cmp -s "$J/snap_before.txt" "$J/snap_after.txt"; then echo "identical ($(wc -l < "$J/snap_before.txt") lines)"; else echo "DIFFER"; diff "$J/snap_before.txt" "$J/snap_after.txt" | head -20; fi
} 2>&1 | fm

for c in AB AD A5; do
  echo "== compare_$c.out"; { cat "$J/compare_$c.out" 2>&1; echo "-- compare_$c.err (last 10)"; tail -10 "$J/compare_$c.err" 2>&1 | cut -c1-300; } | fm
done
if [ -f "$J/bytediag_AB.out" ]; then echo "== bytediag_AB.out"; cat "$J/bytediag_AB.out" 2>&1 | fm; else echo "== bytediag_AB.out: not run"; fi
echo "== disk"
{ du -sb "$R/maps" "$R/out_h0_a" "$R/out_h0_b" "$J" 2>&1; echo "scenario files: a $(ls "$R/out_h0_a/scenarios" 2>/dev/null | wc -l), b $(ls "$R/out_h0_b/scenarios" 2>/dev/null | wc -l)"
  df -h /mnt/disk1; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
