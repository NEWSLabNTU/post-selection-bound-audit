O=/home/thsxw/cl436_womd_reader/harness_19
date -Ins; ls $O 2>/dev/null | tr '\n' ' '; echo; tail -c 1500 $O.err 2>/dev/null; echo; tail -c 600 $O.out 2>/dev/null; cat $O.rc 2>/dev/null
for d in $O/*/run; do test -f $d/run/STOP.json && echo "$(basename $(dirname $d)) $(tr -d '\n' < $d/run/STOP.json)"; done
