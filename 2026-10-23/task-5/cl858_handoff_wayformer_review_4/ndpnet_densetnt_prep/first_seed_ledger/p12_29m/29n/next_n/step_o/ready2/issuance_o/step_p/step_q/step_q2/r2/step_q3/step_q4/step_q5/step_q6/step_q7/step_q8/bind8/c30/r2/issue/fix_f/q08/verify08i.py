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

pins=dict(r.split() for r in q.get(D/'records/fix08.txt',h((D/'records/fix08.txt').read_bytes())).decode('utf-8-sig').splitlines())
assert pins['pack08i.py']=='0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295'
pack=load(D/'pack08i.py',q.get(D/'pack08i.py',pins['pack08i.py']))
j=pack.bridge()
inv=j.inventory()
fg,sw,locked=pack.original()
S=j.module(inv,'S')
G=j.source(inv,'W')
assert G==read('W') and h(sw['side/service_q3.py'])==inv['S'][1] and h(fg)==pack.MAIN
side,support=j.proposed08(inv)
assert side=={k[5:]:h(v) for k,v in sw.items() if k.startswith('side/')}
assert support=={k[8:]:h(v) for k,v in sw.items() if k.startswith('support/')}
root=ast.parse(fg)
subset=ast.Module([n for n in root.body if isinstance(n,ast.FunctionDef) and n.name in ('replace08','environment08','need','h')],[])
exec(compile(subset,'foreground08i','exec'))
prior={n:pin for n,pin,b in a.values()}
image={n:b for n,pin,b in a.values()}
patch={k[7:]:v for k,v in sw.items() if k.startswith('change/')}
soft={r[2]:r[3] for r in (row.split('\t') for row in sw['bill'].decode().splitlines()) if r[0]=='software'}
assert len(replace08(image,soft,prior,patch))==55
def reject(fn,*args):
    try:fn(*args)
    except ValueError:return
    raise AssertionError('accepted')
k=next(iter(patch))
reject(replace08,{**image,k:b'bad'},soft,prior,patch)
reject(replace08,image,soft,prior,{**patch,k:b'bad'})
reject(replace08,image,soft,prior,{})
print('new image 55/15 and original drift, replacement drift, omission PASS')
def env(line):
    return dict(v.split('=',1) for v in line.split(' -i ')[1].split(' /usr/bin/taskset')[0].replace("''","").split())
base=env(q.get(q.W/'pack07h.py','f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474').decode())
settings=env(pack.HEAD)
agree={'OPENBLAS_MAIN_FREE':'1','GOTOBLAS_MAIN_FREE':'1'}
old=load(Path('old.py'),read('S'))
assert settings==dict(base,**agree) and set(agree).isdisjoint(base)
assert S.ALLOWED_ENV==old.ALLOWED_ENV.union(agree) and S.startup_ok(settings)
for parent in (old,S):
    environment08(settings,parent)
    for key in agree:
        for bad in ({k:v for k,v in settings.items() if k!=key},dict(settings,**{key:'0'}),dict(settings,EXTRA='1')):
            reject(environment08,bad,parent)
            assert not S.startup_ok(bad)
print('both exact, thread constants unchanged, missing/changed/extra rejected by both checks PASS')
probe="""import os,sys,types,collections,json
def load(name,b):
    m=types.ModuleType(name)
    exec(compile(b,name,'exec'),vars(m))
    return m
S=load('service_q3',%r)
W=load('worker_q3',%r)
seen=[]
rows=[]
g=types.SimpleNamespace(tally=collections.Counter(),errors=[],serial=0,tx=types.SimpleNamespace(put=lambda *r:rows.append(r)))
def audit(name,args):
    if name in W.BLOCK or name.startswith(('socket.','os.exec','os.fork','os.spawn')):
        kind,value,flags=W.event(name,args)
        cat,ok=S.Gate.decide(g,'child',kind,value,flags)
        key=os.fsdecode(args[0]) if name in ('os.putenv','os.unsetenv') else ''
        seen.append([name if name in W.BLOCK else 'family',key if key in S.BLAS_INIT else 'other',cat])
        S.Gate.record(g,'child',cat,ok)
assert S.startup_ok(os.environ)
before=dict(os.environ)
sys.addaudithook(audit)
try:
    import numpy as np
except BaseException as e:
    print('numpy-only local exception',type(e).__name__,seen[:2],flush=True)
    raise
print('local Linux numpy',np.__version__,'observed',seen,'expected []',flush=True)
assert not seen and dict(os.environ)==before
for fn,args in [(os.putenv,('OPENBLAS_MAIN_FREE','1')),(os.unsetenv,('GOTOBLAS_MAIN_FREE',))]:
    try:fn(*args)
    except PermissionError:pass
    else:raise AssertionError
assert [x[0] for x in seen]==['os.putenv','os.unsetenv'] and all(x[-1]=='forbidden' for x in seen)
print('putenv and unsetenv blocked PASS',flush=True)
"""%(j.source(inv,'S'),G)
cmd=['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/usr/bin/env','-i',*[k+'='+v for k,v in settings.items()],'/usr/bin/python3','-IB','-X','utf8','-']
r=subprocess.run(cmd,input=probe.encode(),capture_output=True,timeout=35)
print('linux-only return',r.returncode,'stderr present',bool(r.stderr))
print(r.stdout.decode())
assert r.returncode==0
print('delta only PASS')
