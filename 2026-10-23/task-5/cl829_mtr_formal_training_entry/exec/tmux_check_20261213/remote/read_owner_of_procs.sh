nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: who holds each process of the MTR nuPlan line (tmux, detached under init, or an SSH session)
date -Is; hostname
echo "== logind"
grep -hE '^[^#]*KillUserProcesses' /etc/systemd/logind.conf /etc/systemd/logind.conf.d/*.conf 2>/dev/null || echo "KillUserProcesses not set (no active line)"
loginctl show-user "$(id -un)" -p Linger 2>&1
echo "== tmux"
tmux ls 2>&1
tmux list-panes -a -F '#{session_name} pane_pid=#{pane_pid} dead=#{pane_dead}' 2>&1
echo "== processes"
PAT='mtr_eval_118_20261212|chain118\.py|ledger_4090|chain_prod\.sh|chain_mtr\.py|auto_resume_142\.py|waiter_mig_b1|accept_mig08|thsxw_mtr_formal|launch_0[78]_a0001'
for p in $(pgrep -u "$(id -un)" -f "$PAT"); do
  [ "$p" = "$$" ] && continue
  [ -r /proc/$p/stat ] || continue
  a=$p; chain=""; holder=none
  while [ "${a:-0}" -gt 1 ] 2>/dev/null; do
    c=$(cat /proc/$a/comm 2>/dev/null); chain="$chain $a($c)"
    case "$c" in tmux*) holder=tmux;; sshd*) holder=SSH;; esac
    a=$(awk '/^PPid:/{print $2}' /proc/$a/status 2>/dev/null)
  done
  [ $holder = none ] && holder=init
  echo "PID $p HOLDER $holder $(ps -o sid=,tty=,etime= -p $p | tr -s ' ')"
  echo "  chain:$chain"
  echo "  args: $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-210)"
  echo "  fd0=$(readlink /proc/$p/fd/0) fd1=$(readlink /proc/$p/fd/1) fd2=$(readlink /proc/$p/fd/2)"
  echo "  cgroup: $(head -n 1 /proc/$p/cgroup)"
done
echo READ_OWNER_DONE
