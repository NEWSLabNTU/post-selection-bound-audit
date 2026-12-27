"""r2 of test_rehearsal_pc.py: three harness repairs, no expected value and no tested script changed.
PC only. Exercises the rehearsal scripts with invented arrays and a temporary folder. No server, no label, no study data.
Each property has cases that must pass and single-field violations that must fail. Temporary folders are left to the system."""
import copy,hashlib,importlib.util,json,os,shlex,shutil,stat,sys,tempfile,types
from pathlib import Path as P
import numpy as np
Z=P(__file__).resolve().parent
W=Z.parents[1]
CODE=W/'fit241/code'
bad=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def row(name,expected,observed):
    ok=expected==observed and type(expected) is type(observed)
    print('%s | %s | expected %s | observed %s'%('PASS' if ok else 'FAIL',name,expected,observed))
    if not ok:bad.append(name)
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,str(path))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
sys.path[:0]=[str(CODE),str(CODE/'frozen/cl162v12'),str(CODE/'frozen/cl131')]
from cl449 import seal
from cl162 import core as PC
import torch
cmp_=load(Z/'compare.py','cmp_under_test')

# ---------------------------------------------------------------- invented handoffs
rng=np.random.default_rng(7)
def handoff(seed):
    net=PC.make_net(20,seed)
    a={'pdiff.state.'+k:v.detach().numpy().copy() for k,v in net.state_dict().items()}
    a.update({'pdiff.mean':np.arange(20.),'pdiff.sd':np.ones(20)*2,'pdiff.const_mask':np.zeros(20,dtype=np.int8),
              'pdiff.seed':np.array([5]),'pdiff.init_seed':np.array([6]),'pdiff.n_updates':np.array([3000])})
    r=np.random.default_rng(3)
    a.update({'cmed.p10_median':r.normal(size=(10,30,2)),'n6.tau':np.array([0.25]),'n6.beta':r.normal(size=(36,60)),
              's.beta':r.normal(size=(36,60)),'s.tau':np.array([np.inf]),'cand_s.U_mm':r.normal(size=480)})
    return a
O,A=handoff(1),handoff(2)
raw=seal.serialize(A,{'mode':'standin'})
row('P4 same bytes',True,raw==seal.serialize({k:A[k].copy() for k in A},{'mode':'standin'}))
x=bytearray(raw);x[-1]^=1
row('P4 negative: last byte differs',False,raw==bytes(x))
_,back=seal.parse(raw)
r=cmp_.section2(back,O)
row('P5 equal section-2 fields, different network',[True,[],6],[r['identical'],r['differing'],r['fields']])
for k in ('n6.tau','s.beta','cand_s.U_mm'):
    y={n:v.copy() for n,v in O.items()}
    b=bytearray(y[k].tobytes());b[0]^=1
    y[k]=np.frombuffer(bytes(b),dtype=y[k].dtype).reshape(y[k].shape)
    r=cmp_.section2(back,y)
    row('P5 negative: one bit of '+k,[False,[k]],[r['identical'],r['differing']])
y={n:v for n,v in O.items() if n!='s.tau'}
r=cmp_.section2(back,y)
row('P5 negative: one field missing',[False,['s.tau']],[r['identical'],r['differing']])
y=dict(O);y['n6.tau']=O['n6.tau'].astype(np.float32)
row('P5 negative: another dtype',False,cmp_.section2(back,y)['identical'])

# ---------------------------------------------------------------- section 4 against a separate computation
n=203
X=np.column_stack([rng.normal(size=(n,20))*2+np.arange(20.),rng.normal(size=(n,16))])
keys=['w%03d'%((37*i)%n) for i in range(n)]
L=rng.integers(1,60,size=n)
same4=cmp_.section4(O,{k:v.copy() for k,v in O.items()},X,L,keys,PC)
row('S4 identical networks give zero',[0.0,0,0,0,0],[same4['weight_max_abs_difference'],same4['quintile_membership_differs']]+[same4['top%d'%p]['windows_only_in_one_side'] for p in (10,20,50)])
got=cmp_.section4(A,O,X,L,keys,PC)
def score(a):
    z=np.clip((X[:,:20]-a['pdiff.mean'])/a['pdiff.sd'],-10,10).astype(np.float32)
    t=lambda k:torch.from_numpy(a['pdiff.state.net.'+k].copy())
    f=torch.nn.functional
    h=f.layer_norm(torch.from_numpy(z),(20,),t('0.weight'),t('0.bias'))
    h=f.silu(f.linear(h,t('1.weight'),t('1.bias')))
    h=f.silu(f.linear(h,t('3.weight'),t('3.bias')))
    return f.linear(h,t('5.weight'),t('5.bias'))[:,0].numpy().astype(float)*100
