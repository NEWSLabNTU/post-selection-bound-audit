set -u
# research 11, 2026-12-22. Read-only: what runs under this account on the host. Reads /proc via ps, free, uptime, nvidia-smi, tmux ls. Writes nothing.
date -Is
hostname
uptime
free -g | head -n 2
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>/dev/null || echo NO_GPU_QUERY
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>/dev/null || true
echo PROCESSES
ps -u "$(id -un)" -o pid,ppid,etime,pcpu,rss,args --sort=start_time | grep -v -E 'sshd:|bash --noprofile|ps -u|grep -v|cut -c' | cut -c1-230 | tail -n 45
echo TMUX
tmux ls 2>/dev/null || echo NO_DEFAULT_TMUX
