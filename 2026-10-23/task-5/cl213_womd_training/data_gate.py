import pathlib,json,sys,types,hashlib,time,random
B=pathlib.Path('/home/thsxw/womd_training/cl213');sys.path.insert(0,str(B/'code'))
import train_entry as E,entry_config,entry_samples
from omegaconf import OmegaConf as O
import numpy as np,torch
v=entry_config.resolve(json.loads((B/'short_a/configs/prepared_short_a.json').read_text()),'segment')
random.seed(v['seed']);np.random.seed(v['seed']);torch.manual_seed(v['seed'])
cfg=E.resolve_model_config(types.SimpleNamespace(OmegaConf=O),v);E.check_read_layout(v)
_,build,_=E.load_autobot_route(v);events=[];t=time.monotonic()
dataset,rows=E.build_data(types.SimpleNamespace(np=np,build_dataset=build),v,cfg,events.append)
h=entry_samples.manifest_sha256(rows)
assert len(dataset)==486484 and h=='9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
r=dict(status='PASS',samples=len(dataset),identity_sha256=h,elapsed_seconds=time.monotonic()-t,events=events)
(B/'data_gate.json').write_text(json.dumps(r,indent=2));print('DATA_GATE_PASS',len(dataset),h,flush=True)
