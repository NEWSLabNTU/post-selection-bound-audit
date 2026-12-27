set -eu
cd /home/thsxw/cl1254_mtr139
grep -q ' 0$' EXIT.txt
sha256sum -c outputs.sha256 --quiet
for s in 07 08; do
 echo FILE:$s.changes
 cat $s.changes
 echo FILE:$s.checked
 cat $s.checked
done
echo FINISHED
