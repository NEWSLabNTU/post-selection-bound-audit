# Read the state and stdout of the section-4 run on 241 (research 11, 2026-12-25).  Read only; prints NDPNet, AutoBot and
# Wayformer lines and the DenseTNT file's size and digest (the program sends every DenseTNT line to its 0600 file).
set -u
W=/home/thsxw/cl1329_sec4_01
date '+DATE %F %T %z'
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$W/deep_sec4_01.py" | grep -v grep | cut -c1-160
echo "rc $(cat "$W/admin/sec4_rc.txt" 2>/dev/null)"
if [ ! -s "$W/admin/end_ns" ]; then echo "STILL_RUNNING"; fi
echo "START_NS $(cat "$W/admin/start_ns" 2>/dev/null) END_NS $(cat "$W/admin/end_ns" 2>/dev/null)"
ls -l "$W/out" "$W/out/densetnt" 2>/dev/null | grep -v '^total' | awk '{print "OUT", $1, $5, $9}'
cat "$W/admin/sec4.txt"
cat "$W/admin/run.txt"
