PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
env -i PATH=/usr/bin:/bin $PY -I -B - <<'EOF'
import json, calendar, time
W = '/home/thsxw/cl131/cl449_blindfit/evidence_v5r2/fixtures/'
a = json.load(open(W + 'OBS_F14a_pause_before_commit.json')); b = json.load(open(W + 'OBS_F14b_during_commit_gap.json'))
ra = json.loads(a['receipt'])
slot = calendar.timegm(time.strptime(ra['receipt_utc'], '%Y-%m-%dT%H:%M:%SZ'))
print('F14a slot - tLa', slot - a['tL'], '| F14a receipt mtime - tLa', a['receipt_mtime'] - a['tL'],
      '| F14b launch - tLa', b['tL'] - a['tL'], '| F14b receipt', json.loads(b['receipt'])['status'])
s = json.load(open(W + 'OBS_SUMMARY.json'))['crash_log']
bef, aft = s['before']['var_crash'], s['after']['var_crash']
print('new /var/crash entries:', sorted(set(aft) - set(bef)) if isinstance(aft, list) else aft)
print('apport.log readable:', s['after']['apport_log_tail'][:40])
EOF
