nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
# CL308 w1r5: read-only review of GATE_R_20261007 (passed, numbers, investigation, T1D) and of the cards / other jobs.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
tail -n 4 "$S/stages.log"; cat "$S/r_20261007.rc"; ls "$S" | grep -E "STOP|YIELD"
sha256sum $W/gates/GATE_R_20261007.json
$P -I - <<'PY'
import json
d = json.load(open('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_R_20261007.json'))
skip = ('per_window_max', 'fail_samples', 'call_chain', 'bindings', 'runtime', 'adapter_env', 'investigation', 'T1D')
for k in sorted(d):
    if k not in skip:
        print(k, json.dumps(d[k], default=str)[:400])
print('T1D', json.dumps(d.get('T1D'), default=str)[:1200])
inv = d.get('investigation')
print('investigation', json.dumps(inv, default=str)[:2500])
print('fail_samples', json.dumps(d.get('fail_samples'), default=str)[:800])
print('adapter_env', json.dumps(d.get('adapter_env'), default=str)[:600])
PY
grep -E "R 20261007" $W/logs/r_20261007.log | tail -n 3 | cut -c1-200
tail -n 2 "$S/H5GUARD.jsonl" | cut -c1-250
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
ps -o pid,user,etimes,args -e --no-headers | grep -E "train_entry|cl417|womd_training" | grep -v grep | cut -c1-200 || echo "no training / CL417 process"
cat /proc/loadavg; nproc
echo === end
