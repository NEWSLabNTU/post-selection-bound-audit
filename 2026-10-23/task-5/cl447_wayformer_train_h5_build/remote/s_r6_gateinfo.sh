# CL447 read-only: gate product SHAs, native.log, supervisor receipt timing
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
G=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/gate-train-s02-batch-0001-wayformer-sample-a2
sha256sum $G/0.h5 $G/file_list.pkl $G/provenance.jsonl $G/gate_report.json $G/checker.stdout.json
stat -c '%n %y' $G/*
echo "=== native.log"; cat $G/native.log | cut -c1-300
echo "=== checker.stderr"; cat $G/checker.stderr
echo "=== receipt"; python3 -c "
import json; r=json.load(open('$G/supervisor_receipt.json')); print({k:r[k] for k in r if k not in ('landlock',)})" | cut -c1-2500
