nvidia-smi -L
D=/tmp3/thsxw_wf/cl788
cat $D/full02_20261130_r6/seed_20261006/formal.request.json; echo
cat $D/full02_20261130_r6/seed_20261006/formal.gpu.before.json; echo
echo "== full01/full"; ls -la $D/full01_20261130_s05/full | head -30
python3 -I -B - <<'PYEND'
import json, os, hashlib, time
r = json.load(open('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/formal.request.json'))
print(json.dumps(r, indent=1)[:3000])
PYEND
echo "== formal root code"; cd /tmp3/thsxw_wf/wf1206 && find authority code -type f -printf '%m %s %p\n' | sort -k3
echo "== mig"; nvidia-smi -i 0 --query-gpu=uuid,driver_version,mig.mode.current --format=csv,noheader,nounits
CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8 CUBLAS_WORKSPACE_CONFIG=:4096:8 timeout 50 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PYEND'
import torch
p = torch.cuda.get_device_properties(0)
print(torch.__version__, torch.cuda.device_count(), torch.cuda.current_device(), p.name, p.total_memory, p.uuid, torch.cuda.mem_get_info(0))
try:
    import pynvml
    print('pynvml', pynvml.__file__)
except Exception as e:
    print('pynvml absent', e)
PYEND
nvidia-smi -q -i 0 | sed -n '/MIG Device/,/BAR1/p'
