set -u
# On 133, inside tmux: pulls the four seed-07 0.1 m noise segments of 139 (windows 0-3000) over the LAN with the key the
# owner sets up (133 -> 139, /home/thsxw/.ssh/id_pull139) and writes them to the NAS beside the four segments of 133.
# Waits for the key file only (no login attempts before it exists); then at most LOGIN_TRIES logins, 60 s apart.
# Per segment: tar stream into <seg>.copying; 139 reads the copy back through its own read-only mount and compares every
# file with its local list (nas_check_139_r1.sh); only after NAS_CHECK_OK the folder is renamed to <seg>. The read-back of
# one segment runs while the next is copied. Any failure ends it with PULL_FAILED. Deletes nothing anywhere.
P=${PL_P:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments}
KEY=${PL_KEY:-/home/thsxw/.ssh/id_pull139}; H=$(cd "$(dirname "$0")" && pwd)
SRC=/var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise; W139=/var/tmp/thsxw_mtr_womd07_139_noise_20261212/nas_transfer_20261212
SEGS="seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000"; LIMIT_S=${PL_LIMIT_S:-86400}; LOGIN_TRIES=5
umask 077
log() { echo "$(date -Iseconds) $*"; }
r139() { ssh -n -i "$KEY" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o UserKnownHostsFile="$H/known_hosts_139" \
  -o ServerAliveInterval=15 -o ServerAliveCountMax=8 -c aes128-gcm@openssh.com thsxw@10.4.42.139 "$@"; }
log "PULL_WAIT for $KEY"
end=$(( $(date +%s) + LIMIT_S ))
until [ -s "$KEY" ]; do [ "$(date +%s)" -ge "$end" ] && { log "PULL_GAVE_UP no key within $LIMIT_S s"; exit 0; }; sleep 10; done
log "PULL_KEY_SEEN"; sleep 20
k=1; until [ "$(r139 hostname 2>/dev/null)" = newslab-server139 ]; do
  [ "$k" -ge "$LOGIN_TRIES" ] && { log "PULL_FAILED login to 139 refused $k times: report"; exit 0; }; k=$((k+1)); sleep 60; done
log "PULL_LOGIN_OK"
for s in $SEGS; do [ ! -e "$P/$s" ] && [ ! -e "$P/$s.copying" ] || { log "PULL_FAILED $s already on the NAS"; exit 0; }; done
check_and_place() { s=$1
  o=$(r139 "bash $W139/nas_check_139_r1.sh seg $s" 2>&1); echo "$o"
  case "$o" in "NAS_CHECK_OK $s "*) mv "$P/$s.copying" "$P/$s" && { log "PULL_PLACED $s"; return 0; };; esac
  log "PULL_CHECK_BAD $s"; return 1; }
pids=""
for s in $SEGS; do
  log "PULL_COPY $s"; mkdir "$P/$s.copying" || { log "PULL_FAILED mkdir"; exit 0; }
  r139 "tar -C $SRC/$s -cf - ." | tar -C "$P/$s.copying" --no-same-owner --no-same-permissions -xf -
  rc="${PIPESTATUS[*]}"; [ "$rc" = "0 0" ] || { log "PULL_FAILED copy $s rc $rc"; exit 0; }
  log "PULL_COPIED $s"
  check_and_place "$s" & pids="$pids $!"
done
bad=0; for q in $pids; do wait "$q" || bad=1; done
[ "$bad" = 0 ] || { log "PULL_FAILED a segment did not verify: nothing may be deleted"; exit 0; }
r139 "bash $W139/nas_check_139_r1.sh pairs" || { log "PULL_FAILED pair list"; exit 0; }
log "PULL_ALL_DONE"
