"""Immutable experiment helpers; no implicit model/data discovery."""
import hashlib,json,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,x):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.partial');q.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8');q.replace(p)
def npz(p):
 import numpy as np
 with np.load(p,allow_pickle=False) as f:return {k:f[k] for k in f.files}
def save_npz(p,**x):
 import numpy as np
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial')
 with q.open('wb') as f:np.savez_compressed(f,**x)
 q.replace(p)
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=True).encode()).hexdigest()
def verify_registration():
 r=read(ROOT/'REGISTRATION.json')
 repairs=read(ROOT/'CODE_REPAIRS.json') if (ROOT/'CODE_REPAIRS.json').exists() else {}
 for n,h in r['files_SHA256'].items():assert sha(ROOT/n)==repairs.get(n,{}).get('current_SHA256',h),'Registered source changed '+n
 assert sha(BASE/'local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json')==r['scope_SHA256']
 assert sha(BASE/'power_capacity_audit_v1/development_anchors.csv')==r['anchors_SHA256']
 return r
def vendors():
 for q in [BASE/'selector_listwise_v1',BASE/'selector_selection_conditioned_v1',BASE/'confirmation_experiment_v1',BASE/'selector_risk_veto_v1/vendor',BASE/'selector_selection_conditioned_v1/dev_vendor']:
  sys.path.insert(0,str(q))
def donor_protocol():
 c=read(BASE/'selector_risk_veto_v1/assets/motion_protocol.json')
 for k,n,h in [('vae_weights','vae_weights.pt','vae_sha256'),('z_stats','z_stats.pt','z_stats_sha256')]:
  c['model'][k]=str(BASE/'selector_risk_veto_v1/assets'/n);assert sha(c['model'][k])==c[h]
 return c
def gain(name,sid,allowed):
 assert sid in set(allowed),'Forbidden gain access '+sid
 p=ROOT/'data'/name/sid;d=read(p/'complete.json')
 assert sha(p/'gains.npz')==d['files']['gains.npz']
 return npz(p/'gains.npz')
def utility(scores,d):
 import numpy as np
 a=int(np.argmax(scores)) if len(scores) and np.max(scores)>0 else None
 return a,0. if a is None else float(d[a])
