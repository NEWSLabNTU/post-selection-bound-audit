# CL447 read-only: worker stdout/stderr of the failed VERIFY
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
python3 -c "
import json; r=json.load(open('/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full/supervisor_receipt_verify.json')); print(json.dumps(r['worker_stdout'])[:3000]); print(json.dumps(r['worker_stderr'])[:3000])"
