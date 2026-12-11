date -Iseconds
echo "--- data dir"
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data | head -60
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder 2>&1 | head -30
echo "--- any train-s02-batch dirs (depth-limited)"
for r in /mnt/evo/thsxw /mnt/disk1/thsxw /home/thsxw/unitraj_formal /mnt/wd/thsxw /mnt/data/thsxw; do test -d $r && nice -n 19 find $r -maxdepth 6 -name 'train-s02-batch-0001*' 2>/dev/null | head -20; done
df -h | grep -v -E 'tmpfs|loop|udev' | head -20
echo "--- seed 2 payload roots h5_dir existence"
python3 - <<'PY'
import json, os
for p in ('/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/job_payload.json', '/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/job/job_payload.json'):
    d = json.load(open(p))
    print(p, 'roots', len(d['roots']), 'samples', d.get('samples'))
    for r in d['roots']:
        print(' ', r['root_id'], r['h_count'], r['artifact_sha256'][:12], r['h5_dir'], os.path.isdir(r['h5_dir']), r.get('train_data_path'))
    print(' deploy_dir', d.get('deploy_dir'), 'write_domain', d.get('write_domain'))
PY
echo "--- seed-1 payload search (names with 20261006 / CL123 / s20261006)"
nice -n 19 find /home/thsxw -maxdepth 7 \( -name '*job_payload*' -o -name '*s20261006*' \) -not -path '*/womd_training/*' 2>/dev/null | head -40
ls /home/thsxw/cl131/formal_s20261006/code /home/thsxw/cl131/formal_s20261006/work /home/thsxw/cl131/formal_s20261006/ckpt 2>/dev/null | head -60
echo "--- runtime dirs"
ls /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007 | head -30
ls /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007 | head -40
ls -la /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/data 2>/dev/null | head -30
