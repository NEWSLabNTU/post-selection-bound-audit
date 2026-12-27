set -u
# On 133, inside tmux: brings the verified seed-06 and seed-08 noise segments of 139 (windows 0-3000) to the NAS beside the
# segments of 133, with the key the owner set up on 2026-12-12 (133 -> 139). Looks every INTERVAL s; a segment is taken only
# when its SEG_VERIFIED.json exists on 139. Copy to <seg>.copying, sha256sum -c against its SHA256SUMS.txt, file count,
# rename. One segment at a time. Deletes nothing on either host or the NAS. Ends when all eight are placed or after LIMIT_S.
B139=${PN_B139:-/mnt/wd/thsxw}; NAS=${PN_NAS:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205}
KH=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139; INTERVAL=${PN_INTERVAL:-600}; LIMIT_S=${PN_LIMIT_S:-432000}
umask 077
log() { echo "$(date -Iseconds) $*"; }
r139() { ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes \
  -o UserKnownHostsFile="$KH" -o ServerAliveInterval=15 -o ServerAliveCountMax=8 -c aes128-gcm@openssh.com thsxw@10.4.42.139 "$@"; }
[ -n "${PN_STUBS:-}" ] && . "$PN_STUBS"
end=$(( $(date +%s) + LIMIT_S )); bad=" "; log "PN_START pid $$"
while :; do
  left=0
  for s in 06 08; do for g in seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000; do
    P=$NAS/s${s}_noise_0p1m_20261212/segments; S=$B139/thsxw_mtr_womd${s}_139_noise_20261212/noise/$g
    [ -d "$P/$g" ] && continue
    case "$bad" in *" $s/$g "*) continue;; esac
    left=$((left+1))
    r139 "test -s $S/SEG_VERIFIED.json" || continue
    mkdir -p "$P"
    [ -e "$P/$g.copying" ] && { log "PN_BAD $s/$g an earlier .copying exists: report"; bad="$bad$s/$g "; continue; }
    log "PN_COPY $s/$g"; mkdir "$P/$g.copying"
    r139 "tar -C $S -cf - ." | tar -C "$P/$g.copying" --no-same-owner --no-same-permissions -xf -; rc="${PIPESTATUS[*]}"
    nl=$(wc -l < "$P/$g.copying/SHA256SUMS.txt" 2>/dev/null || echo 0)
    nf=$(find "$P/$g.copying" -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json | wc -l)
    if [ "$rc" = "0 0" ] && [ "$nl" -gt 0 ] && [ "$nl" = "$nf" ] && (cd "$P/$g.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt) && mv "$P/$g.copying" "$P/$g"; then
      log "PN_PLACED $s/$g files $nf"; left=$((left-1))
    else log "PN_BAD $s/$g rc $rc listed $nl copied $nf: report"; bad="$bad$s/$g "; fi
  done; done
  [ "$left" = 0 ] && { log "PN_DONE bad:$bad"; exit 0; }
  [ "$(date +%s)" -ge "$end" ] && { log "PN_GAVE_UP left $left"; exit 0; }
  sleep "$INTERVAL"
done
