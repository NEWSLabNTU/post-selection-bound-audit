set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/cl1237_diag03
date -Is
wc -l inventory.txt
grep INVENTORY_OK inventory.txt || :
tail -9 console.txt
if test -f EXIT.txt;then cat EXIT.txt;else tmux has-session -t '=cl1237_diag03' && echo ACTIVE;fi
