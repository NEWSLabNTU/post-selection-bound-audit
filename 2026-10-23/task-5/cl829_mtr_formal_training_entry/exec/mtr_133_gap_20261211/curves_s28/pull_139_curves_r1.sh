set -u
# On 133, inside tmux: brings the verified curve segments of 139 (windows 0-3000) to the NAS beside the segments of 133, with
# the key the owner set up on 2026-12-12 (133 -> 139); from pull_139_noise_segs_r1.sh. One listing connection per look, every
# INTERVAL s; a segment is copied when its SEG_VERIFIED.json exists on 139: to <seg>.copying, sha256sum -c against its
# SHA256SUMS.txt, file count, rename. Deletes nothing anywhere. Ends when all 36 are placed or after LIMIT_S.
B139=${PN_B139:-/mnt/wd/thsxw}; NAS=${PN_NAS:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205}
KH=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139; INTERVAL=${PN_INTERVAL:-1800}; LIMIT_S=${PN_LIMIT_S:-1209600}
umask 077
log() { echo "$(date -Iseconds) $*"; }
r139() { ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes \
  -o UserKnownHostsFile="$KH" -o ServerAliveInterval=15 -o ServerAliveCountMax=8 -c aes128-gcm@openssh.com thsxw@10.4.42.139 "$@"; }
[ -n "${PN_STUBS:-}" ] && . "$PN_STUBS"
end=$(( $(date +%s) + LIMIT_S )); bad=" "; log "PC_START pid $$"
while :; do
  left=0; have=$(r139 "cd $B139 && ls -d thsxw_mtr_womd0[678]_139_curves_20261212/amp*/seg_*/SEG_VERIFIED.json 2>/dev/null")
  for s in 07 06 08; do for a in amp1_0p3m amp2_1p0m amp3_3p0m; do for g in seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000; do
    P=$NAS/s${s}_noise_curves_20261212/$a; F=thsxw_mtr_womd${s}_139_curves_20261212/$a/$g; S=$B139/$F
    [ -d "$P/$g" ] && continue
    case "$bad" in *" $s/$a/$g "*) continue;; esac
    left=$((left+1))
    printf '%s\n' "$have" | grep -qx "$F/SEG_VERIFIED.json" || continue
    mkdir -p "$P"
    [ -e "$P/$g.copying" ] && { log "PC_BAD $s/$a/$g an earlier .copying exists: report"; bad="$bad$s/$a/$g "; continue; }
    log "PC_COPY $s/$a/$g"; mkdir "$P/$g.copying"
    r139 "tar -C $S -cf - ." | tar -C "$P/$g.copying" --no-same-owner --no-same-permissions -xf -; rc="${PIPESTATUS[*]}"
    nl=$(wc -l < "$P/$g.copying/SHA256SUMS.txt" 2>/dev/null || echo 0)
    nf=$(find "$P/$g.copying" -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json | wc -l)
    if [ "$rc" = "0 0" ] && [ "$nl" -gt 0 ] && [ "$nl" = "$nf" ] && (cd "$P/$g.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt) && mv "$P/$g.copying" "$P/$g"; then
      log "PC_PLACED $s/$a/$g files $nf"; left=$((left-1))
    else log "PC_BAD $s/$a/$g rc $rc listed $nl copied $nf: report"; bad="$bad$s/$a/$g "; fi
  done; done; done
  [ "$left" = 0 ] && { log "PC_DONE bad:$bad"; exit 0; }
  [ "$(date +%s)" -ge "$end" ] && { log "PC_GAVE_UP left $left"; exit 0; }
  sleep "$INTERVAL"
done
