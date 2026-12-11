O=/home/thsxw/cl436_womd_reader/devrun___TAG__/run_base
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $O && find . -type f | sort | head -40; du -sh .
$PY -B - <<'PYEOF'
import json
g = json.load(open('seed/20261006/SEED_AGGREGATES.json'))
print('keys', sorted(g))
a = g.get('arms', {})
print('arms desc', {k: (v['A95'] is not None, v['undefined_draws']) for k, v in a.get('descriptive', {}).items()})
print('arms acted', a.get('acted_counts'), 'repl', a.get('replaceable'), 'donor_empty', a.get('donor_empty_pool'))
print('per_fold arms', sorted(a.get('per_fold', {})))
i = g.get('item12', {})
print('12a', {k: (v['point'] is not None, v['A95'] is not None, v['empty_pool']) for k, v in i.get('12a', {}).items()})
print('bias', {k: (v if not isinstance(v, dict) else sorted(v)) for k, v in i.get('bias_direction', {}).items()})
print('status', json.load(open('seed/20261006/INPUT_STATUS.json'))['seconds'])
PYEOF
