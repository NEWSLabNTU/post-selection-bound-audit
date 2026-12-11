PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
env -i PATH=/usr/bin:/bin $PY -I -B - <<'EOF'
import glob, json, os
for p in sorted(glob.glob('/home/thsxw/cl131/cl449_blindfit/evidence_v2/fixtures/OBS_F*.json')):
    o = json.load(open(p))
    v = o['verdict']
    print('==', os.path.basename(p), 'ALL' if v['all'] else 'FAIL', [k for k, x in v.items() if not x])
    print('  stdout=%r stderr=%r dt=%s first=%s' % (o['wrapper_stdout'], o['wrapper_stderr'], o['receipt_mtime_minus_launch_s'], o['first_seen_s']))
    print('  fds', json.dumps(o['fd_targets']))
    print('  receipt', o['receipt_bytes'])
    for s in o['snapshots'][:6]:
        print('  snap', s)
EOF
date -Iseconds
