from pathlib import Path
import json,hashlib,copy
src=Path(__file__).with_name('project_r2.sh').read_bytes()
assert hashlib.sha256(src).hexdigest()=='5dd51588fc2c58ae4be3755c424b7b7276e4f687646f9de3efea31d578301a3e'
code=src.decode().split("<<'WF_SUPPLEMENT'\n")[1].rsplit('\nWF_SUPPLEMENT',1)[0]
assert "read(root/'private/CORE_PRIVATE" not in code
ns={'__name__':'fixture'}
exec(compile(code,'<static>','exec'),ns)
S=(20261006,20261007,20261008)
names='C|F0 CG|F0 S|F0 Sdonor|F0 M1 M2 N6-1se N1|F0 N2|F0 N3|F0 N4|F0 N5|F0 N6|F0 N6-M1 M2-Ceval N6-M2 N6-1se-N6 Ceval-Ctrain'.split()
def encode(x):
    if isinstance(x,dict):return [[encode(k),encode(v)] for k,v in x.items()]
    if isinstance(x,(tuple,list)):return [encode(v) for v in x]
    return x
def fixture():
    a={}
    for sig in [(s,) for s in S]+[S]:
        a[sig]={k:dict(point=1.,ci95=(.2,2.)) for k in names}
        if sig==S:
            for k in ('N6-M1','M2-Ceval'):a[sig][k].update(ci9875=(-1.,3.),sign95=1,level_sensitive=True)
    ratios={(m,k):dict(per={s:dict(n=5858,used=5000,empty=858,point=.5,band=(.3,.8),undefined=0) for s in S},mean=.5)
            for m in ('swap','native') for k in ('donor','sign','rot')}
    pairs={}
    for ij in [(S[0],S[1]),(S[0],S[2]),(S[1],S[2])]:
        t={d:{ns['TRANSFER']:dict(n=5858,point=-1.,defined=2000,main95=(-2.,0.),nominal9875=(-3.,1.)),
              ns['DEST']:2.,'ratio':-.5} for d in [ij,ij[::-1]]}
        pairs[ij]=(dict(m_mm=1,n=5858,replaceable=1,T1={},T2={},T3=t,T4={}),dict(T1={},T2={},T3={}))
    return dict(core=ns['CORE'],arms=a,pairs=pairs,ratios=ratios,direction='EXCLUDED',archive={},conditional={},gain20_mm={},gain21_tables={})
def emit(x):return ns['project'](encode(x))
x=fixture()
r=emit(x)
assert [len(r[k]) for k in ('arms','ratios','T3')]==[4,6,6]
assert all(set(a['values'])==set(names) for a in r['arms'])
raw=json.dumps(r)
assert 'EXCLUDED' not in raw and 'sign95' not in raw and raw.count('ci9875')==2 and raw.count('nominal9875')==6
a=x['ratios']['swap','donor']
a['per'][S[0]]={'used':4}
a['mean']=None
assert emit(x)['ratios'][0]['per'][S[0]]=={'used':4}
def reject(y):
    try:ns['project'](y)
    except ValueError:return
    raise AssertionError()
reject(encode(x)+[['other',0]])
reject(encode(x)+[['core',ns['CORE']]])
for mutate in (lambda v:v.update(core='0'*64),lambda v:v['arms'][S]['M1'].update(point='text'),
               lambda v:v['arms'][S]['M1'].update(ci95=[0,1,2]),lambda v:v['arms'][S]['M1'].update(prefix=[]),
               lambda v:v['ratios']['swap','donor']['per'][S[0]].update(point=1),
               lambda v:v['pairs'][S[:2]][0]['T3'][S[:2]].update(ratio=[1]),
               lambda v:v['pairs'].pop(S[:2]),lambda v:v['arms'][S]['M1'].update(point=float('nan'))):
    y=copy.deepcopy(x)
    mutate(y)
    reject(encode(y))
print('PASS synthetic only: 4x18 arms, 2 extended intervals, 6 ratios, suppression, 6 directions, 10 rejection cases')

# Check every global load, including nested generators, against the actual module.
import builtins,symtable,stat,io
from pathlib import PurePosixPath
from types import SimpleNamespace as NS
def unresolved(t):
    miss={s.get_name() for s in t.get_symbols() if s.is_referenced() and s.is_global()
          and s.get_name() not in ns and s.get_name() not in vars(builtins)}
    for child in t.get_children():miss.update(unresolved(child))
    return miss
table=symtable.symtable(code,'project_r2.sh','exec')
assert table.lookup('answer').is_assigned() and unresolved(table)=={'answer'}
assert all(not unresolved(child) for child in table.get_children())
print('PASS no unresolved global names')

