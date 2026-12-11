from pathlib import Path
import hashlib,json,time
ROOT=Path(__file__).absolute().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.partial');q.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf-8');q.replace(p)
def register():
 names=['PROTOCOL.md','plan.json','common.py','c_probe.py','d_prepare.py','d_rules.py','policy_manifest.py','tests.py']
 files={n:sha(ROOT/n) for n in names};p=ROOT/'REGISTRATION.json'
 if p.exists():assert read(p)['files']==files
 else:write(p,dict(files=files,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),before_new_C_outputs=True,before_D_pool_queries=True,previous_artifacts_preserved=True))
 return read(p)
