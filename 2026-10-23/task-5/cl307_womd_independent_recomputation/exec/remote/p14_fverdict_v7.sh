W=/home/thsxw/cl131/cl307_womd_recompute/work_v7
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -I -B - <<'PY'
import json, glob, os
A='/home/thsxw/cl131/cl307_womd_recompute/work_v7/artifacts/'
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
for f in sorted(glob.glob('/home/thsxw/cl131/cl307_womd_recompute/work_v7/**/STAND-IN_coverage_*.json', recursive=True)): print('cov', f, os.path.getsize(f))
PY
$PY -I -B - <<'PY'
import json
A='/home/thsxw/cl131/cl307_womd_recompute/work_v7/artifacts/'
v=json.load(open(A+'STAND-IN_verdict.json',encoding='utf-8'))['STAND-IN']
print('scope', v['scope_sentence']); print('sample', v['sample_sha256'], v['sample_cost'])
print('seal', v['reference_seal']); print('control', v['control_checks_whole_file']); print('observer_errors', v['observer_errors'])
print('hist', len(v['historical_byte_parity']))
r=json.load(open(A+'STAND-IN_resources.json',encoding='utf-8'))['STAND-IN']
for k in ('started','finished','wall_s','active_s','waited_s','peak_memory_bytes','peak_nonreclaimable_bytes','stop_reason','training','disk_end'): print(k, json.dumps(r.get(k))[:600])
print('phases', json.dumps({k:(x.get('start'),x.get('end'),x.get('rc')) for k,x in r['phases'].items()})[:2500])
d=json.load(open(A+'STAND-IN_array_checks.json',encoding='utf-8'))['STAND-IN']
import collections
c=collections.Counter()
for it in d['checks']:
    p=it['id'].split(':'); c[(it['phase'], it['ok'])]+=1
print(dict(c))
sm=json.load(open(A+'STAND-IN_sample.json',encoding='utf-8'))['STAND-IN']; print('cells', json.dumps({k:[x['R_all'],x['nonR_all'],len(x['R']),len(x['nonR'])] for k,x in sm['cells'].items()}))
pf=json.load(open(A+'STAND-IN_preflight.json',encoding='utf-8'))['STAND-IN']; print('preflight', json.dumps({k:pf[k] for k in ('memory.max','memory.swap.max','pids.max','swap_total_kB','affinity','nice','cl308','training')})[:900])
e=json.load(open(A+'STAND-IN_estimate.json',encoding='utf-8'))['STAND-IN']; print('estimate', json.dumps({k:e[k] for k in ('projected_active_s','projected_components_s','within_limits','timing_wall_s')}))
print('timing_payload', json.dumps(e['timing_payload'])[:800])
dn=json.load(open(A+'STAND-IN_denial.json',encoding='utf-8'))['STAND-IN']; print('denial', dn['all_confined'], dn['positive_control_detected'], {k:(x or {}).get('mounts') for k,x in dn['views'].items()})
red=json.load(open(A+'STAND-IN_reductions.json',encoding='utf-8'))['STAND-IN']; print('reductions', {k:red[k] for k in red if k not in ('summary_RUN_1','means_by_seed')})
PY
sha256sum $W/artifacts/* | cut -c1-200
