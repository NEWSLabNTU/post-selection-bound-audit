set -u
# Read-only on 139 (2026-12-12): how the NAS is mounted here, which key files this account already has (names only), and
# whether the routes already in use elsewhere in this project are reachable. No writes, no key content printed.
echo "NOW $(date -Iseconds) $(hostname)"
grep labdrive /proc/mounts | sed -E 's/(password|passwd|credentials)=[^, ]*/\1=HIDDEN/g' | cut -c1-400
ls -l ~/.ssh 2>/dev/null | awk '{print $1,$5,$9}'
for h in 10.4.42.133 10.4.42.241 140.112.28.100; do
  timeout 5 bash -c "exec 3<>/dev/tcp/$h/22" 2>/dev/null && echo "PORT22 $h open" || echo "PORT22 $h closed"
done
ip -br addr 2>/dev/null | awk '{print $1,$2}' ; for i in /sys/class/net/e*; do echo "$(basename "$i") speed $(cat "$i/speed" 2>/dev/null)"; done
ssh -V 2>&1
df -B1 --output=target,avail 2>/dev/null | sort -k2 -n | tail -n 6
echo PROBE139_END
