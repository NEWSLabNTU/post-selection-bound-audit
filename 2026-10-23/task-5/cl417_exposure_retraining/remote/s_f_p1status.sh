date -Iseconds
W=/mnt/disk1/thsxw/cl417_exposure/p1/work2
ps -o pid,etime,stat,cmd -u thsxw | grep p1_index | grep -v grep
grep -c ^ROOT $W/p1.out; grep -E "^(SUMMARY|ARM|T1|RESULT|STOP)" $W/p1.out | cut -c1-1500; tail -c 1500 $W/p1.err
