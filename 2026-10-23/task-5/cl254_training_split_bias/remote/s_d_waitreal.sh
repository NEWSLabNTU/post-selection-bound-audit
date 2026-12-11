N=/home/thsxw/cl131/cl254_trainbias
for i in $(seq 1 52); do test -f $N/real/run.rc && break; sleep 10; done
date -Iseconds; echo "run.rc: $(cat $N/real/run.rc 2>/dev/null)  started: $(cat $N/real/started)  done: $(cat $N/real/done 2>/dev/null)"
tail -n 8 $N/real/run.stderr | cut -c1-900
test -f $N/real/run.rc || exit 0
grep -E "Elapsed|Maximum resident" $N/real/run.time
ls -la $N/real/out; sha256sum $N/real/out/*
for f in DEV_TABLE RUN_CHECKS SUMMARY_DEV; do echo "=== B64 $f"; gzip -n -c $N/real/out/$f.json | base64 -w0; echo; done
echo "=== END"
du -sh $N; df -h /home | tail -n 1
