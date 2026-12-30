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
def code_map():
    software={}
    for base,listed in requested.items():
        obj=json.loads(obtain(base))
        for name in listed:
            z=[(rel,pin) for rel,pin in obj.items() if Path(rel).name==name]
            ck(name+' exactly once',len(z),1)
            rel,pin=z[0]
            if Path(rel).is_absolute() or '..' in Path(rel).parts:raise ValueError('relative software')
            path=Path(sources[base]['file']).parent/('tree' if base=='tree' else 'outer30_r2')/rel
            sources[name]={'pin':pin,'file':str(path)}
            obtain(name)
            software[name]=sources[name]
    return software
for k in ('9693','9696','9697','9700'):
    b=obtain(k).decode('utf-8-sig').splitlines()
    print(k,'schema tokens by line')
    for i,line in enumerate(b):
        fmt=[]
        for val in line.split():
            if re.fullmatch('[a-fA-F0-9]{64}',val):fmt.append('pin')
            elif re.fullmatch('[A-Z_]{2,32}',val):fmt.append(val)
            elif re.fullmatch('[0-9]+',val):fmt.append('int')
            elif val.startswith('{'):fmt.append('obj')
            elif re.match(r'^[A-Za-z_]{1,27}[:=]',val):fmt.append(re.split('[:=]',val)[0]+'=')
            else:fmt.append('opaque')
        print(i+1,len(fmt),fmt[:10])
for name in ['10398_meta','10457_meta']:
    print('admin meta keys',name,list(json.loads(obtain(name))))
evt=json.loads(obtain('9719').decode('utf-8-sig').splitlines()[0][9:])
print('activated input fields',list(evt['event']['binding']['seeds']['20261006']))
soft=code_map()
with (d/'code.json').open('x',encoding='utf8') as target:json.dump(soft,target)
print('original software manifest matches',len(soft))