from pathlib import Path
import json,hashlib,time
ROOT=Path(__file__).absolute().parent
def read(p):return json.loads(Path(p).read_text())
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix(p.suffix+'.partial');tmp.write_text(json.dumps(v,indent=2,default=lambda x:x.item() if hasattr(x,'item') else sorted(x)));tmp.replace(p)
def register():
 names=['PROTOCOL.md','plan.json','common.py','teacher.py','sources.py','transfer.py','native.py','frontend.py','screen.py','run.py','tests.py'];files={n:sha(ROOT/n) for n in names};q=ROOT/'REGISTRATION.json'
 if q.exists():assert read(q)['files']==files
 else:write(q,dict(files=files,registered_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),before_new_native_extraction=True,before_new_GPU_labels=True,previous_sources_preserved=True))
 return read(q)
