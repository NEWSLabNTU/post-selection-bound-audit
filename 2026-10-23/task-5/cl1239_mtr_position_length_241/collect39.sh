set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/cl1239_position01
date -Is
if test -f EXIT.txt; then
 sha256sum files.sha256 inventory.txt console.txt EXIT.txt
 cat files.sha256 EXIT.txt
 grep '^MECH39 ' console.txt || :
 grep '^SEED_END' console.txt || :
 tail -6 console.txt
else
 tail -3 console.txt
 tmux has-session -t '=cl1239_position01' && echo ACTIVE
fi
