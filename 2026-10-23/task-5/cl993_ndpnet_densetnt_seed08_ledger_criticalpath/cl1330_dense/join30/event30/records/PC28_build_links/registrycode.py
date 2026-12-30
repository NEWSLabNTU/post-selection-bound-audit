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
import ast
soft=json.loads((d/'code.json').read_bytes())
sources.update(soft)
tree=json.loads(obtain('tree'))
pc=ast.parse(obtain('pc24.py'))
whitelist={}
for n in ['registry_ab.py','binding14.py','profile13.py']:
    ck(n+' explicit',n in tree,True)
    sources[n]=dict(file=str(Path(sources['tree']['file']).parent/'tree'/n),pin=tree[n])
    obtain(n)
    whitelist[n]=sources[n]
calls=[x for x in ast.walk(pc) if type(x)==ast.Call and getattr(x.func,'id','')=='check' and getattr(x.args[0],'id','')=='L']
ck('wrapper declaration',len(calls),1)
name=next(n for n in pc.body if isinstance(n,ast.Assign) and n.targets[0].id=='L')
ck('original launcher relative',ast.literal_eval(name.value.right),'cl131_post_seed2_tools/phase_b/ssh_log.py')
sources['ssh_log.py']=dict(file=str(root/ast.literal_eval(name.value.right)),pin=ast.literal_eval(calls[0].args[1]))
obtain('ssh_log.py')
whitelist['ssh_log.py']=sources['ssh_log.py']
with (d/'registry_code.json').open('x',encoding='utf8') as target:json.dump(whitelist,target)
print('3 named registry dependencies plus signed original wrapper; no logs or outcomes accessed.')