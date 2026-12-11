PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
env -i PATH=/usr/bin:/bin $PY -I -B - <<'EOF'
import json
W = '/home/thsxw/cl131/cl449_blindfit/evidence_v5r2/fixtures/'
s = json.load(open(W + 'OBS_SUMMARY.json'))
print('all_pass', s['all_pass'], 'set_complete', s['expected_fixture_set_complete'], 'equal_len', s['equal_handoff_lengths'],
      'classes', s.get('outcome_classes'))
for k, v in sorted(s['fixtures'].items()):
    bad = [x for x, y in v.items() if not y and not x.startswith('_')]
    print(k, 'ALL' if v['all'] else 'FAIL', bad, v.get('_bad', ''))
for k in [k for k, v in s['fixtures'].items() if not v['all']]:
    o = json.load(open(W + 'OBS_%s.json' % k))
    print('==', k, 'receipt:', (o.get('receipt') or '')[:400])
    print('   tL', o.get('tL'), 'mtime', o.get('receipt_mtime'), 'first', o.get('first'), 'fd roles', list((o.get('fd') or {}).keys()))
print('crash after:', json.dumps(s['crash_log'].get('after'))[:600])
EOF