s1,s0=score(A),score(O)
fifth=lambda s:[1+sum(v>c for c in np.percentile(s,[20,40,60,80])) for v in s]
row('S4 quintile count',int(sum(a!=b for a,b in zip(fifth(s1),fifth(s0)))),got['quintile_membership_differs'])
row('S4 quintile count is not trivially zero',True,got['quintile_membership_differs']>0)
for p in (10,20,50):
    k=n*p//100
    sel=lambda s:{i for _,_,i in sorted((-s[i],keys[i],i) for i in range(n))[:k]}
    row('S4 top %d%%'%p,[k,len(sel(s1)-sel(s0))],[got['top%d'%p]['selected'],got['top%d'%p]['windows_only_in_one_side']])
w=max(abs(float(a)-float(b)) for q in A if q.startswith('pdiff.state.') for a,b in zip(A[q].ravel(),O[q].ravel()))
row('S4 largest weight difference',w,got['weight_max_abs_difference'])
row('S4 ties follow the window ID',{keys.index('w000'),keys.index('w001')},cmp_.top(np.zeros(n),keys,1))

# ---------------------------------------------------------------- sealed stand-in folder: modes always restored
class Modes:
    def __init__(self,d,f):self.m={str(d):0,str(f):0};self.trace=[]
    def chmod(self,p,m):self.trace.append((P(p).name,m));self.m[str(p)]=m
    def stat(self,p,follow_symlinks=True):return types.SimpleNamespace(st_mode=stat.S_IFDIR|self.m[str(p)])
    def __getattr__(self,k):return getattr(os,k)
tmp=P(tempfile.mkdtemp(prefix='wfpdiff_'))
d=tmp/'s20261006';d.mkdir();(d/'HANDOFF.bin').write_bytes(raw)
fake=Modes(d,d/'HANDOFF.bin');cmp_.os=fake
row('sealed read returns the bytes',True,cmp_.open_sealed(d,sha(raw))==raw)
row('modes after a good read',[0,0],list(fake.m.values()))
try:cmp_.open_sealed(d,'0'*64);out='no stop'
except ValueError as e:out=str(e)
row('negative: wrong digest stops',['handoff digest',[0,0]],[out,list(fake.m.values())])
(d/'HANDOFF.bin').unlink()
try:cmp_.open_sealed(d,sha(raw));out='no stop'
except FileNotFoundError:out='FileNotFoundError'
row('modes after a failed read',['FileNotFoundError',[0,0]],[out,list(fake.m.values())])
cmp_.os=os

# ---------------------------------------------------------------- the series with an invented supervisor and clock
tree=tmp/'code'
table=json.loads((Z/'20261006.json').read_bytes())['code']
for name in table:
    src=W/'cl1229b_offline/supervisor.py' if name=='cl449/supervisor.py' else CODE/name
    (tree/name).parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,tree/name)
