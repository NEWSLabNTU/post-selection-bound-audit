# 241, own folder: reserve_06.py beside claim_r1.sh on a copy of the claim table with the same lock; nothing of the real table (139) is touched.
set -u; umask 077; cd "$1" || exit 3; S=d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9; sed 's#grep -l "^$1 " claims/\*#&#' claim_r1.sh > /dev/null
[ "$(sha256sum < SHARE_TABLE.txt | cut -d' ' -f1)" = $S ] || exit 3
for k in $(seq 1 36); do bash claim_r1.sh 139-$k 139 all $S > /dev/null; done; echo "REH_CLAIMS $(ls claims | wc -l)"
( flock 9; sleep 3 ) 9>>claims.lock & sleep .3; t0=$(date +%s%N); /usr/bin/python3 -I -B reserve_06.py . $S take 8 4 > take.txt; echo "REH_TAKE rc $? waited_ms $(( ($(date +%s%N) - t0) / 1000000 ))"; cut -c1-420 take.txt; wait
for k in $(seq 37 60); do bash claim_r1.sh 139-$k 139 all $S & bash claim_r1.sh 133-$k 133 all $S & wait; done > race.txt; echo "REH_RACE lines $(wc -l < race.txt) claimed $(grep -c '^CLAIMED' race.txt) distinct $(grep '^CLAIMED' race.txt | sort -u | wc -l) none_left $(grep -c '^NONE_LEFT' race.txt) files $(ls claims | wc -l) of_241 $(cat claims/* | grep -c '^241-')"
r=$(grep -l '^241-8 ' claims/* | xargs basename); /usr/bin/python3 -I -B reserve_06.py . $S give_back "$r"; echo "REH_BACK rc $?"; bash claim_r1.sh 139-99 139 all $S; bash claim_r1.sh 139-99 139 all $S; bash claim_r1.sh 139-100 139 all $S; echo REH_END
