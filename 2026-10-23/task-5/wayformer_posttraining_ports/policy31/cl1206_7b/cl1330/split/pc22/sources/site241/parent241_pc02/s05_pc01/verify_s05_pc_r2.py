"""Windows PC fixtures only. No WSL, fork, setup, remote calls, worker or study I/O."""
import hashlib,io,json,stat,types,zipfile
from types import SimpleNamespace as NS
from pathlib import Path,PurePosixPath as Posix
P=Path(__file__).resolve().parent
S=P.parents[1]/'first22_r3'
def need(v):
    if not v:raise RuntimeError('fixture')
def H(b):return hashlib.sha256(b).hexdigest()
def raw(p,pin):
    data=p.read_bytes()
    need(H(data)==pin)
    return data
def load(name,pin):
    m=types.ModuleType('fixture')
    exec(compile(raw(P/name,pin),name,'exec'),vars(m))
    return m
METER='37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5'
m=load('meter241.py',METER)
s=load('s05_241.py',m.SOFT)
z=zipfile.ZipFile(io.BytesIO(raw(S/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')))
assets={k:H(z.read(k)) for k in z.namelist()}
recipe=raw(S/'RECIPE.json','e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0')
env=json.loads(z.read('config/environment.json'))
cfg=json.loads(recipe)
root=s.ROOT=Posix(cfg['root'])
s.AUTH=root/'authority'
s.__file__=str(root/'s05_241.py')
s.Path=Posix
s.sys=NS(version=env['python'],executable=cfg['python'])
s.platform=NS(machine=lambda:env['arch'],release=lambda:env['uname'])
s.subprocess=NS(check_output=lambda *args,**kw:env['cpu_model'])
files={r['path']:r['sha256'] for r in env['runtime_files']}
def refused(fn):
    try:fn()
    except ValueError:return
    raise RuntimeError('unexpected acceptance')
# Replace only external OS and custodial observations. Do not access any native tree.
class DummyPath(Posix):
    def resolve(self,**kw):return self
    def read_bytes(self):
        need(str(self)==cfg['python'])
        return b'executable-fixture'
s.Path=DummyPath
s.H=lambda x:env['exe_sha256'] if x==b'executable-fixture' else H(x)
def check_sw(fault):
    checked=[]
    def verify(path,h,owned=False):
        if path==root/'RECIPE.json':return recipe
        if path==root/'config/environment.json':return z.read('config/environment.json')
        if str(path) in files:
            checked.append(path)
            need(files[str(path)]==h)
            s.need(not (fault=='E' and str(path).endswith('/E/ledger_client.py')))
        else:need(path in (root/'s05_241.py',root/'first_service241.py'))
    s.checked=verify
    trust=NS(tree=lambda *a:assets,packages=lambda:s.need(fault!='packages'))
    m0=NS(pin=lambda x:x,module=lambda *a:trust,HOST=cfg['host'],ACCEPTED=H(b'admin'),
          RECIPE=H(recipe),TRUST=H(b'fixture-trust'),HOOK=H(b'fixture'),PY=cfg['python'],parse=json.loads,check_root=lambda y:None)
    s.base=lambda b:(m0,None)
    expected=dict(models_installed=False,inventory_sha256=None,meter_sha256=m.SOFT)
    if fault=='extra':expected['path']='denied'
    x=s.verify_software(b'admin',expected)
    need(x['expected_sha256']==H(m.encode(expected)) and len(set(checked))==len(checked)==796)
    return x
x=check_sw(None)
for f in ('E','packages','extra'):refused(lambda:check_sw(f))
def entry(i,b=0,blocks=0,dir=False):
    return NS(st_dev=2065,st_ino=i,st_uid=1000090,st_nlink=1,st_size=b,st_blocks=blocks,
              st_mode=stat.S_IFDIR if dir else stat.S_IFREG)
a=entry(1,dir=True)
refused(lambda:m.count([a,a]))
bad=entry(9)
bad.st_mode=stat.S_IFLNK
refused(lambda:m.count([bad]))
def point(t,size,blocks,free,ino,event):
    return dict(m.count([a,entry(2,size,blocks)]),at_ns=t,mono_ns=t,free=free,free_inodes=ino,
                fs_free=free,fs_inodes=ino,event=event,churn=0)
first=point(1,0,0,100000,100,'initial')
first.update(other_net_allocated=0,other_net_inodes=0)
mid=m.quantify(point(2,9000,8,80000,96,'sample'),first,entry(3,400,8))
last=m.quantify(point(3,100,4,99000,100,'final'),first,entry(3,500,8))
st=m.statistics([first,mid,last])
need(st['sampled_max']['logical']==9000 and st['max_increase']['allocated']==4096)
need(mid['other_net_allocated']==11808 and mid['other_net_inodes']==3 and last['other_net_allocated']<0)
refused(lambda:m.statistics([first,mid]))
for stage,n in [('build',29),('compare',11)]:
    floor=m.FIRST if stage=='build' else 3000
    budget=dict(stage=stage,dev=2065,added_bytes=3000,added_inodes=1,unreflected_bytes=22,
                unreflected_inodes=2,interval_ms=2000,limit_bytes=m.CAP)
    order=dict(phase=stage,s05_limit_bytes=m.CAP,required_free_bytes=floor+22,required_inodes=n+2)
    need(m.limits(stage,budget,order)==(floor+22,n+2))
    for mod in (dict(dev=2070),dict(limit_bytes=m.CAP-1),dict(added_bytes=floor+1),dict(added_inodes=n+1)):
        refused(lambda:m.limits(stage,dict(budget,**mod),order))
print(json.dumps(dict(software=m.SOFT,meter=METER,checked_paths_simulated=796,fixtures_rejected=14,
    observed_fake_file_peak=st['sampled_max']['logical'],fake_allocated_peak=st['sampled_max']['allocated'],
    fake_concurrent_net_bytes=mid['other_net_allocated'],scope='PC simulated data only. No real packages, filesystem scan, fork, stage or deployed environment verified.'),indent=2))
