N=/mnt/disk1/thsxw/cl254_trainbias
for i in $(seq 1 52); do test -f $N/real/out/tables.done && break; test -f $N/real/run.rc && break; sleep 10; done
date -Iseconds; echo "run.rc: $(cat $N/real/run.rc 2>/dev/null)  tables.done: $(cat $N/real/out/tables.done 2>/dev/null)"
grep -c "received root" $N/real/run.stderr; grep -v UserWarning $N/real/run.stderr | tail -n 4 | cut -c1-400
tail -n 3 $N/real/gpu_during.log
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
test -f $N/real/out/tables.done || exit 0
ls -la $N/real/out; sha256sum $N/real/out/TR_TABLES.json $N/real/out/SUMMARY_TRAIN.json $N/real/out/TR_RECORD_SCALARS.csv
echo "=== B64 TR_TABLES"; gzip -n -c $N/real/out/TR_TABLES.json | base64 -w0; echo
echo "=== B64 SUMMARY_TRAIN"; gzip -n -c $N/real/out/SUMMARY_TRAIN.json | base64 -w0; echo
echo "=== END"
