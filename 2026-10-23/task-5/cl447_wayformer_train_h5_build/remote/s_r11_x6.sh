# CL447 read-only: batch 0006 xcheck result and receipt summary
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
ls $S/runtime/train-s02-batch-0006/attempt-1/ $S/runtime/train-s02-batch-0006/attempt-1/xcheck
python3 - <<PYEOF
import json
x=json.load(open('$S/runtime/train-s02-batch-0006/attempt-1/xcheck/xcheck.json'))
print('ok', x['ok']); print('keys', json.dumps(x['keys'])[:600]); print('prov', json.dumps(x['provenance'])[:800])
r=x['records']; print('value_differ', r['value_differ_keys'], 'non_model_shape', r['non_model_shape_keys'])
print('per_key', json.dumps(r['per_key'])); print('first diffs', json.dumps(r['first_value_differences'])[:1500])
print('autobot_root', x['autobot_root'], x['autobot_file_list_sha256'])
b=json.load(open('$S/runtime/train-s02-batch-0006/attempt-1/BATCH_RECEIPT.json'))
print({k:b.get(k) for k in ('status','failure','verification_status','stop_class','seconds')})
w=b.get('writer') or {}; print('writer', json.dumps({k:w.get(k) for k in ('status','error','expected','checker')})[:900])
print('verif', json.dumps(b.get('verification',{}).get('difference_report'))[:700])
PYEOF
