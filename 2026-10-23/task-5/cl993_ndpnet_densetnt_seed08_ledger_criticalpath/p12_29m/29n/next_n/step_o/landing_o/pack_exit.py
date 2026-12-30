"""PC packaging only. Literal reviewed function bodies, no execution of inputs."""
import ast, hashlib, json, textwrap
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[5]
def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(name)
def source(path,digest):
    b=path.read_bytes()
    eq(path.name,hashlib.sha256(b).hexdigest(),digest)
    return b.decode('utf-8')
mapping=json.loads(source(D/'roles_landing.json','e7e8ac42648e9e2055d05e6f10f35b2ce4c195a17785acfe872bc4651113cb1c'))
tail=source(D/'join_body.py.in','f1e95e9a1c658d1a5fe245a6cfb2ee8bfbb00c36745a8c69b70c31494c2419d8')
eq('components',[k for k,*_ in mapping],['tree','e','j','f','U','p','desk','dt'])
body='''"""In-memory private exit checks for the original holder, not a CLI or launcher."""
import os,stat,sys,json,re,hashlib,datetime,math
from contextlib import ExitStack
from types import SimpleNamespace
'''
count=0
for label,path,h,labels in mapping:
    s=source(T/path,h)
    names=labels.split()
    blocks={}
    for v in ast.parse(s).body:
        key=None
        if isinstance(v,ast.FunctionDef):key=v.name
        if isinstance(v,ast.Assign) and len(v.targets)==1 and isinstance(v.targets[0],ast.Name):
            key=v.targets[0].id
        if key in names:
            blocks.setdefault(key,[]).append(ast.get_source_segment(s,v))
    eq(label+' recognized exactly once',[k for k in names if len(blocks.get(k,()))==1],names)
    count+=len(names)
    body+='\n# '+label+' selected original definitions\ndef _part_'+label+'():\n'
    for key in names:
        body+=textwrap.indent(blocks[key][0],'    ')+'\n'
    body+='    return SimpleNamespace(**locals())\n'+label+'=_part_'+label+'()\n'
    if label=='f':body+='check=f.check\n'
    if label=='U':body+='U.f=f\nND,DT=U.ND,U.DENSE\n'
body+='need=dt.need\n'+tail
eq('definitions',count,58)
a=ast.parse(body,feature_version=(3,10))
eq('embedded one public postwait function',sum(isinstance(v,ast.FunctionDef) and v.name=='after_wait' for v in a.body),1)
eq('no main or invocation',any(isinstance(v,ast.Call) and ast.unparse(v.func) in
    ('after_wait','wait','subprocess.run','exec','eval','os.system','os.fork','os.execv') for v in ast.walk(a)),False)
target=D/'held_exit.py'
with target.open('xb') as f:f.write(body.encode('utf-8'))
eq('readback',target.read_bytes()==body.encode('utf-8'),True)
print('IMAGE',len(body.encode('utf-8')),hashlib.sha256(target.read_bytes()).hexdigest())
