set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1
test -f cl1237_diag03/EXIT.txt
for d in cl1237_diag02 cl1237_diag03; do
 echo SOURCE "$d"
 (
 cd "$d"
 sha256sum files.sha256 inventory.txt console.txt EXIT.txt
 cat files.sha256
 cat EXIT.txt
 grep '^MECH37 ' console.txt
 grep '^SEED_END' console.txt || :
 )
done
date -Is
