W=/home/thsxw/cl131/cl1005_multiobj/womd
cd $W || exit 1
date -Is
ls -la $W
echo "== batch logs"
for f in $(find $W -maxdepth 2 -iname '*batch*' -type f | head); do echo "--- $f"; head -c 4000 $f; done
echo "== free json"
python3 -c 'print(1)' >/dev/null
head -c 6000 free_v4/FREE.json
