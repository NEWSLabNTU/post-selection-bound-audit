set -eu
date -Is
id -un; hostname
nvidia-smi -i 0 --query-gpu=index,uuid,name,driver_version,memory.free,memory.used --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid,used_gpu_memory --format=csv,noheader
df -B1 /home/thsxw /mnt/evo/thsxw
df -i /home/thsxw
command -v tmux
p=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
sha256sum "$p"
CUDA_VISIBLE_DEVICES='' "$p" -B -s - <<'PY'
from pathlib import Path
import os,sys,json,hashlib,importlib.metadata as md
print(sys.executable,sys.version)
print('packages',{m:md.version(m) for m in ('torch','numpy','omegaconf','PyYAML','nvidia-cudnn-cu12','nvidia-cuda-runtime-cu12') if any(d.name==m for d in md.distributions())})
print('paths',sys.path)
print('import-env',{k:os.getenv(k,'') for k in ('PYTHONPATH','LD_LIBRARY_PATH')})
print('root status',[(n,os.path.lexists('/home/thsxw/'+n)) for n in ('WF_O_CL1306','WF-O-CL1307-a01','WF-O-CL1307-a01.entry')])
def read(path,sha=None):
    b=path.read_bytes()
    h=hashlib.sha256(b).hexdigest()
    if sha and h!=sha:raise SystemExit('HOLD sha')
    return json.loads(b),h
base=Path('/mnt/evo/thsxw/womd_eval')
P=base/'wf_p7_cl1020'
for f in sorted((P/'code_p7g/wfledger').glob('*.py'))+[P/'code_p7g/ref_xy30.py',P/'code_p7g/action_ledger.py']:
    print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
idx=P/'action_cache/INDEX.json'
print('CACHE',idx.stat().st_size,hashlib.sha256(idx.read_bytes()).hexdigest())
for i,pin in zip((6,7,8),['9a3472df78834946fb9a1c7ab345b03830771542f733f267a3fbb7477b2a6493','edb72c88fb1bcfa6b6d9291e4941350395f09197bcbec54a67ca5ce6a10775dc','c5f37173355f765f5c9582f3a12b1a175c323f69710ada374380a3160fda5614']):
    seed=20261000+i
    f=(P if i<8 else Path('/home/thsxw/wf_p7_cl1020'))/('sets/s0%d_full_actions'%i)
    p6=base/'wf_p6_cl1020'/('s0%d'%i)
    m,mh=read(p6/'MANIFEST.json')
    print('P6',seed,mh,p6.resolve())
    seal,_=read(f/'SEAL.json',pin)
    files=seal['files']
    info={k:v['sha256'] for k,v in files.items() if k in ('START.json','HEADER.json','ledger/HEADER.json','ledger/INDEX.json')}
    h,_=read(f/'HEADER.json',info['HEADER.json'])
    start,_=read(f/'START.json',info['START.json'])
    lh,_=read(f/'ledger/HEADER.json',info['ledger/HEADER.json'])
    assert h['params_sha256']==start['params_sha256'] and h['model']==lh['model']
    assert h['ledger_index_sha256']==info['ledger/INDEX.json'] and (f/'ledger/INDEX.json').stat().st_size==files['ledger/INDEX.json']['bytes']
    print('F',json.dumps(dict(seed=seed,pid=start['pid'],time=start['time'],finished=h['finished'],header=info,params=h['params_sha256'],device=h['device_name'],model=h['model'],batch=lh['batch_size'],code=lh['code_sha256'],cache=lh['cache_sha256'],path=str(f.resolve())),sort_keys=True))
PY
