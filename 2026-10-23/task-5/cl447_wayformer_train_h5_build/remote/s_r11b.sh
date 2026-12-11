# CL447 read-only: 0006 xcheck supervisor receipt
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0006/attempt-1
cat $S/shell_xcheck.stderr | tail -5
python3 -c "
import json; r=json.load(open('$S/xcheck/supervisor_receipt_xcheck.json'))
print({k:r.get(k) for k in ('status','stop_reason','worker_exit','started_unix_ns','worker_end_unix_ns','finished_unix_ns')})
print((r.get('worker_end_unix_ns') or 0)/1e9-(r.get('worker_start_unix_ns') or 0)/1e9, 's worker')
print(json.dumps(r.get('worker_stdout'))[:800]); print(json.dumps(r.get('worker_stderr'))[:1500]); print(r.get('cgroup_final'))"
python3 -c "
import json; b=json.load(open('$S/BATCH_RECEIPT.json'))
for s in b['steps']: print(s['step'], s.get('returncode',''), s.get('seconds',''), s.get('ok',''), s.get('status',''), str(s.get('killed_by_parent',''))[:60])
print(json.dumps(b['writer']['checker'])[:500]); print(json.dumps(b.get('verification',{}).get('difference_report',{}).get('counts')))"
