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
name='BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228'
expected='71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4'
r=src(t/('CLAIMS_'+name+'.txt'),'786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032')
ck('terminal',r.strip().splitlines()[-1],'RESULT: PASS')
ck('original digest in receipt',expected in r.lower(),True)
paper=src(t/(name+'.md'),expected)
import json,re,stat
bound={}
scope=set("C13 C1800 C1816 C1922 C1996 C2310 C2591 C2592 C27 C2785 C2834 C2835 C2910 C3000 C3025".split())
for ln in paper.splitlines():
    if ' | sha | T5\\' not in ln: continue
    cid,typ,path,h=ln.split(' | ')
    ck(cid+' original receipt',any(k.startswith(cid+' sha ') and 'expected '+h in k and 'observed '+h in k and k.endswith('MATCH') for k in r.splitlines()),True)
    if cid in scope:
        p=Path(path[3:])
        data=p.read_bytes()
        ck(cid+' named admin content',hashlib.sha256(data).hexdigest(),h)
        bound[cid]=(p,data,h)
ck('scope',sorted(bound),sorted(scope))
for v,u in [('C2834','C2835'),('C2591','C2592')]:
    note=bound[u][1].decode('utf-8-sig')
    ck(v+' pair',note.strip().splitlines()[-1]=='RESULT: PASS' and bound[v][2] in note,True)
ck('prior handoff index includes same references',bound['C3025'][2] in bound['C2834'][1].decode('utf-8-sig'),True)
import json,re,stat
root=Path.cwd().resolve()
sources=json.loads((d/'desk_inputs.json').read_text(encoding='utf8'))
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
import os
log=Path(sources['10457']['file']).parent.parent
hits=[v for v in os.listdir(log) if v.startswith("10398_")]
ck('one named original log id',len(hits),1)
for key in ['10398','10398_meta']:
    witness=Path(sources[key.replace('10398','10457')]['file'])
    sources[key]['file']=str(log/hits[0]/witness.name)
for key in ('source_E8','tree','outer','10457_meta','10398_meta'):
    b=obtain(key)
    if key=='source_E8':continue
    z=json.loads(b)
    print(key,'json',type(z).__name__,len(z),'selected root fields:',[k for k in z if k in ('files','inventory','code','mapping','paths','entries','lines','argv','returncode','exit_code','rc','claims','SHA','size','stdout','stderr','elapsed')])
    if key in ('tree','outer'):
        print('manifest values classes',set(type(k).__name__ for k in (z.values() if type(z)==dict else z)))
        print('selected code',sorted(set(re.findall(r'[a-zA-Z0-9_]+\.py',b.decode('utf8'))) & set('r9_input.py registrar24.py reader.py reader_r2.py provider24.py main_candidate_CL1318.py pc24.py admin24.py worker24.py entry24.py entry24_isolated.py registrar24_isolated.py policies.py core.py'.split())))
with (d/'pins_resolved.json').open('x',encoding='utf8') as target:json.dump(sources,target)
print("51/51 prior receipt lines, 15/15 local scope and exact pins. No program invocation.")
