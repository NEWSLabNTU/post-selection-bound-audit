nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only host state after the 2026-12-13 18:24 network drop: boot time, card users, tmux sessions, free space. Nothing is written.
echo "NOW $(date -Is) HOST $(hostname) BOOT $(uptime -s)"
echo "--- card processes"
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader | sort -un); do ps -o pid,user:12,lstart,stat,cmd -p "$p" --no-headers | cut -c1-260; done
echo "--- tmux"; tmux ls 2>&1
echo "--- space"; df -h --output=target,avail,pcent -x tmpfs -x devtmpfs -x squashfs -x overlay 2>/dev/null | cut -c1-120
echo "--- long jobs of this user"; ps -u "$(id -un)" -o pid,lstart,etimes,stat,cmd --no-headers | awk '$7>600' | grep -vE 'systemd|sd-pam|sshd|ssh-agent|gnome|dbus|pipewire|pulseaudio|sleep |gvfs|snap|Xwayland|ibus|tracker|evolution|xdg' | cut -c1-230 | head -40
