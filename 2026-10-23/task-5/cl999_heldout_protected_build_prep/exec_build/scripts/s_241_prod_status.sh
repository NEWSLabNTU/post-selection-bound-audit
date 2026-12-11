#!/bin/bash
# CL999C 241 production job status (read-only). The production root path holds a protected word, so it is replaced by
# <ROOT> before the name filter; recording ids are masked by the filter. Prints markers, the stop file if any, stage
# outputs (receipt.out whole: digests, integers and host only), build times, whether the job is alive, df and du.
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build; J=$R/run
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{ echo "== clock $(date '+%F %T %z')"
  echo "== markers: $(ls "$J" | grep -E '\.done$|\.rc$|job_end|job_stopped' | tr '\n' ' ')"
  [ -s "$J/pullsum.out" ] && { echo "-- pullsum.out (summary line and count only)"; grep '^sha256sum -c rc' "$J/pullsum.out"; echo "lines not ending in ': OK': $(grep -v '^sha256sum -c rc' "$J/pullsum.out" | grep -vc ': OK$')"; }
  [ -s "$J/receipt.out" ] && { echo "-- receipt.out"; cat "$J/receipt.out"; }
  for f in job_stopped_at.txt params.txt pre.out plan.out mcheck.out receipt_check.out c0.out builda.rc buildb.rc bytes.out h5sha.out elig.out post.out job_end.txt; do
    [ -s "$J/$f" ] && { echo "-- $f"; tail -25 "$J/$f"; }; done
  grep -h 'Elapsed (wall\|Maximum resident' "$J/builda.err" "$J/buildb.err" 2>/dev/null
  for f in elig.err job.nohup; do [ -s "$J/$f" ] && { echo "-- tail $f"; tail -5 "$J/$f"; }; done
  p=$(cat "$J/job.pid" 2>/dev/null); echo "== job process alive: $([ -n "$p" ] && [ -d "/proc/$p" ] && echo yes || echo no)"
  echo "== load $(cat /proc/loadavg)"; df -B1 /home; echo "root bytes $(du -sb "$R" 2>/dev/null | cut -f1)"; } 2>&1 | fm
echo "== end $(date '+%F %T %z')"
