N=/mnt/disk1/thsxw/cl254_trainbias
for i in $(seq 1 52); do test -f $N/real/out/tables.done && break; test -f $N/real/run.rc && break; sleep 10; done
date -Iseconds; echo "run.rc: $(cat $N/real/run.rc 2>/dev/null)  tables.done: $(cat $N/real/out/tables.done 2>/dev/null)"
grep -c "received root" $N/real/run.stderr; tail -n 3 $N/real/run.stderr | cut -c1-400
tail -n 2 $N/real/gpu_during.log
