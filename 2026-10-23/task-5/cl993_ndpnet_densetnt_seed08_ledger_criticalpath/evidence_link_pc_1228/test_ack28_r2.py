"""Offline. Run the emitted Python with only a virtual descriptor tree. No process or SSH."""
from pathlib import Path
import ast,builtins,hashlib,json,stat,sys,types
from types import SimpleNamespace as NS

root=Path(__file__).resolve().parent
def need(x):
    if not x:raise AssertionError('unexpected')
def wire(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
def h(b):
    return hashlib.sha256(b).hexdigest()
def src(n,p):
    b=(root/n).read_bytes()
    need(h(b)==p)
    return b
def load(n,p):
    z=types.ModuleType(n)
    exec(compile(src(n+'.py',p),n,'exec'),vars(z))
    return z
r=load('render28','b3f1e515c9d9a5e383a147716abc0890b90604df9b0d8949b9d4379659d1e7f4')
C=load('receipt28','000ae3effb1fc6da2e4e8be04089b04cd176eae8fc2d8feabcddc9b9c7df2b04')
D=load('once28','e06829645ea370b09c607445b4fd3db6a40d15b9b6edaaa14d8ac8705a2b099e')
P=load('port28','4f29acbe4671ce3f2d2396447a43ca50af298c189be8a1692bbb659da47414b8')
source=src('ack28.py','d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0')
seeds=(20261006,20261007,20261008)
host='fake.241'
uid=17
plan=h(b'fake-plan')
origin="""J=Path('/mock/only')
assert socket.gethostname()=='fixture' and os.getuid()==os.geteuid()==17
assert pwd.getpwuid(os.getuid()).pw_name=='mock'
"""
wrapper=b"DENY=re.compile('SYNTHETIC_DENIAL')\nRM=re.compile('EXCLUDED_ITEM')\n"
def original(s):
    z={field:h((field+str(s)).encode()) for field in ('payload','footer','manifest','index','intake')}
    z['seed']=s
    return dict(stage='B3-intake',step='ack-sent',time_ns=1234,seed=s,plan=plan,body=z,hash=h(wire(z)))
ref=dict(attempt=D.SCOPE,stage='B3-intake',plan=plan,
         seeds={str(s):dict(ack=original(s)['hash'],intake=original(s)['body']['intake']) for s in seeds})
q=r.render(source,origin,wrapper,ref)
sample=q.split(b"<<'PY'\n",1)[1].rsplit(b'PY\n',1)[0]
need(sample.startswith(source))
code=compile(sample,'<synthetic>','exec')
class Fake:
    O_DIRECTORY=16
    O_PATH=32
    O_NOFOLLOW=64
    O_NONBLOCK=128
    O_RDONLY=0
    def __init__(self,case):
        self.case=case
        self.reads=[]
        self.refs=set()
        self.nodes=['/','mock','only','DenseTNT-CL1312-B3-intake']+[str(s)+'-ack-sent' for s in seeds]
        self.b={4+i:wire(original(s)) for i,s in enumerate(seeds)}
        z=original(seeds[1])
        if case in ('seed','outer-seed'):z['seed']=seeds[0]
        if case=='step':z['step']='other'
        if case=='stage':z['stage']='wrong'
        if case=='time':z['time_ns']=False
        if case=='plan':z['plan']=h(b'other')
        if case=='hash':z['hash']=h(b'other')
        if case=='extra':z['new']=0
        if case=='body-seed':z['body']['seed']=seeds[0]
        if case=='under':del z['body']['footer']
        if case=='over':z['body']['extra']='x'
        if case in z['body']:z['body'][case]=h(b'other')
        if case=='rehash':
            z['body']['payload']=h(b'other')
            z['hash']=h(wire(z['body']))
        self.b[5]=wire(z)
        if case=='duplicate':self.b[5]=b'{"time_ns": 1234, '+self.b[5][1:]
        if case=='size':self.b[5]=b'.'*2049
    def getuid(self):return uid
    def geteuid(self):return uid
    def open(self,name,flags,dir_fd=None):
        n=self.nodes.index(name)
        need((n==0 and dir_fd is None) or (dir_fd==min(n-1,3) and dir_fd in self.refs))
        need(flags==(112 if n<4 else 192))
        need(n not in self.refs)
        self.refs.add(n)
        return n
    def stat(self,name,*,dir_fd,follow_symlinks):
        need(not follow_symlinks and dir_fd in self.refs)
        i=self.nodes.index(name)
        if self.case=='missing' and i==5:raise FileNotFoundError()
        return self.desc(i)
    def fstat(self,i):
        need(i in self.refs)
        return self.desc(i)
    def desc(self,i):
        m=(stat.S_IFDIR|0o700) if i<4 else (stat.S_IFREG|0o600)
        if i==5 and self.case=='link':m=stat.S_IFLNK|0o600
        if i==5 and self.case=='mode':m=stat.S_IFREG|0o644
        return NS(st_mode=m,st_dev=5,st_ino=i,st_size=len(self.b.get(i,b'')),
                  st_uid=99 if self.case=='owner' and i==5 else uid,
                  st_nlink=2 if self.case=='hardlink' and i==5 else 1,
                  st_mtime_ns=1,st_ctime_ns=int(self.case=='changed' and i==5 and i in self.reads))
    def read(self,i,count):
        need(i in self.refs and i>=4 and i not in self.reads and count<=2049)
        self.reads.append(i)
        return self.b[i][:-1] if i==5 and self.case=='short' else self.b[i]
    def close(self,i):self.refs.remove(i)
def synthetic(case):
    dev=Fake(case)
    mocks={'os':dev,'socket':NS(gethostname=lambda:'fixture'),
           'pwd':NS(getpwuid=lambda uid:NS(pw_name='mock'))}
    def imp(n,*a):
        return mocks[n] if n in mocks else builtins.__import__(n,*a)
    lines=[]
    env={'__builtins__':dict(vars(builtins),__import__=imp),'print':lines.append}
    try:exec(code,env)
    except SystemExit as e:rc=e.code
    else:raise AssertionError('no exit')
    need(not dev.refs and len(lines)==1)
    need(dev.reads==([4,5,6] if case=='ok' else [4] if case in
         {'missing','owner','mode','link','hardlink','size'} else [4,5]))
    return rc,(lines[0]+'\n').encode()
class Port(P.Original):
    # No files, real addresses, subprocess, or private reference in this adapter.
    def __init__(self,kind):
        self.release_pin=h(b'fictional')
        self.approved_request=h(q)
        self.wrapper_pin=h(wrapper)
        self.kind=kind
        self.called=False
        self.locked=False
        self.paths_used=False
        self.file='SHAM'
        self.w='WRAPPER'
        self.host=host
        self.claims=0
    def request(self):return q
    def wrapper(self):return wrapper
    def handoff(self,tag,s,order,sha):
        need(tag==D.TAG and s==ref['attempt'] and order==D.ORDER and sha==h(q))
        return None if self.kind=='no-handoff' else self.release_pin
    def claim(self,*a):
        if self.locked or self.kind=='spent': raise ValueError('STOP')
        self.locked=True
        self.claims+=1
    def original(self,argv):
        need(self.locked and not self.called and argv==[sys.executable,'-B','WRAPPER',host,'--script','SHAM','--timeout','160'])
        self.called=True
        rc,self.data=synthetic(self.kind)
        d={'host':host,'n':4,'start':'2026-01-01T00:00:01+08:00','end':'2026-01-01T00:00:02+08:00',
           'rc':rc,'request_sha256':h(q),'stdout_sha256':h(self.data),'stderr_sha256':h(b'')}
        if self.kind=='timeout':d['rc']='timeout'
        if self.kind=='false-ok':d['rc']=70
        if self.kind=='other-request':d['request_sha256']=h(b'other')
        if self.kind=='other-log':d['n']=5
        if self.kind=='other-stdout':d['stdout_sha256']=h(b'other')
        self.meta=wire(d)
        self.p=NS(returncode=int(self.kind=='wrapper-error'),stdout=self.data+('\n[ssh_log] #4 host=fake.241 rc=%d\n'%rc).encode(),
                  stderr=b'p' if self.kind=='stderr' else b'')
        return self.p
    def retain(self,p):need(p is self.p)
    def only_this_receipt(self,n,hw):
        need(self.called and n==4 and hw==host)
        return self.meta,self.data,b''
    def retain_status(self,z):self.last=z
for case in ('ok missing seed outer-seed step stage time plan hash extra body-seed under over payload footer manifest index intake rehash duplicate size link mode owner hardlink changed short').split():
    port=Port(case)
    v=D.after_release(port,C)
    good=case=='ok'
    need(v is port.last and v['accepted']==good and port.claims==1)
    need(v['original_rc']==(0 if good else 70))
    target=[C.GOOD]*3 if good else [C.GOOD,('MISSING' if case=='missing' else 'NOT_VERIFIED'),'NOT_CHECKED']
    need(list(v['seeds'].values())==target)
    print(case,'expected=observed',v['original_rc'],*target)
for case in ('no-handoff spent timeout false-ok other-request other-log other-stdout wrapper-error stderr').split():
    port=Port(case)
    try:D.after_release(port,C)
    except ValueError as exc:
        need(str(exc) in ('STOP','NO_ACCEPTANCE') and port.called==(case not in ('no-handoff','spent')))
    else:raise AssertionError(case)
    need(not hasattr(port,'last'))
    print(case,'expected=observed REFUSED')
print('Synthetic only. No file provider, real wrapper, SSH, register, job or production receipt used.')
