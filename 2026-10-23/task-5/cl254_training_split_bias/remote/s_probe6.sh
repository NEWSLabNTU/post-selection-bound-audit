date -Iseconds
python3 - <<'PY'
import json
a = json.load(open('/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/job_payload.json'))['roots']
b = json.load(open('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/job/job_payload.json'))['roots']
keys = ('root_id', 'artifact_sha256', 'h_count')
print('seed2 roots', len(a), 'seed3 roots', len(b))
print('root_id/artifact_sha256/h_count identical item by item (seed 2 vs seed 3):', [tuple(x[k] for k in keys) for x in a] == [tuple(x[k] for k in keys) for x in b])
print('h5_dir identical:', [x['h5_dir'] for x in a] == [x['h5_dir'] for x in b])
print('sum h_count', sum(x['h_count'] for x in a))
PY
ls -la --time-style=full-iso /mnt/evo/thsxw/unitraj_av2_v1/data
ls -la --time-style=full-iso /mnt/evo/thsxw/womd_train | head -12
ls /home/thsxw/cl131 | head -80
ls -d /home/thsxw/cl2* /home/thsxw/cl1* 2>/dev/null | head -40
