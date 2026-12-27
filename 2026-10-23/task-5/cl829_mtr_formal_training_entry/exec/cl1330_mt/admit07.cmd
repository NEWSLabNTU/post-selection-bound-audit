set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Is
a=MT_CL1330_07
r=MT139-CL1311-07-a01.CL1330
for f in "$a" "$a"/{receipt,errors,EXIT,authority.json,exception30,exception30/FILES.tsv} "$r" "$r"/{START,HOLD,SUPPLEMENT};do
if test -L "$f";then echo "$f link";exit 3;fi
if test -e "$f";then stat -c '%n %F %a %s %y' "$f";else echo "$f absent";fi
done
date -Is
