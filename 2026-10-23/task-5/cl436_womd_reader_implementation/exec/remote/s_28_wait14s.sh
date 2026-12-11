O=/home/thsxw/cl436_womd_reader/harness_14
for i in $(seq 1 27); do [ -f $O.rc ] && break; sleep 10; done
date -Ins; echo "HRC14=$(cat $O.rc 2>/dev/null)"; tail -c 800 $O.out; echo; tail -c 1500 $O.err; ls $O | tr '\n' ' '
