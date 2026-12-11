"""Read-only raw existence/metadata in the failed fixture root; no judgment."""
from pathlib import Path
import hashlib,json,os,sys
ROOT=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl540_p2_01')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('read-only metadata diagnostic')
sys.addaudithook(guard)
out=[]
for name in ('truth_run_01','truth_run_01/launch.json','.cl286_startup/truth_run_01/identity.json','inputs/events.txt','fixture_observations.jsonl','BUILT.json'):
    p=ROOT/name;row=dict(path=str(p),exists=p.exists(),is_file=p.is_file(),is_dir=p.is_dir())
    if p.is_file():row.update(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    out.append(row)
print(json.dumps(out))
