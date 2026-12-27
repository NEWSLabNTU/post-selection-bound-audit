set -u
# Copies the four seed-07 0.1 m noise segments of 139 (windows 0-3000) to the NAS and proves every file there against the
# local list (owner's instruction 2026-12-12). Needs a writable mount of the NAS segments folder at DST, made by the owner
# (the standing mount on 139 is read-only and stays so). Waits for that mount, then per segment: copy to <seg>.copying
# through DST; read every file back through the standing read-only mount RO (another sshfs, so not the writer's cache) and
# compare size and SHA-256 with LOCAL_LIST.tsv; only when all agree and nothing is missing or extra: rename to <seg>.
# When all four passed: W/PAIR_LIST.tsv (kind, local path, size, local sha256, NAS path, NAS sha256). Any difference ends
# it with NAS_PUT_FAILED and no pair list. Deletes nothing locally or on the NAS. NC_* variables are for the rehearsal.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments
W=${NC_W:-$N/nas_transfer_20261212}; SRC=${NC_SRC:-$N/noise}; DST=${NC_DST:-/home/thsxw/nas_s07_noise_rw}; RO=${NC_RO:-$NAS}
LSHA=${NC_LSHA:-02a247dbd353cada30f980a055d7fbcdd1313b9595fac2d0b3a8a61068b4ea73}
SOURCE='thsxw@140.112.28.100:/home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments'
SEGS="seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000"; LIMIT_S=${NC_LIMIT_S:-86400}
umask 077
log() { echo "$(date -Iseconds) $*"; }
cd "$W" || exit 3
[ "$(sha256sum < LOCAL_LIST.tsv | cut -d' ' -f1)" = "$LSHA" ] || { log "NAS_PUT_FAILED local list digest"; exit 0; }
if [ -z "${NC_NOMOUNT:-}" ]; then
  log "NAS_PUT_WAIT for a writable mount of the segments folder at $DST"
  end=$(( $(date +%s) + LIMIT_S ))
  until awk -v s="$SOURCE" -v d="$DST" '$1==s && $2==d && $3=="fuse.sshfs" && $4 ~ /^rw(,|$)/ {f=1} END {exit !f}' /proc/mounts; do
    [ "$(date +%s)" -ge "$end" ] && { log "NAS_PUT_GAVE_UP no writable mount within $LIMIT_S s"; exit 0; }; sleep 10; done
fi
[ "$(ls "$DST" | LC_ALL=C sort)" = "$(ls "$RO" | LC_ALL=C sort)" ] || { log "NAS_PUT_FAILED the two mounts do not show the same folder"; exit 0; }
for s in $SEGS; do [ ! -e "$DST/$s" ] && [ ! -e "$DST/$s.copying" ] || { log "NAS_PUT_FAILED $s already exists on the NAS"; exit 0; }; done
log "NAS_PUT_START"
check() { # every listed file of segment $1, read through RO; writes $1.nas_sums and $1.pairs
  s=$1; c=$RO/$s.copying
  awk -F'\t' -v p="$SRC/$s/" 'index($2,p)==1 {printf "%s  %s\n", $4, substr($2,length(p)+1)}' LOCAL_LIST.tsv | LC_ALL=C sort -k2 > "$s.want"
  for t in 1 2 3 4 5 6; do n=$(find "$c" -type f 2>/dev/null | wc -l); [ "$n" = "$(wc -l < "$s.want")" ] && break; sleep 15; done
  [ "$n" = "$(wc -l < "$s.want")" ] || { log "NAS_PUT_CHECK_BAD $s files on the NAS $n, listed $(wc -l < "$s.want")"; return 1; }
  (cd "$c" && find . -type f -printf '%P\n' | LC_ALL=C sort | xargs -d '\n' -P 3 -n 20 nice -n 10 sha256sum) | LC_ALL=C sort -k2 > "$s.nas_sums"
  if ! cmp -s "$s.want" "$s.nas_sums"; then log "NAS_PUT_CHECK_BAD $s"; diff "$s.want" "$s.nas_sums" | head -n 5; return 1; fi
  mv "$DST/$s.copying" "$DST/$s" || { log "NAS_PUT_CHECK_BAD $s rename"; return 1; }
  awk -F'\t' -v OFS='\t' -v p="$SRC/$s/" -v q="$RO/$s/" -v sf="$s.nas_sums" 'BEGIN {while ((getline l < sf) > 0) h[substr(l,67)]=substr(l,1,64)}
    index($2,p)==1 {r=substr($2,length(p)+1); print $1,$2,$3,$4,q r,h[r]}' LOCAL_LIST.tsv > "$s.pairs"
  log "NAS_PUT_VERIFIED $s files $(wc -l < "$s.pairs")"; return 0; }
pids=""
for s in $SEGS; do
  log "NAS_PUT_COPY $s"
  cp -r "$SRC/$s" "$DST/$s.copying" || { log "NAS_PUT_FAILED copy $s"; exit 0; }
  [ -n "${NC_TAMPER:-}" ] && . "$NC_TAMPER"
  log "NAS_PUT_COPIED $s"
  check "$s" & pids="$pids $!"
done
bad=0; for p in $pids; do wait "$p" || bad=1; done
[ "$bad" = 0 ] || { log "NAS_PUT_FAILED at least one segment did not verify: nothing may be deleted"; exit 0; }
for s in $SEGS; do cat "$s.pairs"; done > PAIR_LIST.tsv.tmp
[ "$(cut -f1-4 PAIR_LIST.tsv.tmp | sha256sum | cut -d' ' -f1)" = "$(sha256sum < LOCAL_LIST.tsv | cut -d' ' -f1)" ] || { log "NAS_PUT_FAILED pair list does not cover the local list"; exit 0; }
awk -F'\t' 'NF!=6 || $4!=$6 || length($6)!=64 {b=1} END {exit b}' PAIR_LIST.tsv.tmp || { log "NAS_PUT_FAILED pair list has an unequal row"; exit 0; }
mv PAIR_LIST.tsv.tmp PAIR_LIST.tsv
log "NAS_PUT_ALL_VERIFIED rows $(wc -l < PAIR_LIST.tsv) sha256 $(sha256sum < PAIR_LIST.tsv | cut -d' ' -f1)"
