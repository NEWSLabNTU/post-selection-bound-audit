set -eu
date -Is
cd /home/thsxw/cl1244_mtr_pair_v1
test -f EXIT.txt
cat EXIT.txt
for s in 07 08;do cat results$s.sha256; echo OPEN$s; cat summary$s.tsv; echo CLOSE$s;done
