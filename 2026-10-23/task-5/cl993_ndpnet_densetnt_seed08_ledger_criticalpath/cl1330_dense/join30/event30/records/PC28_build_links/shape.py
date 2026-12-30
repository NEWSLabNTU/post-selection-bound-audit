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
requested={'tree':('r9_input.py','registrar24.py','provider24.py','main_candidate_CL1318.py','reader.py','policies.py'),'outer':('pc24.py','admin24.py','worker24.py')}
def getsoft():
    out={}
    for base,names in requested.items():
        inv=json.loads(obtain(base))
        for name in names:
            match=[(k,v) for k,v in inv.items() if Path(k).name==name]
            print('software',name,len(match),[len(k.split('/')) for k,v in match],all(bool(re.fullmatch(r'[A-Fa-f0-9]{64}',v)) for k,v in match))
            for k,v in match:
                if not re.fullmatch('[A-Fa-f0-9]{64}',v): raise ValueError('software title')
                path=Path(sources[base]['file']).parent/k
                out[k]={'pin':v,'file':str(path)}
    return out
from collections import Counter
def safe(k): return k if re.fullmatch(r"(?!(?:[a-f0-9]{16,})$)[A-Za-z0-9_\-]{1,42}",str(k)) else '_'
def shape(z,depth=0):
    if type(z)==list:return ['list',len(z),shape(z[0],depth+1) if z and depth<=3 else '-']
    if type(z)==dict:
        if depth>3 or len(z)>32:return ('keys',len(z))
        return {safe(k):shape(v,depth+1) for k,v in z.items()}
    if type(z)==str and re.fullmatch(r'[a-f0-9]{64}',z):return 'digest'
    return type(z).__name__
def parse(b):
    data=b.decode('utf-8-sig').splitlines()
    found=[]
    for n,l in enumerate(data,1):
        if '{' not in l:continue
        x=l.index('{')
        try:dct=json.loads(l[x:])
        except (ValueError,TypeError):continue
        if type(dct)==dict:found.append([n,x,dct])
    return found
getsoft()
for k in ('9689','9693','9696','9697','9700','9719','10398','10457'):
    b=obtain(k)
    jsons=parse(b)
    print(k,'lines/structure',len(b.splitlines()),[(n,x,list(map(safe,item))[:48]) for n,x,item in jsons][:4])
    with (d/'records'/('structure'+k)).open('x',encoding='utf8') as target:json.dump([(n,x,shape(item)) for n,x,item in jsons],target)
print("originals administrative only; validation of outer bytes complete")
