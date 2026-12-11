nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL475: read-only look at the wave-1 CODE_PIN.json fields the reader compares between waves.
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$P -I - <<'PY'
import json, hashlib
T = '/home/thsxw/cl131/cl308_womd_noise_w1'
p = json.load(open(T + '/work/gates/CODE_PIN.json'))
print('keys', sorted(p))
print('producer_files', json.dumps(p['producer_files'], sort_keys=True))
a = p['all_code_sha256']
print('all_code', json.dumps(a, sort_keys=True))
cur = {f: hashlib.sha256(open(T + '/code/' + f, 'rb').read()).hexdigest() for f in a}
print('differs_now', {f: (a[f][:12], cur[f][:12]) for f in a if a[f] != cur[f]})
print('config_keys', sorted(p['config']), 'binds', sorted(p['config']['binds']))
print('gate_receipts', json.dumps(p['gate_receipts'], sort_keys=True))
print({k: p[k] for k in ('producer_version', 'batch_size', 'python', 'numpy', 'torch', 'cuda', 'tools_sha256')})
PY
echo === end
