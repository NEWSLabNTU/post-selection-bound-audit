# CL447: open the second lane (control file in our own runtime dir)
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
echo 2 > $S/runtime/LANES; cat $S/runtime/LANES; date -Iseconds; grep MemAvailable /proc/meminfo; uptime
python3 -c "
import json; r=json.load(open('$S/runtime/train-s02-batch-0001/attempt-2/BATCH_RECEIPT.json')); v=r['verify']; print(json.dumps(v.get('sample_comparison'))); print(json.dumps(v.get('reference_wf_shapes'))); print(json.dumps(r['xcheck']['records']['shape_differences']))"
