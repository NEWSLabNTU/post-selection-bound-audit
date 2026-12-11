# CL966 segment A: read-only status of the rehearsal on 241.  No writes, no signals.
date '+%F %T %z'
H=/home/thsxw/cl131/cl966_d2/rehearsal_a
cat "$H/driver.status" 2>/dev/null
ls "$H"
for d in a1 a2; do echo "== $d"; ls "$H/$d" 2>/dev/null; cat "$H/$d/rc" 2>/dev/null; tail -3 "$H/$d/s1.stderr" 2>/dev/null; done
cat "$H/driver.rc" 2>/dev/null
ps -o pid,ppid,ni,etime,pcpu,rss,args -u thsxw | grep -E "rehearsal_a|d2_|cl162" | grep -v grep
free -g | head -2
