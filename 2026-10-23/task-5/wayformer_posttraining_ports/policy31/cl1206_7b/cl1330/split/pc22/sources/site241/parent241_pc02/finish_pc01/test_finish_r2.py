"""Administrative anchors and mocked OS, writer and meter. No real stage or site."""
from pathlib import Path,PurePosixPath
from types import ModuleType,SimpleNamespace as NS
import hashlib, json
P=Path(__file__).resolve().parent
T=P.parents[9]
I=T/'cl1330_keyan10/wf/approval22/preflight13'
D=I/'install01'
H=lambda b:hashlib.sha256(b).hexdigest()
def need(v):
    if not v:raise RuntimeError('test')
def raw(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def load(p,h):
    x=ModuleType('fixture_'+p.stem)
    exec(compile(raw(p,h),p.name,'exec'),vars(x))
    return x
PIN='bde3a2f0596d85d278faaaca0f44857c170cd07b2c3719b12ccd32b2c10039f3'
f=load(P/'finish_first.py',PIN)
m=load(P.parent/'r2/parent241.py',f.PARENT)
s=load(P.parent/'s05_pc01/meter241.py','37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5')
own=raw(I/'issue_WF7B241_OWN33_A01/accepted.json',f.ACCEPT)
install=raw(D/'issue_WF7B241_INSTALL_A01/accepted.json',f.INSTALL)
receipt=json.loads(install)['result']
files=json.loads(raw(D/'INSTALL71.json','02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95'))
class V(PurePosixPath):
    def iterdir(self):
        return iter(p for p in names if p.parent==self)
f.Path=V
R=f.R=m.ROOT=V('/home/thsxw/wf_nuplan_7b_241_a01')
A=f.A=m.A=R/'authority'
f.U=V('/synthetic/software')
f.__file__=str(R/'finish_first.py')
def run(bad):
    global names
    names={R/n for n in files}
    names|={d for p in names for d in p.parents if R in d.parents}
    if bad=='shadow':names.add(R/'code/x.py')
    store={}
    def put(p,x):
        store[p]=m.pack(x)
        return H(store[p])
    def read(p,h):
        if p==A/'install.reserved.json':
            need(h==receipt['reservation'])
            return b'only the mock read contract'
        return m.check(store[p],h)
    def absent(p):
        f.need(p not in store)
    f.regular=lambda p:NS(st_dev=2065,st_uid=1000090,st_nlink=1)
    m.read,m.directory,m.absent=read,lambda p:None,absent
    m.check_root=lambda y:f.need(y['root_id']==[2065,34294090,1000090,448])
    m.socket=NS(gethostname=lambda:m.HOST)
    f.os=NS(getuid=lambda:1000090,geteuid=lambda:1000090,environ={'CUDA_VISIBLE_DEVICES':''})
    f.sys=NS(dont_write_bytecode=True,flags=NS(isolated=1,dont_write_bytecode=1,optimize=0),executable=m.PY)
    def verify(b,expected):
        need(b==own and expected['inventory_sha256']==inv and expected['models_installed'])
        return dict(receipt['check'],expected_sha256=H(m.pack(expected)),packages=165 if bad=='packages' else 166)
    counted=[]
    def extra(p,h):
        f.need(h==receipt['extra'][p.relative_to(f.U).as_posix()] and bad!='extra')
        counted.append(p)
    f.load=lambda name,h:m if name=='parent241.py' else NS(verify_software=verify,checked=extra)
    inv=H(b'artificial inventory')
    store[R/'COLD.tsv']=raw(P.parents[1]/'first22_r3/COLD.tsv',f.TABLE)
    put(A/'install.done.json',{k:v for k,v in receipt.items() if k!='done'})
    if bad=='install_hold':store[A/'install.hold.json']=b''
    f.before(own,install+(b' ' if bad=='changed' else b''),inv)
    need(len(counted)==3)
    def rec(name):return m.record('build',name)
    budget=dict(stage='build',limit_bytes=137438953472)
    submit=put(rec('submit'),dict(order=inv,phase='build',accepted=f.ACCEPT))
    e=dict(phase='build',permit=inv,inventory=inv,accepted=f.ACCEPT,grant=inv,rc=0,status='EXIT_ZERO',
           submit=submit,s05=H(m.pack(budget)),s05_limit_bytes=137438953472)
    e['spent']=put(rec('spent'),dict(submit=submit,permit=inv,inventory=inv,grant=inv,s05=e['s05'],limit=e['s05_limit_bytes']))
    ac=dict(phase='build',permit=inv,inventory=inv)
    e['access']=put(R/'build.access.json',ac)
    p=R/'native/build_receipt.json'
    modules={'unitraj.datasets.types':str(f.U/f.EXTRA[0]),'unitraj.utils.visualization':str(f.U/f.EXTRA[1])}
    if bad=='types':modules['unitraj.datasets.types']+='.old'
    if bad=='visual':modules.pop('unitraj.utils.visualization')
    gate=put(p,dict(status='BUILT',schema='cl447-s14-wayformer-dev-h5-receipt-v1',model='wayformer',
        batch_id='wf-nuplan-7b-241-a01',entry_sha256=files['writer/run_wf_dev_h5_v1.py'],modules=modules))
    g=dict(path=str(p) if bad!='redirect' else '/other',sha256=gate)
    e['done']=put(R/'build.done.json',dict(ac,status='PASS',item13=m.ITEM,private={'gate':g}))
    e['pending']=put(rec('pending'),dict(spent=e['spent'],access=e['access'],done=e['done']))
    if bad=='exit':e['rc']=2
    e['exit_sha256']=put(rec('exit'),e)
    metrics=dict.fromkeys(s.METRICS+('free','free_inodes','other_net_allocated','other_net_inodes','churn'),0)
    first=dict(metrics,event='initial',mono_ns=1,order=inv,budget=budget)
    end=dict(metrics,event='final',mono_ns=2,outcome='EXIT_ZERO')
    trace=rec('s05').with_suffix('.jsonl')
    store[trace]=b''.join(m.pack(r)+b'\n' for r in (first,end))
    close=dict(s.statistics([first,end]),stage='build',parent_exit=e['exit_sha256'],order=inv,
               trace_sha256=H(store[trace]),trace_bytes=len(store[trace]),status='HOLD' if bad=='S05' else 'EXIT_ZERO')
    result=dict(parent=e,summary_sha256=put(rec('s05_close'),close),**{k:close[k] for k in
              ('trace_sha256','trace_bytes','samples','stage','sampled_max','max_increase')})
    if bad=='trace':store[trace]+=b' '
    if bad=='gate':store[p]+=b' '
    if bad=='stop':store[R/'build.stop.json']=b''
    if bad=='hold':store[rec('hold')]=b''
    if bad=='missing':del store[rec('pending')]
    got=f.after('compare' if bad=='compare' else 'build',result)
    need(got==dict(gate_sha256=gate,types=True,visualization=True))
run(None)
cases='changed install_hold shadow packages extra exit hold stop missing S05 trace gate types visual redirect compare'.split()
for fault in cases:
    try:run(fault)
    except (ValueError,KeyError):continue
    raise RuntimeError('expected refusal '+fault)
print('PC in-memory only, real 10444 and 10445 administrative anchors, mock files/OS/software and writer, no phase')
print('expected before True, after gate digest + two matches, observed both')
print('expected 16 refusals, observed',len(cases),*cases)
