N=/mnt/disk1/thsxw/cl254_trainbias
for i in $(seq 1 50); do test -f $N/pack/pathcheck.rc && break; sleep 10; done
date -Iseconds; echo "pathcheck.rc: $(cat $N/pack/pathcheck.rc 2>/dev/null)"
cat $N/pack/gpu_wait.log; tail -n 30 $N/pack/pathcheck.stderr | cut -c1-900
cat $N/pack/gpu_after.txt 2>/dev/null; grep -E "Elapsed|Maximum resident" $N/pack/pathcheck.time 2>/dev/null
test -f $N/pack/out/PATHCHECK.json && { sha256sum $N/pack/out/PATHCHECK.json; echo "=== B64 PATHCHECK"; gzip -n -c $N/pack/out/PATHCHECK.json | base64 -w0; echo; }
echo "=== END"
echo "--- inventory"; tail -n 3 $N/inventory.stderr | cut -c1-260
