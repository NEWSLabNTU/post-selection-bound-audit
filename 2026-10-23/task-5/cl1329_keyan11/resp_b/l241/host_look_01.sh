# Read-only look at 241's CPU use (research 11, 2026-12-25): core count, load, the 25 busiest processes (user, pid, cpu,
# psr, nice, elapsed, command name only), and my own processes.  Writes nothing.
nproc
cat /proc/loadavg
ps -eo user:12,pid,pcpu,psr,ni,etime,comm --sort=-pcpu | head -26
echo MINE
ps -u thsxw -o pid,ppid,pcpu,psr,ni,etime,comm --sort=-pcpu | head -15
