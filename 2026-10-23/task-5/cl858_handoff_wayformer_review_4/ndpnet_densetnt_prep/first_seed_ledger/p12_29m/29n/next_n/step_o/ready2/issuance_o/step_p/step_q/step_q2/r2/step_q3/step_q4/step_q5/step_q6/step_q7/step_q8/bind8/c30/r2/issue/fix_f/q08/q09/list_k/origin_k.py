import json,hashlib,pathlib,sys,re,ast
P=pathlib.Path
im=json.loads(P(sys.argv[1]).read_bytes())
def read(p,h):
 b=P(p).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h:raise ValueError(P(p).name)
 return b.decode('utf8')
sw={}
allnames=[]
for line in read(*im['bill']).splitlines():
 lane,kind,n,h=line.split('\t')
 allnames.append(n)
 if lane=='software':
  p=im.get('change/'+n,[n,h])[0]
  sw[P(n).name]=read(p,h)

import subprocess,shlex
S=read(*im['side/service_q3.py'])
W=read(*im['side/worker_q3.py'])
assert len(sw)==55 and len(allnames)==60
direct={P(n).parent for n in allnames}
full={p for n in allnames for p in P(n).parents}
print('files, direct, ancestry, extra',len(allnames),len(direct),len(full),len(full-direct))
src=ast.parse(sw['entry_h.py'])
rows=ast.literal_eval(next(x for x in src.body if isinstance(x,ast.Assign) and x.targets[0].id=='SOURCES').value)
print('entry paths',len(rows),'outside direct',sum(P(p).parent not in direct for p,h in rows))
for s in ('worlds_i.py','reader_r2.py'):
 print('flat module',s,'references',[(k,i) for k,t in sw.items() for i,r in enumerate(t.splitlines(),1) if re.search(r'\b(?:from|import) '+s[:-3]+r'\b',r)])
p=P(sys.argv[1]).with_name('pack09.py')
head=next(r for r in read(p,'37640ee3da9f3c4b34a7e8176f1574f0f7011882769b425d461919bec9f5b936').splitlines() if r.startswith('/usr/bin/env -i '))
env=shlex.split(head.partition(' /usr/bin/taskset')[0])
assert env[:2]==['/usr/bin/env','-i']
script="""import types,sys,os,json
def load(src):
    m=types.ModuleType('ordinary')
    exec(compile(src,'ordinary','exec'),vars(m))
    return m
S,W=load(%r),load(%r)
g=types.SimpleNamespace(dirs=set(),libs=S.packages())
assert S.startup_ok(os.environ)
counts={}
def hook(event,args):
    if event not in ('os.listdir','os.scandir') and event not in W.BLOCK:return
    msg=W.event(event,args)
    category,ok=S.Gate.decide(g,'child',*msg)
    typ='runtime' if ok else 'unknown'
    if msg[1]=='/proc':typ='proc'
    elif msg[1] in sys.path:typ='search'
    k=category+'-'+typ
    counts[k]=counts.get(k,0)+1
    if not ok:raise PermissionError()
sys.addaudithook(hook)
try:
    import numpy
    result='ok'
except BaseException as e:
    result=type(e).__name__
print(json.dumps([result,counts]))
"""%(S,W)
r=subprocess.run(['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec',*env,'/usr/bin/python3','-IB','-X','utf8','-'],input=script.encode(),capture_output=True,timeout=20)
print('Linux import only',r.returncode,'stderr present',bool(r.stderr))
if r.returncode==0:print(json.loads(r.stdout.decode()))
