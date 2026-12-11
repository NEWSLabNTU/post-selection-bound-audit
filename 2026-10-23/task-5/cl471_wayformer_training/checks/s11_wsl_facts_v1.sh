#!/usr/bin/env bash
# CL528: can this PC's WSL host the rehearsals in an isolated namespace?  Runs inside WSL.  No network, no install, no file search.
# The last part creates tmpfs mounts inside a throw-away user+mount+pid namespace only; they vanish with it.
echo "NOW $(date -Iseconds)"
uname -sr
echo "user uid=$(id -u)"
for t in python3 unshare setsid pgrep sha256sum flock timeout stat readlink mount df; do
  printf '%s: ' "$t"
  command -v "$t" || echo absent
done
python3 --version
echo "user namespaces: $(cat /proc/sys/user/max_user_namespaces 2>/dev/null)"
unshare --user --map-root-user --mount --pid --fork --mount-proc bash -c '
  mount -t tmpfs -o size=1m tmpfs /home && mount -t tmpfs -o size=8m tmpfs /mnt && echo "ns mounts ok" || exit 1
  echo "ns processes: $(ls /proc | grep -c "^[0-9]")"
  dd if=/dev/zero of=/home/fill bs=64k 2>/dev/null
  echo "ns /home avail after fill: $(df -B1 --output=avail /home | tail -1 | tr -d " ")"
  if echo x > /home/one 2>/dev/null && [ -s /home/one ]; then echo "ns write on full: succeeded"; else echo "ns write on full: ENOSPC"; fi
'
echo "unshare rc=$?"
echo END_WSL_FACTS
