nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118, read only: where the time of each run went, from timing.jsonl (seconds only, no predictions).
cd /home/thsxw/cl1147_118_abd/runs || exit 1; nproc
nice -n 10 python3 -I -S - <<'PY'
import json, os
for d in sorted(os.listdir('.')):
    p = d + '/timing.jsonl'
    if not os.path.isfile(p): continue
    arm, setup, f, t = {}, 0.0, {}, []
    for x in map(json.loads, open(p)):
        if x['arm'] == 'window_setup': setup += x['setup']; t.append(x['time'])
        else: arm[x['arm']] = arm.get(x['arm'], 0) + x['wall']; f[x['arm']] = f.get(x['arm'], 0) + x['forwards']
    print('TIMING', d, 'windows', len(t), 'first_to_last_window_s', round(t[-1] - t[0], 1), 'setup_s', round(setup, 1), 'arm_wall_s', {k: round(v, 1) for k, v in arm.items()}, 'forwards', f)
PY
grep -E "RUN_START" ../job.log | cut -c1-260
