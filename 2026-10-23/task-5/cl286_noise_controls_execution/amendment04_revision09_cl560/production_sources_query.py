"""Read only explicit task-owned source/config files from the completed fixtures."""
from pathlib import Path
import hashlib,json
BASE=Path('/home/thsxw/cl131/cl286_noise_controls_execution')
names=['cl286_analysis.py','cl286_runtime.py','cl286_truth.py','cl286_roles.py','cl286_controller.py','cl286_preflight.py']
def file(p):
    if not p.resolve().is_relative_to(BASE):raise ValueError('source outside task root: '+str(p))
    raw=p.read_bytes();return dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
out={}
for case,rootname in [('P2','cl558_p2_01'),('P3','cl540_p3_01'),('P5','cl540_p5_01')]:
    root=BASE/rootname;cfg=json.loads((root/'amendment04/config.json').read_bytes())
    rows={n:file(root/'amendment04'/n) for n in names}
    for name,key in [('vendor/wrap_cl168.py','wrap'),('vendor/cl168_cross.py','cross')]:rows[name]=file(Path(cfg['paths'][key]))
    if case=='P3':rows['cl286_constructed.py']=file(root/'test_sources/cl286_constructed.py')
    out[case]=dict(files=rows,config=file(root/'amendment04/config.json'),manifest=file(root/'amendment04/manifest.json'),external_import_paths={k:v for k,v in cfg['paths'].items() if k in ('cl131_root','desc','desc_wrap','forward','stat','scorer','cross_desc','cross_stat','cross_scorer')})
print(json.dumps(out))
