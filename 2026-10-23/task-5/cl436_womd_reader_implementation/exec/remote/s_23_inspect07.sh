O=/home/thsxw/cl436_womd_reader/harness_07
ls $O/base/run $O/base/run/joint 2>&1 | head -30
for f in $O/base/run/STOP.json $O/base/run/run/STOP.json; do test -f $f && { echo "== $f"; cat $f; }; done
find $O/base/run -name 'STOP*.json' -exec sh -c 'echo "== $1"; cat "$1"' _ {} \;
grep -n "Traceback\|Error\|error" $O.out $O.err | head -30
tail -40 $O.err
