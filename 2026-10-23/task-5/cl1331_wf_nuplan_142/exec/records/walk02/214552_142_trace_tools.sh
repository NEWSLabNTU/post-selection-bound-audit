nvidia-smi -L >/dev/null
date '+NOW %F %T'; id -un; uname -r
for t in strace ltrace perf bpftrace gdb sysdig fatrace trace-cmd inotifywait; do p=$(command -v $t) && echo "HAVE $t $p" || echo "NONE $t"; done
ls -l /usr/bin/strace /usr/local/bin/strace /home/thsxw/cl464/venv310/bin/strace 2>&1 | cut -c1-120
strace -V 2>/dev/null | head -n 1
echo "ptrace_scope $(cat /proc/sys/kernel/yama/ptrace_scope 2>&1)"; echo "perf_paranoid $(cat /proc/sys/kernel/perf_event_paranoid 2>&1)"
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
df -B1 /tmp3 | tail -n 1; uptime
