O=/home/thsxw/cl436_womd_reader/harness_09
for i in $(seq 1 60); do [ -f $O.rc ] && break; sleep 10; done
echo "HRC09=$(cat $O.rc 2>/dev/null)"; tail -c 1200 $O.out; echo; tail -c 1500 $O.err
