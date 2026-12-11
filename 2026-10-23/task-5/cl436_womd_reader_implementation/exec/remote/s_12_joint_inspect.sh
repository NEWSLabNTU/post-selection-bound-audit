O=/home/thsxw/cl436_womd_reader/devrun___TAG__/run_base
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $O && ls joint pair | head -40; du -sh joint pair seed shared
$PY -B - <<'PYEOF'
import json, csv
r = json.load(open('joint/READINGS.json'))
print('keys', sorted(r))
print('thresholds', {k: r['thresholds'][k] for k in ('delta_W_mm', 'm_mm', 'm_mm_reference_seed')})
print('census', r['census'])
print('endpoints', {k: (v.get('state'), v.get('AF_state'), v.get('A95') is not None) for k, v in r['endpoints'].items()})
print('W identity', r.get('W1_eq_W2_plus_W4'))
print('search', r['search']); print('retest', {k: v for k, v in r['retest'].items() if k != 'sentences'}, len(r['retest'].get('sentences', [])))
print('desc', {k: (v.get('reading_category'), v.get('level_flag')) for k, v in r.get('descriptive', {}).items()})
print('12a', {k: v['pooled_mean_of_ratios'] is not None for k, v in r['12a'].items()})
print('bias', r['bias_direction'].get('reading'))
print('disclosures', [d['id'] for d in r['disclosures']])
print('item11', {k: (v.get('partial') is not None, v.get('stratified') is not None, v.get('undersized')) for k, v in (r.get('item11') or {}).items()})
fc = list(csv.reader(open('joint/FORECASTS.csv')))
for row in fc[1:]: print('FC', row[1], row[4], row[5][:60])
ig = json.load(open('joint/INTEGRITY.json')); print('integrity stops', ig['integrity_stop'], 'prefix', ig['prefix_check'])
PYEOF
