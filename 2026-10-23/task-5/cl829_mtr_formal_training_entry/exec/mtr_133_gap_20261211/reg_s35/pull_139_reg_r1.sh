set -u
# On 133, inside tmux (CL1017-35): brings to the NAS the verified segments that 139 computes and pull_139_curves_r1.sh does not
# know: the registered-arithmetic noise (reg_0p1m, reg_n2_0p01m) and the curve segments of windows 3000-5858 moved from 133.
# PULL_TABLE (pkg/PULL_139.txt) has one line per segment: folder on 139 relative to B139, folder on the NAS relative to NAS.
# One listing connection per look, every INTERVAL s; a segment is copied when its SEG_VERIFIED.json exists on 139: to
# <seg>.copying, sha256sum -c against its SHA256SUMS.txt, file count, rename. Deletes nothing anywhere.
H=$(cd "$(dirname "$0")" && pwd); TB=${PN_TABLE:-$H/PULL_139.txt}
B139=${PN_B139:-/mnt/wd/thsxw}; NAS=${PN_NAS:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205}
KH=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139; INTERVAL=${PN_INTERVAL:-1800}; LIMIT_S=${PN_LIMIT_S:-1209600}
umask 077
log() { echo "$(date -Iseconds) $*"; }
r139() { ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes \
  -o UserKnownHostsFile="$KH" -o ServerAliveInterval=15 -o ServerAliveCountMax=8 -c aes128-gcm@openssh.com thsxw@10.4.42.139 "$@"; }
[ -n "${PN_STUBS:-}" ] && . "$PN_STUBS"
end=$(( $(date +%s) + LIMIT_S )); bad=" "; log "PR_START pid $$ segments $(grep -c . "$TB")"
while :; do
  left=0; have=$(r139 "cd $B139 && ls -d thsxw_mtr_womd0[678]_139_curves_20261212/*/seg_*/SEG_VERIFIED.json 2>/dev/null")
  while read -r -u 4 F N; do
    [ -n "$F" ] || continue
    S=$B139/$F; T=$NAS/$N
    [ -d "$T" ] && continue
    case "$bad" in *" $N "*) continue;; esac
    left=$((left+1))
    printf '%s\n' "$have" | grep -qx "$F/SEG_VERIFIED.json" || continue
    mkdir -p "$(dirname "$T")"
    [ -e "$T.copying" ] && { log "PR_BAD $N an earlier .copying exists: report"; bad="$bad$N "; continue; }
    log "PR_COPY $N"; mkdir "$T.copying"
    r139 "tar -C $S -cf - ." | tar -C "$T.copying" --no-same-owner --no-same-permissions -xf -; rc="${PIPESTATUS[*]}"
    nl=$(wc -l < "$T.copying/SHA256SUMS.txt" 2>/dev/null || echo 0)
    nf=$(find "$T.copying" -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json | wc -l)
    if [ "$rc" = "0 0" ] && [ "$nl" -gt 0 ] && [ "$nl" = "$nf" ] && (cd "$T.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt) && mv "$T.copying" "$T"; then
      log "PR_PLACED $N files $nf"; left=$((left-1))
    else log "PR_BAD $N rc $rc listed $nl copied $nf: report"; bad="$bad$N "; fi
  done 4< "$TB"
  [ "$left" = 0 ] && { log "PR_DONE bad:$bad"; exit 0; }
  [ "$(date +%s)" -ge "$end" ] && { log "PR_GAVE_UP left $left"; exit 0; }
  sleep "$INTERVAL"
done
