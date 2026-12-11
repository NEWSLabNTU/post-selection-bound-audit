O=/home/thsxw/cl436_womd_reader/harness_14
echo "RC=$(cat $O.rc 2>/dev/null) done=$(cat $O.done 2>/dev/null)"; grep -E "Elapsed|Maximum resident" $O.time 2>/dev/null
tail -c 1500 $O.out; echo; tail -c 2500 $O.err
ls $O | tr '\n' ' '
