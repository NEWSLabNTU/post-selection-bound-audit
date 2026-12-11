from pathlib import Path
import hashlib,json,time
ROOT=Path(__file__).absolute().parent
PARENT=ROOT.parent
V3=PARENT/'wf_risk_cd_gpu_v3'
BASE=PARENT/'selector_listwise_v1'
SC=PARENT/'selector_selection_conditioned_v1'
RISK=PARENT/'selector_risk_veto_v1'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.partial');q.write_text(json.dumps(v,indent=2,allow_nan=False,default=lambda x:x.item()),encoding='utf-8');q.replace(p)
def register():
 names=['plan.json','PROTOCOL.md','common.py','teacher.py','features.py','evaluate.py','remaining.py','gate.py','report.py','tests.py']
 hashes={n:sha(ROOT/n) for n in names};p=ROOT/'REGISTRATION.json'
 if p.exists():assert read(p)['files']==hashes,'Registered scientific source changed'
 else:write(p,dict(files=hashes,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),no_new_training=True,confirmation_sealed=True,before_new_evaluation=True))
 return read(p)
