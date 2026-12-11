O=/home/thsxw/cl436_womd_reader/harness___TAG__
for i in $(seq 1 54); do [ -f $O.rc ] && break; sleep 10; done
date -Ins; uptime | sed 's/.*load/load/'
echo "HRC=$(cat $O.rc 2>/dev/null)"
tail -c 1500 $O.out; echo; tail -c 2500 $O.err
ls $O 2>/dev/null | head -20