def series(tag,damage=None,binding_edit=None,free=20000):
    """Runs series.main() in a fresh folder. damage(receipt) edits the invented receipt; returns the event list."""
    R=tmp/tag;R.mkdir()
    for f in ('series.py','compare.py','20261006.json'):shutil.copyfile(Z/f,R/f)
    if True:                                  # r2: the temporary folder replaces the server folder in the copied binding
        b=json.loads((R/'20261006.json').read_bytes());b['run_root']=str(R)
        if binding_edit:binding_edit(b)
        (R/'20261006.json').write_bytes((json.dumps(b,separators=(',',':'),sort_keys=True)+'\n').encode())
    m=load(R/'series.py','series_'+tag)
    m.R,m.C=R,tree
    clock=types.SimpleNamespace(now=1.9e9,sleep=None)
    frees=[free] if type(free) is int else list(free)
    def sleep(s):clock.now+=s
    m.time=types.SimpleNamespace(time=lambda:clock.now,monotonic=lambda:clock.now,sleep=sleep)
    b=json.loads((R/'20261006.json').read_bytes())
    class Popen:
        pid=4242
        def __init__(self,args,**kw):
            assert args[1:4]==['-I','-B',str(tree/'cl449/supervisor.py')] and kw['env']['CUDA_VISIBLE_DEVICES']==''
            root,name=P(args[5]),args[6]
            clock.now+=901
            r=dict(schema='cl449-blindfit-receipt-v1',entry_version='cl1025-wf-blindfit-1.0',launch_id=name,system=20261006,status='SUCCESS',exit_status=0,
                   code_manifest_sha256=m.MANIFEST,binding_sha256=sha((R/'20261006.json').read_bytes()),input_sha256={k:b['inputs'][k+'_sha256'] for k in m.KEYS},
                   h5_sha256=None,nonfinite_flag=0,handoff_sha256='ab'*32,fold_counts_days_recordings_windows_replaceable=b['expected_fold_counts'],
                   receipt_utc=m.datetime.datetime.fromtimestamp(clock.now-1,m.datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
            if damage:damage(r)
            (root/'public'/name).mkdir(parents=True)
            (root/'public'/name/'RECEIPT.json').write_text(json.dumps(r))
        def wait(self):return 0
    def output(args,**kw):
        if args[0]=='ionice':return 'best-effort: prio 7\n'
        if 'compute-apps' in args[3]:return '4242, 700\n99, [N/A]\n'
        f=frees.pop(0) if len(frees)>1 else frees[0]
        return 'NVIDIA GeForce RTX 5090, 32000, %d\n'%(32000-f)
    def run(args,**kw):
        (R/'RESULT.json').write_text('{"P4_two_launches_identical_bytes":true}')
        return types.SimpleNamespace(returncode=0)
    real=m.subprocess
    m.subprocess=types.SimpleNamespace(Popen=Popen,check_output=output,run=run,DEVNULL=None,SubprocessError=real.SubprocessError)
    m.socket=types.SimpleNamespace(gethostname=lambda:'newslab-server-241')
    m.os=types.SimpleNamespace(**{k:getattr(os,k) for k in ('fsync','environ','getpid')},getpriority=lambda a,b:19,PRIO_PROCESS=0)
    keep,argv,env=os.getcwd(),sys.argv,dict(os.environ)
    os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4')
    sys.argv=['series.py']+[sha((R/f).read_bytes()) for f in ('series.py','compare.py','20261006.json')]
    try:
        os.chdir(R)
        m.P=P
        try:m.main();end='returned'
        except ValueError as e:end=str(e)
    finally:
        os.chdir(keep);sys.argv=argv;os.environ.clear();os.environ.update(env)
    return end,[json.loads(l)['event'] for l in (R/'events.jsonl').read_text().splitlines()]
leg=['card','start','exit','public','accepted']
row('series: both launches and the comparison',('returned',['active']+leg+leg+['pair','result','done']),series('ok'))
row('series: waits while the card is short',('returned',['active','waiting']+leg+leg+['pair','result','done']),series('short',free=[7448,7448,7449,20000]))
row('series negative: receipt of another binding',('identity',['active']+leg[:4]),series('badid',damage=lambda r:r.update(binding_sha256='0'*64)))
row('series negative: failed launch',('status',['active']+leg[:4]),series('failed',damage=lambda r:r.update(status='FAILED',exit_status=3)))
row('series negative: real label kind',('scope',['active']),series('real',binding_edit=lambda b:b['labels'].update(kind='real')))
row('series negative: real mode',('scope',['active']),series('mode',binding_edit=lambda b:b.update(mode='real')))
row('series negative: cpu runtime',('runtime',['active']),series('cpu',binding_edit=lambda b:b['runtime'].update(device='cpu')))
row('series negative: cuda:1',('runtime',['active']),series('one',binding_edit=lambda b:b['runtime'].update(device='cuda:1')))

# ---------------------------------------------------------------- stage card rule and the packed request
text=(Z/'stage.py').read_text(encoding='utf-8')
at=text.index('name,total,used=');block=text[at:text.index('exe,ver,digest=')]
for used,want in ((32000-7449,'passes'),(32000-7448,'card memory, nothing created')):
    def check(ok,why):
        if not ok:raise ValueError(why)
    ns=dict(subprocess=types.SimpleNamespace(check_output=lambda *a,**k:'NVIDIA GeForce RTX 5090, 32000, %d\n'%used),log=lambda *a:None,check=check,cfg=json.loads((Z/'preflight.json').read_bytes()))
    try:exec(block,ns);out='passes'
    except ValueError as e:out=str(e)
    row('stage card rule, free %d MiB'%(32000-used),want,out)
row('stage creates nothing before the card rule',True,text.index('R.mkdir(')>at)
words=shlex.split((Z/'activate.sh').read_text(encoding='utf-8'))
packet=words[words.index('printf')+2].encode()
row('request packet digest inside activate.sh',words[-1],sha(packet))
row('request packet parts',[sha((Z/f).read_bytes()) for f in ('preflight.json','series.py','compare.py','20261006.json')],[sha(p) for p in packet.split(b'\n===WFPDIFF===\n')])
row('stage text inside activate.sh',sha(text.encode()),sha(words[-2].encode()))
row('binding run_root is the folder of series, stage and compare',[str(json.loads((Z/'20261006.json').read_bytes())['run_root'])]*3,[next(l for l in (Z/f).read_text(encoding='utf-8').split('\n') if l.startswith('R=P('))[5:-2] for f in ('series.py','stage.py','compare.py')])
b0=json.loads((W/'cl1273_full/20261006.json').read_bytes());b1=json.loads((Z/'20261006.json').read_bytes())
flat=lambda o,at='':{k:v for q in o for k,v in flat(o[q],at+q+'/').items()} if type(o) is dict else {at:json.dumps(o)}
f0,f1=flat(b0),flat(b1)
row('stand-in binding against the CL1273 one',['run_root/','runtime/cuda_visible_devices/','runtime/device/','runtime/device_name/'],sorted(k for k in set(f0)|set(f1) if f0.get(k)!=f1.get(k)))
for k in ('run_root/','runtime/cuda_visible_devices/','runtime/device/','runtime/device_name/'):print('    ',k,f0[k],'->',f1[k])
print('temporary folder left in place:',tmp)
print('RESULT: %s (%d failed)'%('FAIL' if bad else 'PASS',len(bad)))
sys.exit(1 if bad else 0)
