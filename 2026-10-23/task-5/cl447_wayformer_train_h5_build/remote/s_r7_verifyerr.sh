# CL447 read-only: VERIFY failure details for batch 0001 attempt 1
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
grep -h '"role": "VERIFY"' $S/runtime/driver-batch-*.stdout.log | cut -c1-1500 | tail -6
ls -la $S/h5/train-s02-batch-0001-wayformer-full/
cat $S/runtime/train-s02-batch-0001/attempt-1/shell_verify.stderr | tail -20
python3 -c "
import json; r=json.load(open('$S/h5/train-s02-batch-0001-wayformer-full/supervisor_receipt_verify.json')); print(json.dumps({k:r[k] for k in r if k in ('status','worker_exit','stop_reason','worker_stdout_tail','worker_stderr_tail','lines','tail')})[:3000]); print(list(r))"
