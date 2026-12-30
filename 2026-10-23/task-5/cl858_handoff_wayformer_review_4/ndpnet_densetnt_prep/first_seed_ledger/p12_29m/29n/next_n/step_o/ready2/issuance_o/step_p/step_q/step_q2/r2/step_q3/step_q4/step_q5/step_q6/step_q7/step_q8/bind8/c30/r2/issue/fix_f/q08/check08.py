from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

source=q.get(q.W/'pack07h.py','f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474')
head=next(x for x in source.decode().splitlines() if x.startswith('/usr/bin/env -i '))
settings=dict(v.split('=',1) for v in head.split(' -i ')[1].split(' /usr/bin/taskset')[0].replace("''","").split())
raw=q.get(D/'rev/entry_h.py','3c0d1f6eaea7638db5d68233e8b59ccbebb8732cf46bd082102c8117df9fd8c0')
orig=a['entry_h.py'][2]
def prefix(b):
    return b'\n'.join(b.splitlines()[5:9])
keys=ast.literal_eval(ast.parse(prefix(raw)).body[-1].iter)
assert len(keys)==5 and all(settings[k]=='1' for k in keys)
prim=a['primitives.py'][2].splitlines()[5]
assert prim==b'import numpy as np'
S=read('S')
G=read('W')
assert h(S)=='01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d' and h(G)=='dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562'
probe="""import os,sys,types,collections,json
def load(n,b):
    m=types.ModuleType(n)
    exec(compile(b,n,'exec'),vars(m))
    return m
S=load('service_q3',%r)
W=load('worker_q3',%r)
assert not set(os.environ)-S.ALLOWED_ENV
known=('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')
seen=[]
rows=[]
g=types.SimpleNamespace(tally=collections.Counter(),errors=[],serial=0,tx=types.SimpleNamespace(put=lambda *r:rows.append(r)))
def audit(name,args):
    if name in W.BLOCK or name.startswith(('socket.','os.exec','os.fork','os.spawn')):
        event=W.event(name,args)
        category,ok=S.Gate.decide(g,'child',*event)
        key=os.fsdecode(args[0]) if name in ('os.putenv','os.unsetenv') else ''
        seen.append([name if name in W.BLOCK else 'family',key if key in known+%r else 'other',category])
        S.Gate.record(g,'child',category,ok)
before=dict(os.environ)
sys.addaudithook(audit)
try:
    exec(compile(%r,'synthetic-prefix','exec'),{})
    result='ok'
except BaseException as e:
    result=type(e).__name__
    tb=e.__traceback__
    while tb:
        c=tb.tb_frame.f_code
        if tb.tb_frame.f_globals.get('__name__') in ('numpy.core','numpy._core'):
            print('numpy-init',tb.tb_lineno,[k for k in known if k in c.co_consts or any(isinstance(v,tuple) and k in v for v in c.co_consts)],flush=True)
        tb=tb.tb_next
assert before==dict(os.environ)
if seen:assert rows[0]==('decision','child','forbidden',False,0)
print(json.dumps([result,seen]),flush=True)
"""
def run(label,src,env,expected):
    cmd=['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/usr/bin/env','-i',*[k+'='+v for k,v in env.items()],'/usr/bin/python3','-IB','-X','utf8','-']
    r=subprocess.run(cmd,input=(probe%(S,G,keys,src)).encode(),capture_output=True,timeout=25)
    assert r.returncode==0, (label,r.returncode)
    lines=r.stdout.decode().splitlines()
    for v in lines[:-1]:
        if v.startswith('numpy-init'):print(v)
    observed=json.loads(lines[-1])
    print(label,'observed',observed,'expected',expected,'stderr',bool(r.stderr),flush=True)
    assert observed==expected
run('revised',prefix(raw),settings,['ok',[]])
for k in keys:
    run('missing-'+k,prefix(raw),{t:v for t,v in settings.items() if t!=k},['RuntimeError',[]])
    run('wrong-'+k,prefix(raw),dict(settings,**{k:'2'}),['RuntimeError',[]])
run('original',prefix(orig),settings,['PermissionError',[['os.putenv',keys[0],'forbidden']]])
run('primitives-line6',prim,settings,['PermissionError',[['os.putenv','OPENBLAS_MAIN_FREE','forbidden']]])
print('thread tests PASS; local Linux dependency incompatible')
