O=/home/thsxw/cl436_womd_reader/harness_14
date -Ins; ls $O 2>/dev/null | tr '\n' ' '; echo; cat $O.rc 2>/dev/null; tail -c 1500 $O.err 2>/dev/null
for d in $O/*/run; do test -f $d/run/STOP.json && echo "$(basename $(dirname $d)) $(tr -d '\n' < $d/run/STOP.json)"; done
cat /proc/pressure/io | head -1
