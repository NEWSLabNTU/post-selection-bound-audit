"""Read only exact CL562 case files; no traversal outside the two fixture roots."""
from pathlib import Path
import base64,datetime,hashlib,json,os,sys
ROOT=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl562_p14_small_01')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('collection write forbidden: '+str(p))
        if p.suffix.lower() in ('.h5','.hdf5') or p.resolve().is_relative_to(Path('/home/thsxw/cl131/cl286_noise_controls_data')):raise RuntimeError('collection protected path: '+str(p))
sys.addaudithook(guard)
roles=['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
out=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),root=str(ROOT),cases={})
for name in ('F1','F2'):
    root=ROOT/'cases'/name
    names=['PREPARED.json','P14_COMPARISON.json','ROLE_SPAWNS.jsonl','fixture_bindings.json','amendment04/config.json','amendment04/manifest.json','inputs/events.txt','truth_run_01/terminal.json','truth_run_01/run.log','truth_run_01/REPORT_CL286.md']
    names+=['truth_run_01/'+role+suffix for role in roles for suffix in ('.actual.json','.result.json')]
    names+=['truth_run_01/'+role+'.raw_resources.json' for role in roles[:3]]
    result={}
    for rel in names:
        p=root/rel
        if p.is_file():
            raw=p.read_bytes();result[rel]=dict(exists=True,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),base64=base64.b64encode(raw).decode())
        else:result[rel]=dict(exists=False)
    out['cases'][name]=result
print('CL562_COLLECTION '+json.dumps(out,ensure_ascii=True),flush=True)
