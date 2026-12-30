from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
import json,re,stat
root=Path.cwd().resolve()
sources=json.loads((d/'pins_resolved.json').read_text(encoding='utf8'))
def validate_local(p):
    rel=p.relative_to(root)
    parent=root
    for part in rel.parts:
        if part in ['.','..']:raise ValueError('parent')
        parent/=part
        if getattr(parent.lstat(),'st_file_attributes',0)&1024: raise ValueError('reparse')
    if not stat.S_ISREG(p.lstat().st_mode): raise ValueError('ordinary')
def obtain(key):
    x=sources[key]
    p=Path(x['file'])
    validate_local(p)
    b=p.read_bytes()
    ck(key+' handoff',hashlib.sha256(b).hexdigest(),x['pin'])
    return b
from pathlib import Path
import json,sys,hashlib,stat,re,importlib.util
pr=Path(__file__).resolve().parent
pub=Path("cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228")
def module(n,p,expect):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=expect: raise ValueError("module")
    spec=importlib.util.spec_from_file_location(n,p)
    use=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(use)
    return use
L=module("links",pub/"links.py","93aabd7516c7718387de2cfb8624d2ac0e8019a0ec6f366e8ada901709ad0af5")
ref=(pr/"reference28.json").read_bytes()
refpin=(pr/"records/reference28.sha").read_text().strip()
job=L.Local(ref,refpin)
a=L.parse(ref,65536)
import ast
sources.update(json.loads((d/'registry_code.json').read_bytes()))
sources.update(json.loads((d/'code.json').read_bytes()))
R=module("render28",pub/"render28.py","b3f1e515c9d9a5e383a147716abc0890b90604df9b0d8949b9d4379659d1e7f4")
probe=(pub/'ack28.py').read_bytes()
ck('pure verifier',L.sha(probe),'d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0')
registry=obtain('registry_ab.py').decode()
def term(s,n,frag):
    ck('origin rule '+str(n),frag in s.splitlines()[n-1],True)
for n,x in [(14,"I='B3-intake'"),(25,'folder(fd)'),(31,'sort_keys=True'),(32,'os.O_EXCL'),(39,'prior(fd,name)'),(42,'a.st_nlink==1'),(43,'0o600'),(47,'ident(x)==sha(data)'),(124,'dict(plan=self.pin,stage=self.role,step=action,seed=s,'),(125,'time_ns=time.time_ns(),hash=ident(body),body=body')]:
    term(registry,n,x)
origin=obtain('source_E8').decode()
for n,x in [(48,'def body('),(49,"str(s)+'-'+tag"),(51,"u['intake_plan']"),(52,"ident(x['body'])"),(55,"'DenseTNT-CL1312-'+I"),(65,"ack=body(ii,I,'ack-sent',s)"),(68,"ident(ack)==u['acks'][k]"),(69,'dict(seed=s,payload='),(70,'intake=ident(g)')]:
    term(origin,n,x)
wrapper=obtain('ssh_log.py').decode()
pc=obtain('pc24.py').decode()
dest=ast.literal_eval(next(x for x in ast.walk(ast.parse(pc)) if isinstance(x,ast.List) and len(x.elts)==6 and isinstance(x.elts[2],ast.Constant) and x.elts[2].value=='--script').elts[1])
ck('single permitted destination',dest in ast.literal_eval(R.signed(wrapper,'HOSTS')) and dest.endswith('.241'),True)
ck('independent intake unique',len(set(a['seeds'][k]['intake'] for k in L.SEEDS)),3)
ck('reference plus deployed',L.parse((pr/'deploy28.json').read_bytes(),2048,True)['reference'],refpin)
raw=R.render(probe,origin,wrapper,a)
ck('binary length',0<len(raw)<=16384,True)
ck('first help',raw.startswith(b'nvidia-smi --help >/dev/null || exit 68\n'),True)
ck('no raw administrative hashes',all(v.encode() not in raw for v in [a['plan']]+[v for y in a['seeds'].values() for v in y.values()]),True)
ck('no deployment',b'os.mkdir' not in raw and b'O_WRONLY' not in raw and b'listdir' not in raw and b'open(' in raw,True)
with (pr/'ACK28_once.sh').open('xb') as fd:fd.write(raw)
with (pr/'records/ACK28_once.sha').open('x') as fd:fd.write(L.sha(raw))
ck('emitted bytes',(pr/'ACK28_once.sh').read_bytes()==raw,True)
print('RENDER_ONLY',len(raw),L.sha(raw))