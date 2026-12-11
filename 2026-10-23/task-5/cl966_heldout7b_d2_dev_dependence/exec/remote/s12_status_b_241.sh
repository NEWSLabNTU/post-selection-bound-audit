# CL966 supplement 02 step 5: read status once rc exists.  Read-only.
date '+%F %T %z'
B=/home/thsxw/cl131/cl966_d2/b_real
if [ -f "$B/rc" ]; then echo "rc file: $(cat $B/rc)"; else echo "rc file absent"; fi
ls -la "$B" "$B/s1" "$B/s2" 2>/dev/null
for f in start s1.start s1.end s1.rc s2.start s2.end s2.rc end; do printf '%s %s\n' "$f" "$(cat $B/$f 2>/dev/null)"; done
cat "$B/s1.stderr" 2>/dev/null | tail -8
cat "$B/s2.stderr" 2>/dev/null | tail -5
cat /home/thsxw/cl131/cl966_d2/b_real.nohup 2>/dev/null | tail -5
ps -o pid,etime,args -u thsxw | grep -E "run_d2|d2_dayseries|d2_f1" | grep -v grep
