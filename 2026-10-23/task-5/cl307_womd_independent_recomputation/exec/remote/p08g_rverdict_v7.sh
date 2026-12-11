W=/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v7
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -I -B - <<'PY'
import json, glob, os
A='/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v7/artifacts/'
d=json.load(open(A+'STAND-IN_array_checks.json',encoding='utf-8'))['STAND-IN']
print('counts', d['counts'])
for it in d['checks']:
    if not it['ok']: print('NOTOK', it['id'], it.get('expected_rejection'), json.dumps(it['detail'],ensure_ascii=False)[:300])
v=json.load(open(A+'STAND-IN_verdict.json',encoding='utf-8'))['STAND-IN']
print('decision', v['decision']); print('first_failure', v['first_failure'])
for k,x in v['faults'].items(): print(k, json.dumps(x.get('detected'),ensure_ascii=False)[:300], len(x.get('confirmations') or []))
print('fixtures', [(i['id'], i['ok']) for i in (v['fixtures'] or {}).get('items', [])])
print('branches', (v['fixtures'] or {}).get('branches'))
r=json.load(open(A+'STAND-IN_resources.json',encoding='utf-8'))['STAND-IN']
print('resources', {k: r[k] for k in ('wall_s','active_s','waited_s','peak_memory_bytes','stop_reason')})
print('closures', v.get('environment'))
e=json.load(open(A+'STAND-IN_estimate.json',encoding='utf-8'))['STAND-IN']
print('estimate', {k: e[k] for k in ('projected_active_s','within_limits','timing_wall_s')})
for f in sorted(glob.glob('/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v7/**/STAND-IN_coverage_*.json', recursive=True)): print('cov', f, os.path.getsize(f))
PY
