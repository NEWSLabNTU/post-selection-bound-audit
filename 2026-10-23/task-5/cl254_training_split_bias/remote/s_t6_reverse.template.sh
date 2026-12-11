date -Iseconds
N=/mnt/disk1/thsxw/cl254_trainbias; O=$N/real/out
test -f $O/tables.done || { echo "STOP: no tables.done"; exit 3; }
test -e $O/DEV_TABLE_IN.json && { echo "STOP: DEV_TABLE_IN exists"; exit 3; }
test -f $N/real/run.rc && { echo "STOP: run already ended rc $(cat $N/real/run.rc)"; exit 3; }
base64 -d <<'B64EOF' | gunzip > $O/DEV_TABLE_IN.json
__DVB64__
B64EOF
got=$(sha256sum $O/DEV_TABLE_IN.json | cut -c1-64); [ "$got" = "__DVSHA__" ] || { echo "STOP: dev table SHA"; exit 4; }
echo "$got" > $O/DEV_TABLE_IN.ready
for i in $(seq 1 30); do test -f $N/real/run.rc && break; sleep 5; done
date -Iseconds; echo "run.rc $(cat $N/real/run.rc 2>/dev/null)  done $(cat $N/real/done 2>/dev/null)"
grep -v -E "UserWarning|TransformerEncoder" $N/real/run.stderr | tail -n 4 | cut -c1-300
grep -E "Elapsed|Maximum resident" $N/real/run.time
ls -la $O; sha256sum $O/*
echo "=== B64 REVERSE"; gzip -n -c $O/REVERSE.json | base64 -w0; echo
echo "=== END"
cat $N/real/gpu_wait.log; cat $N/real/gpu_during.log
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
du -sh $N
