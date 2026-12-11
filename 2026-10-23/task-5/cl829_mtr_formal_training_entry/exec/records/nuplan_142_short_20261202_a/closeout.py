from target import remote
from stage import stage
remote('closeout',"""set -eu
cd """+stage+"""
export HOME="$PWD/native_a/home" PYTHONPATH="$PWD/native_a/entry" CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import hashlib,json,sys,torch
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from compare_native_b import prefixed_state
from mtr_runtime import canonical
for name in ('native_a','native_b','timing_non_strict'):
    arm=Path(name)
    path,=arm.glob('runs/*/runs/*/initial_model_state.pt')
    state=prefixed_state(torch.load(path,map_location='cpu',weights_only=True))
    print('INITIAL_STATE',name,hashlib.sha256(canonical(state)).hexdigest())
seen=[]
for req in sorted(Path.cwd().glob('*/control/requests/*.archive_request.json')):
    ready=json.loads(Path(str(req)+'.ready').read_bytes())
    request=json.loads(req.read_bytes())
    ackname=Path(request['checkpoint']['path']).name+'.archive_ack.json'
    receipt=json.loads((req.parent.parent/'acks'/ackname).read_bytes())
    seen.append(dict(arm=req.relative_to(Path.cwd()).parts[0],checkpoint=request['checkpoint'],ack=ackname,request_sha256=ready['request_sha256'],ack_request_sha256=receipt['request_sha256'],components_sha256=receipt['components_sha256'],archive=receipt['archive_checkpoint'],per_tensor_equal=receipt['per_tensor_equal']))
print('REPLICA_PUBLICATIONS',json.dumps(seen))
PY
date -Is
nvidia-smi -i 1 --query-gpu=index,uuid,pci.bus_id,mig.mode.current,memory.used,utilization.gpu --format=csv
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv
""",180)
