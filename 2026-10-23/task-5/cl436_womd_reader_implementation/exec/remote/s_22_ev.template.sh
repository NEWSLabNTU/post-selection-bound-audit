O=/home/thsxw/cl436_womd_reader/harness___TAG__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -B - <<PYEOF
import json
e = json.load(open('$O/STANDIN_EVIDENCE.json'))
print('boundary', json.dumps({k: (v if not isinstance(v, dict) or 'counters' not in v else {'refused': v['refused'], 'counters': v['counters']}) for k, v in e['boundary'].items() if k != 'entry_real_without_release'}, default=str)[:900])
print('entry_real rc', e['boundary']['entry_real_without_release']['rc'])
for k, c in e['cohorts'].items():
    if k == 'base': continue
    print(k, 'stop', c.get('stop'), 'states', c.get('statuses'), 'joint_rc', (c['result'].get('joint') or {}).get('rc'))
    if 'readings' in c: print('   readings', json.dumps(c['readings'], ensure_ascii=False)[:500])
for k, v in e['classes'].items():
    bad = [kk for kk, vv in v['checks'].items() if not vv]
    print('CLASS', k, len(v['checks']), 'failed', bad, v.get('counts'))
PYEOF
grep -E "Elapsed|Maximum resident" $O.time
