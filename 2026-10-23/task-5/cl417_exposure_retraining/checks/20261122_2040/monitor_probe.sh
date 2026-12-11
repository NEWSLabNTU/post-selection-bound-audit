# CL417 supplement 08 liveness probe on 241. Read-only: creates, changes and signals nothing.
export LC_ALL=C
H=/home/thsxw/cl417_exposure
W=$H/ctl/watch3
now=$(date +%s)
date -Iseconds
JP=$(cat $H/mx_r2/code/job/job.pid)
WP=$(cat $W/watch.pid)
if grep -qa job_formal_local /proc/$JP/cmdline 2>/dev/null; then echo job=alive; else echo job=GONE; fi
if grep -qa watch_241_v3 /proc/$WP/cmdline 2>/dev/null; then echo watcher=alive; else echo watcher=GONE; fi
if [ -e $H/mx_r2/code/job/terminal.json ]; then echo terminal=present; else echo terminal=absent; fi
echo "alerts=$(find $W -maxdepth 1 -name 'ALERT*' | wc -l)"
SL=$(find $H/mx_r2/runtime -name step_log_rank0.jsonl | head -1)
echo "steps=$(wc -l < $SL)"
a=$(( now - $(stat -c %Y $SL) ))
if [ $a -gt 1800 ]; then echo "steps_stale=yes age_s=$a"; else echo "steps_stale=no"; fi
b=$(( now - $(stat -c %Y $W/state.json) ))
if [ $b -gt 1800 ]; then echo "watcher_stale=yes age_s=$b"; else echo "watcher_stale=no"; fi
f=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
if [ "$f" -lt 50000000000 ]; then echo "evo_below_50GB=yes free=$f"; else echo "evo_below_50GB=no free=$f"; fi
if [ -e $H/my_r2/code ]; then echo my_deployed=yes; else echo my_deployed=no; fi
echo probe_end
