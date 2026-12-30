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
def ident(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def obj(k): 
    b=obtain(k)
    return json.loads(b[b.index(b'{'):].splitlines()[0])
def known_names(x):return [v if re.fullmatch('[A-Za-z][A-Za-z_0-9.-]{0,39}',v) else 'other' for v in x]
act={a.targets[0].id:a.value.value for a in ast.parse(obtain('source_E8')).body if type(a)==ast.Assign and type(a.value)==ast.Constant and type(a.value.value)==str and re.fullmatch('[0-9a-f]{64}',a.value.value)}
src=obj('9689')
e=src['receipt']['end']
seed='20261006'
print('intake token fields',known_names(e['result']['transport'][seed]) if type(e['result']['transport'][seed])==dict else type(e['result']['transport'][seed]).__name__)
print('public intake fields',known_names(src['receipt']['public']['B3-intake'][seed]))
print('ack type',type(e['result']['acks'][seed]).__name__)
evt=obj('9719')['event']
tags={**act,'evt':ident(evt),'intent':evt['intent'],'binding':ident(evt['binding']),'plan':e['result']['plan'],'receipt':src['pin']}
for k in ['9693','9696','9697','9700']:
    vals=obtain(k).decode('utf-8-sig').splitlines()[1].split()
    print(k,[(i,tuple(name for name,v in tags.items() if v==tok) if re.fullmatch('[0-9a-f]{64}',tok) else tok if re.fullmatch('[A-Za-z0-9_=-]{1,24}',tok) else 'other') for i,tok in enumerate(vals)])
print('type labels',src['role'],e['result']['role'])
for k in ('10398','10457'):
    z=json.loads(obtain(k+'_meta'))
    print(k,'meta forms',type(z['n']).__name__,type(z['rc']).__name__,type(z['stderr_sha256']).__name__,'prefix style',obtain(k).split(b'{',1)[0].decode('utf-8-sig').strip()[:25])
print('terminal identity names',obj('10457')['state'],tuple(k for k in obj('10457')['done']))
print('receipt wire prefix',obtain('9689').decode('utf-8-sig').splitlines()[1][:8],obtain('9719').decode('utf-8-sig').splitlines()[0][:9])
