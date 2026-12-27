# On the PC, network drop of 12-14: one TCP connect to port 22 of 133 every STEP seconds, no login; ends when it opens or at UNTIL. No reconnect, no dialing.
# The one reconnect of this drop was done at 04:13 by another session (net_tools\records\reconnect_20261214_041335.txt).
# usage: wait_net_r1.sh HOST STEP UNTIL("YYYY-MM-DD HH:MM")
H=$1; STEP=$2; U=$(date -d "$3" +%s); nap() { read -t "$1" < <(sleep "$1") || true; }
while :; do
  if timeout 8 /usr/bin/bash -c "exec 3<>/dev/tcp/$H/22" 2>/dev/null; then echo "WAIT_END open $H $(date -Iseconds)"; exit; fi
  echo "closed $H $(date +%H:%M)"; [ $(( $(date +%s) + STEP )) -ge "$U" ] && { echo "WAIT_END time $(date -Iseconds)"; exit; }; nap "$STEP"
done