# Pure virtual POSIX fixture. The production code and pins on disk stay unchanged.
fs={};opened=[];badmode=set();broken=set()
class P(PurePosixPath):
    @classmethod
    def cwd(cls):return H
    def resolve(self,strict=True):return self
    def lstat(self):
        file=self in fs
        assert file or any(self in p.parents for p in fs)
        mode=(stat.S_IFREG|0o600) if file else (stat.S_IFDIR|0o700)
        link=self in (D/'outer.rc',D/'outer.wait')
        return NS(st_uid=1000090,st_mode=mode|int(self in badmode),st_nlink=2 if link else 1,
                  st_dev=1,st_ino=1 if link and self not in broken else hash(self),st_ctime_ns=1,st_size=len(fs.get(self,b'')))
H=P('/home/thsxw')
D=H/'WF_CPU_CALLBACK28';S0=H/'WF_CPU_CL1328/state';R=H/'WF-MAIN-CL1313-a01';A=H/(R.name+'.server23')
def save(path,v):
    raw=(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
    fs[path]=raw
    return hashlib.sha256(raw).hexdigest()
class Reader(io.BytesIO):
    def __init__(self,p):
        opened.append(p)
        self.p=p
        super().__init__(fs[p])
    def fileno(self):return self.p
osfake=NS(getuid=lambda:1000090,geteuid=lambda:1000090,path=NS(lexists=fs.__contains__,samestat=__import__("os").path.samestat),
          open=lambda p,flags:p,fdopen=lambda p,mode:Reader(p),fstat=lambda p:p.lstat(),O_RDONLY=0,O_NOFOLLOW=1)
env,use,core=('1'*64,'2'*64,'3'*64)
plan=prev='4'*64
links=[]
sup=save(R/'pool/private/SUPPLEMENT_PRIVATE.json',encode(dict(fixture(),core=core)))
for i,seed in enumerate((None,*S,None)):
    role='seed' if seed else ('pool' if i else 'prelabel')
    root=R/(('WF-MAIN-CL1313-%02d-a01'%(seed%100)) if seed else role)
    st=save(root/'start.json',dict(index=i,previous=prev,plan=plan,parent=30,at=20))
    files={'CORE_PRIVATE.json':core,'SUPPLEMENT_PRIVATE.json':sup} if i==4 else {}
    com=save(root/'commit.json',dict(previous=prev,plan=plan,start=st,pid=31+i,parent=30,at=21,role=role,seed=seed,files=files))
    wait=save(root/'wait.json',dict(rc=0,start=st,parent=30,pid=31+i,at=22))
    prev=save(root/'exit.json',dict(rc=0,wait=wait,commit=com,pid=31+i))
    links.append(prev)
internal=save(R/'internal.json',dict(exits=links,plan=plan,downstream_release=False))
iw=save(A/'internal_wait.json',dict(internal=internal,downstream_release=False,waits=dict(shell_rc=0,outer_rc=0)))
rec=save(S0/'CPU.recipient27',dict(at=27,decision='5'*64,downstream_release=False,internal_wait=iw,summary='redacted',use=use))
closed=save(D/'closed',dict(use=use,recipient=rec,envelope=env,at=28))
save(D/'outer.rc',0);save(D/'outer.wait',0)
save(D/'start',dict(pid=1688755,envelope=env,at=10))
bound=save(D/'bound',dict(commit=env,approved=dict(aggregate=use)))
accept=save(S0/'CPU.accept27',dict(use=use,decision='5'*64,at=11))
save(S0/'CPU.exit27',dict(rc=0,at=26))
# Replace only the two literal digest constants in the in-memory test function.
fn=ns['collect']
pins={v:(bound if v.startswith('ab9ddb6b') else accept) for v in fn.__code__.co_consts
      if type(v)==str and v.startswith(('ab9ddb6b','cf1b464a'))}
assert len(pins)==2
fn.__code__=fn.__code__.replace(co_consts=tuple(pins.get(v,v) for v in fn.__code__.co_consts))
ns.update(Path=P,H=H,D=D,S=S0,R=R,A=A,os=osfake,socket=NS(gethostname=lambda:'newslab-server-241'),
          CLOSED=closed,REC=rec,ENV=env,USE=use,POOL=com,CORE=core)
result=fn()
assert result['proof']['exits']==links and result['proof']['supplement']==sup
assert [p for p in opened if 'private' in p.parts]==[R/'pool/private/SUPPLEMENT_PRIVATE.json']
assert all(result[k]==r[k] for k in r) and result['downstream_release'] is False
assert len(opened)==len(set(opened))==30
def hold():
    try:fn()
    except ValueError:return
    raise AssertionError('expected hold')
for folder in [H,D,S0,R/'pool/private']:
    badmode.add(folder);hold();badmode.clear()
for f in [D/'outer.wait',R/'pool/commit.json',R/'pool/private/SUPPLEMENT_PRIVATE.json']:
    raw=fs[f]
    if f==D/'outer.wait':
        broken.add(f);hold();broken.clear()
    else:
        fs[f]=raw+b' ';hold();fs[f]=raw
fs[S0/'CPU.HOLD']=b'1'
hold()
print('PASS virtual collect: terminal, 5 exits, pool, only supplement, no CORE; permission, digest and HOLD refusals')
