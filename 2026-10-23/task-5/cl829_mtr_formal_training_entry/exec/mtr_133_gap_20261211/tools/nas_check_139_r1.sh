set -u
# On 139, called by 133 (noise_pull_133_r1.sh) after it has written one seed-07 noise segment to the NAS: reads every file
# of the copy through 139's standing read-only NAS mount (not the writer's mount or cache) and compares with LOCAL_LIST.tsv.
#   nas_check_139_r1.sh seg SEG     SEG.copying on the NAS: same file set, same SHA-256 -> NAS_CHECK_OK, writes SEG.pairs
#   nas_check_139_r1.sh pairs       all four SEG.pairs and the renamed folders present -> PAIR_LIST.tsv (kind, local path,
#                                   size, local sha256, NAS path, NAS sha256), covering LOCAL_LIST.tsv exactly
# Exit 0 only on OK. Writes only in W; deletes nothing. The core is the check() of nas_put_139_r1.sh (a7147235), which
# expected a writable mount on 139 and is not used. NC_* variables are for the rehearsal.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
W=${NC_W:-$N/nas_transfer_20261212}; SRC=${NC_SRC:-$N/noise}
RO=${NC_RO:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments}
LSHA=${NC_LSHA:-02a247dbd353cada30f980a055d7fbcdd1313b9595fac2d0b3a8a61068b4ea73}; T=${NC_SLEEP:-15}
SEGS="seg_0000_0750 seg_0750_1500 seg_1500_2250 seg_2250_3000"
umask 077; cd "$W" || exit 3
[ "$(sha256sum < LOCAL_LIST.tsv | cut -d' ' -f1)" = "$LSHA" ] || { echo "NAS_CHECK_BAD local list digest"; exit 3; }
case "${1:-}" in
seg)
  s=$2; case " $SEGS " in *" $s "*) ;; *) echo "NAS_CHECK_BAD unknown segment"; exit 3;; esac
  c=$RO/$s.copying
  awk -F'\t' -v p="$SRC/$s/" 'index($2,p)==1 {printf "%s  %s\n", $4, substr($2,length(p)+1)}' LOCAL_LIST.tsv | LC_ALL=C sort -k2 > "$s.want"
  w=$(wc -l < "$s.want"); n=0
  for t in 1 2 3 4 5 6; do n=$(find "$c" -type f 2>/dev/null | wc -l); [ "$n" = "$w" ] && break; sleep "$T"; done
  [ "$n" = "$w" ] && [ "$w" -gt 0 ] || { echo "NAS_CHECK_BAD $s files on the NAS $n, listed $w"; exit 4; }
  (cd "$c" && find . -type f -printf '%P\n' | LC_ALL=C sort | xargs -d '\n' -P 3 -n 20 nice -n 10 sha256sum) | LC_ALL=C sort -k2 > "$s.nas_sums"
  cmp -s "$s.want" "$s.nas_sums" || { echo "NAS_CHECK_BAD $s digests differ"; diff "$s.want" "$s.nas_sums" | head -n 5; exit 4; }
  awk -F'\t' -v OFS='\t' -v p="$SRC/$s/" -v q="$RO/$s/" -v sf="$s.nas_sums" 'BEGIN {while ((getline l < sf) > 0) h[substr(l,67)]=substr(l,1,64)}
    index($2,p)==1 {r=substr($2,length(p)+1); print $1,$2,$3,$4,q r,h[r]}' LOCAL_LIST.tsv > "$s.pairs"
  echo "NAS_CHECK_OK $s files $(wc -l < "$s.pairs") $(date -Iseconds)" ;;
pairs)
  for s in $SEGS; do
    [ -s "$s.pairs" ] || { echo "NAS_CHECK_BAD $s not checked"; exit 4; }
    for t in 1 2 3 4 5 6; do [ -d "$RO/$s" ] && break; sleep "$T"; done
    [ "$(find "$RO/$s" -type f 2>/dev/null | wc -l)" = "$(wc -l < "$s.pairs")" ] || { echo "NAS_CHECK_BAD $s not in its final place"; exit 4; }
  done
  for s in $SEGS; do cat "$s.pairs"; done > PAIR_LIST.tsv.tmp
  [ "$(cut -f1-4 PAIR_LIST.tsv.tmp | sha256sum | cut -d' ' -f1)" = "$LSHA" ] || { echo "NAS_CHECK_BAD pair list does not cover the local list"; exit 4; }
  awk -F'\t' 'NF!=6 || $4!=$6 || length($6)!=64 {b=1} END {exit b}' PAIR_LIST.tsv.tmp || { echo "NAS_CHECK_BAD unequal row"; exit 4; }
  mv PAIR_LIST.tsv.tmp PAIR_LIST.tsv
  echo "NAS_CHECK_PAIRS_OK rows $(wc -l < PAIR_LIST.tsv) sha256 $(sha256sum < PAIR_LIST.tsv | cut -d' ' -f1) $(date -Iseconds)" ;;
*) echo "usage: seg SEG | pairs"; exit 2 ;;
esac
