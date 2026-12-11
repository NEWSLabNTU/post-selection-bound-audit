"""First SSH nvidia-smi, then saved stdin read-only query, immutable raw outputs."""
from pathlib import Path
import base64,datetime,hashlib,json,shlex,subprocess,sys
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
cfg=json.loads((B/'amendment04_revision09_candidate_r1/amendment04/config.json').read_bytes());binding=(B/'BINDINGS_CL286_TRUTH_v2.json').read_bytes()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'query_cl562_readonly.py')};save(R/'readonly.before.json',dict(scripts=before,at=datetime.datetime.now().isoformat()))
ssh=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',cfg['desktop']['target']]
def call(label,command,data=None):
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        p=subprocess.run(ssh+[command],input=data,stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW)
    save(R/(label+'.exit.json'),dict(rc=p.returncode,argv=ssh+[command]));print(label+' rc='+str(p.returncode),flush=True)
    if p.returncode:raise RuntimeError(label+' failed; no automatic retry')
try:
    call('readonly_nvidia','nvidia-smi')
    command=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1',cfg['launch']['python'],'-B','-',base64.b64encode(json.dumps(cfg).encode()).decode(),base64.b64encode(binding).decode()])
    call('readonly_query',command,(C/'query_cl562_readonly.py').read_bytes())
finally:
    after={p:sha(p) for p in before};save(R/'readonly.after.json',dict(scripts=after,unchanged=after==before));assert before==after
