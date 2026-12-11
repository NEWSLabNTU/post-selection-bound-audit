W=/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work/artifacts
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -I -B - <<'PY'
import json
d=json.load(open('/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work/artifacts/STAND-IN_array_checks.json',encoding='utf-8'))['STAND-IN']
for it in d['checks']:
    if not it['ok']: print(it['id'], json.dumps(it['detail'])[:600])
v=json.load(open('/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work/artifacts/STAND-IN_verdict.json',encoding='utf-8'))['STAND-IN']
print(json.dumps(v['environment'])[:1500])
dn=json.load(open('/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work/artifacts/STAND-IN_denial.json',encoding='utf-8'))['STAND-IN']
print('denial', dn['all_confined'], dn['positive_control_detected'], {k:(v or {}).get('mounts') for k,v in dn['views'].items()})
PY
