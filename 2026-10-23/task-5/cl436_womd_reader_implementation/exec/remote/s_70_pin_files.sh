nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader/tmp && nice -n 19 ionice -c2 -n7 $PY -I - <<'PYEOF'
import json, hashlib, os
W = '/home/thsxw/cl131/cl308_womd_noise_w1'
pin = json.load(open(W + '/work/gates/CODE_PIN.json', encoding='utf-8'))
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
print('pin keys', sorted(pin))
for f, d in sorted(pin['producer_files'].items()):
    p = os.path.join(W, 'code', f)
    print('producer', f, d[:12], 'code-file', h(p)[:12] if os.path.isfile(p) else 'absent', 'all_code', (pin.get('all_code_sha256') or {}).get(f, '-')[:12])
print('all_code only', sorted(set(pin.get('all_code_sha256') or {}) - set(pin['producer_files'])))
for d in ('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3', '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3'):
    print(d, sorted(x for x in os.listdir(d) if x.startswith('ledger_')) if os.path.isdir(d) else 'absent')
print('seal07', os.path.exists(W + '/work/gates/SEED_SEAL_20261007.json'))
PYEOF
