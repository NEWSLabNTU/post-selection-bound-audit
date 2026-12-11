#!/bin/bash
# CL999C 243 production job status (read-only). The production root path holds a protected word, so it is replaced by
# <ROOT> before the name filter; recording ids are masked by the filter. Prints markers, per-recording extraction
# progress as counts, the stop file if any, the last lines of stage outputs, whether the job process is alive, df.
set -u
export LC_ALL=C
R=/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build; J=$R/run
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock $(date '+%F %T %z')"
  echo "== markers: $(ls "$J" | grep -E '\.done$|\.rc$|job_end|job_stopped' | tr '\n' ' ')"
  echo "== extraction: recordings planned $(cut -d' ' -f1 "$R/allow/members.txt" 2>/dev/null | sort -n -u | wc -l), done $(ls "$J/extract" 2>/dev/null | grep -c '\.done$'), rc files $(ls "$J/extract" 2>/dev/null | grep -c '\.rc$'), nonzero rc $(cat "$J"/extract/*.rc 2>/dev/null | grep -vcx 0)"
  for f in job_stopped_at.txt extract.out maps_same.out maps_copy.out taskb.out taskd.in taskd.out readers.out coverage.out sums.out receipt243.out delchk.out maps_after.out newer_after.txt job_end.txt; do
    [ -s "$J/$f" ] && { echo "-- $f"; tail -12 "$J/$f"; }; done
  for f in taskb.err taskd.err readers.err; do [ -s "$J/$f" ] && { echo "-- tail $f"; tail -5 "$J/$f"; }; done
  for f in job_start.txt readers_start.txt readers_end.txt; do [ -s "$J/$f" ] && echo "$f: $(cat "$J/$f")"; done
  p=$(cat "$J/job.pid" 2>/dev/null); echo "== job process alive: $([ -n "$p" ] && [ -d "/proc/$p" ] && echo yes || echo no)"
  echo "== load $(cat /proc/loadavg)"; df -B1 /mnt/disk1; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
