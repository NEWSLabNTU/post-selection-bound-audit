O=/home/thsxw/cl436_womd_reader/rehearsal_20a
for i in $(seq 1 27); do [ -f $O.rc ] && break; sleep 10; done
echo "RRC=$(cat $O.rc 2>/dev/null)"; tail -c 2500 $O.out; echo; tail -c 2500 $O.err | grep -v Deprecation
