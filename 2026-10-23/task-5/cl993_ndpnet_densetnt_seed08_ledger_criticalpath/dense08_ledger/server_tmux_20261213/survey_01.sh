nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only survey (owner request 2026-12-13): own processes, what keeps each alive, tmux sessions, chain logs. Writes nothing.
echo "NOW $(date -Is) HOST $(hostname) UID $(id -u)"
nvidia-smi --query-compute-apps=pid,used_memory,name --format=csv,noheader | while IFS=, read -r p m n; do echo "GPU_APP $p$m$n owner $(stat -c %U /proc/$p 2>/dev/null || echo gone)"; done
echo "=== tmux"; tmux ls 2>&1
echo "=== own processes (anchor = who holds it)"
for p in $(ps -u "$(id -u)" -o pid= ); do
  [ -r /proc/$p/cmdline ] || continue
  c=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-210); [ -n "$c" ] || continue
  a=init; q=$p
  while [ -n "$q" ] && [ "$q" -gt 1 ]; do
    k=$(cat /proc/$q/comm 2>/dev/null)
    case "$k" in sshd*) a=SSHD; break;; tmux*) a=TMUX; break;; esac
    q=$(awk '/^PPid:/{print $2}' /proc/$q/status 2>/dev/null)
  done
  echo "PROC $p ppid $(awk '/^PPid:/{print $2}' /proc/$p/status 2>/dev/null) anchor $a start $(ps -o lstart= -p $p 2>/dev/null) | $c"
done
for L in /home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/handoff118_real.log /var/tmp/thsxw_dense08_root_20261211/server_waiter/chain133_real.log; do
  test -e "$L" || continue
  echo "=== LOG $L lines $(wc -l < "$L")"; head -n 2 "$L" | cut -c1-330; echo "--- key"
  grep -vE ' WAIT (receipt|handoff) ' "$L" | tail -n 25 | cut -c1-700; echo "--- tail"; tail -n 2 "$L" | cut -c1-300
done
df -h / /home/thsxw/labdrive_home 2>/dev/null
exit 0
