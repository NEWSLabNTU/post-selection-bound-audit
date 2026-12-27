set -eu
# On 139: runs the installed delete program on the owner-approved list. argument: check | delete
W=/var/tmp/thsxw_mtr_womd07_139_noise_20261212/nas_transfer_20261212; N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212; cd "$W"
L=116b95eb836f663f346adf62f8aea67164d8990ff8a1f10ccd0a120ee0377b20
[ "$(sha256sum < delete_listed_139_r1.py | cut -c1-64)" = 8bcb0bb1e547251e2f5f9dd740c136b88b4f03fba9ff8d07d8aa6f75624329b1 ]
date -Iseconds; O=$W/delete_20261212; mkdir -p "$O"; rc=0
nice -n 10 "$N/runtime/bin/python" -I -B delete_listed_139_r1.py PAIR_LIST.tsv $L "$O" "$1" | tee "$O/$1.log" || rc=$?
echo "RC ${PIPESTATUS[0]:-} $rc"; date -Iseconds
