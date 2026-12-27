set -eu
date -Is
cd /home/thsxw/cl1244_mtr_pair_v1
tail -n 9 run.log
if [ -f EXIT.txt ]; then cat EXIT.txt; fi
