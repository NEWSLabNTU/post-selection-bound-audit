# Read-only: which parent keeps each process of this account alive. KEEPER = tmux (an ancestor is the tmux server), sshd (an ancestor is an
# sshd session: ends with the connection), systemd (user manager or detached). This script's own connection is marked SELF.
echo "WHO_KEEPS $(date -Iseconds) $(hostname) uptime $(cut -d' ' -f1 /proc/uptime)"; U=$(id -un); self=$$
keeper() { local p=$1 c k=; while [ "$p" -gt 1 ] 2>/dev/null; do [ "$p" = "$self" ] && { echo SELF; return; }; c=$(cat /proc/$p/comm 2>/dev/null) || break
    case "$c" in tmux*) echo tmux; return ;; sshd*) echo sshd; return ;; systemd) echo systemd; return ;; esac; p=$(awk '/^PPid:/{print $2}' /proc/$p/status 2>/dev/null); [ -n "$p" ] || break; done; echo "init"; }
ps -u "$U" -o pid=,ppid=,sid=,lstart=,args= --sort=start_time | while read -r pid ppid sid d1 d2 d3 d4 d5 args; do k=$(keeper "$pid"); [ "$k" = SELF ] && continue; [ -e /proc/$pid ] || continue
  echo "P $k pid $pid ppid $ppid sid $sid start $d2 $d3 $d4 hup_ignored $(awk '/^SigIgn:/{print substr($2,16,1)}' /proc/$pid/status 2>/dev/null) cwd $(readlink /proc/$pid/cwd 2>/dev/null) | $(echo "$args" | tr '\n' ' ' | cut -c1-230)"; done
echo "TMUX $(tmux -V 2>/dev/null)"; tmux list-panes -a -F 'W #{session_name}:#{window_name} pane_pid #{pane_pid} dead #{pane_dead} cmd #{pane_current_command}' 2>&1
for t in $(pgrep -u "$U" -x 'tmux: server' ; pgrep -u "$U" -f '^tmux'); do echo "TMUX_SERVER $t ppid $(awk '/^PPid:/{print $2}' /proc/$t/status) cgroup $(cut -d: -f3 /proc/$t/cgroup | head -n 1)"; done | sort -u
echo "LOGIND $(grep -hE '^[[:space:]]*(KillUserProcesses|KillOnlyUsers|KillExcludeUsers)' /etc/systemd/logind.conf /etc/systemd/logind.conf.d/*.conf 2>/dev/null | tr '\n' ' ') linger $(loginctl show-user "$U" -p Linger 2>/dev/null)"
echo "CRON $(crontab -l 2>/dev/null | grep -vc '^#') lines"; echo WHO_KEEPS_END
