# CL1020-34: the one claim table of 133 and 139, on 139's own disk. 139 runs this file directly, 133 through ssh.
# usage: bash claim_r1.sh TOKEN HOST all|n2 TABLE_SHA      (n2: only the N2 0.01 m rows)
# The whole call holds an exclusive lock and creates claims/<seed>__<set>__<segment> with noclobber, so a row has one owner.
# TOKEN is the host's n-th claim: asking again with the same token (an answer lost on the way) gives the same row, no second one.
# Prints one line: CLAIMED seed set segment | NONE_LEFT filter | CLAIM_BUSY | CLAIM_REFUSED. Nothing is deleted or taken over.
set -u; umask 077; cd "$(dirname "$0")" || exit 3
[ "$(sha256sum < SHARE_TABLE.txt | cut -d' ' -f1)" = "$4" ] || { echo "CLAIM_REFUSED the table digest differs"; exit 3; }
mkdir -p claims; exec 9>>claims.lock; flock -w 30 9 || { echo CLAIM_BUSY; exit 4; }
f=$(grep -l "^$1 " claims/* 2>/dev/null | head -n 1)
[ -n "$f" ] && { echo "CLAIMED $(basename "$f" | sed 's/__/ /g')"; exit 0; }
while read -r s a g; do
  [ "$3" = n2 ] && [ "$a" != reg_n2_0p01m ] && continue
  n=claims/${s}__${a}__${g}; [ -e "$n" ] && continue
  ( set -C; echo "$1 $2 $(date -Iseconds)" > "$n" ) 2>/dev/null && { echo "CLAIMED $s $a $g"; exit 0; }
done < SHARE_TABLE.txt
echo "NONE_LEFT $3"
