nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2 read-only: what is formal_scheduler.py (PID 2877717) and is it about to start anything.
D=/home/thsxw/womd_training/cl213/restart_v2
date -Ins
ps -o pid,ppid,ni,etimes,stat,pcpu,args -p 2877717 --no-headers | cut -c1-200
ls -la --time-style=full-iso "$D" | head -30
head -c 1500 "$D/formal_scheduler.py" | grep -E '^"""|^#|queue|seed|order|next' | head -30
find "$D" -maxdepth 2 -newermt '2026-11-20 10:00' -printf '%TY-%Tm-%Td %TT %s %p\n' 2>/dev/null | sort | tail -15
ls /proc/2877717/fd -l 2>/dev/null | awk '{print $NF}' | grep -v -E "^/dev|socket|pipe|anon" | head -10
echo === end
