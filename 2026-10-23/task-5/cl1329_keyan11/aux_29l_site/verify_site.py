from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3710": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "3730": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "3731": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "3732": [
  "cl1329_keyan11/four_tables_28g/pack_g_r2.py",
  "df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4"
 ],
 "3733": [
  "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "3734": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "3739": [
  "cl1329_keyan11/aux_29l_site/site_nd.py",
  "cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a"
 ],
 "3740": [
  "cl1329_keyan11/aux_29l_site/assemble_nd.py",
  "094f162c5e87028748dcd156464d7a11e03c0ef6cb16216bb17fb53c8f0359c2"
 ],
 "3742": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "3743": [
  "cl1329_keyan11/aux_29l_site/request_nd_site.sh",
  "1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c"
 ],
 "3744": [
  "cl1329_keyan11/aux_29l_site/receive_nd_site.py",
  "b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,os,sys,time,io,json,stat,ctypes
from types import SimpleNamespace as NS
import numpy as np
import receive_nd_site as recv
start=time.perf_counter()
for key in ref:raw(key)
def sha(b):return hashlib.sha256(b).hexdigest()
def src(i):return (T/ref[str(i)][0]).read_bytes()
def rejection(case,reason,fn,cls=ValueError):
    try:fn()
    except cls as exc:ck('negative '+case,str(exc),reason)
    else:ck(case,'accepted',reason)
shell=src(3743)
head,data=shell.split(b"<<'END_29L_ND'\n")
body,tail=data.split(b'END_29L_ND\n')
ck('worker',sha(body),'a17c08aeda8097071c4995efd4dd81a4253f45a583b54fe8e1716b2e634d3f1f')
ck('pin in shell',sha(body).encode() in tail,True)
ck('administrative success only',tail.count(b'echo '),3)
ck('original bounds',all(t in shell for t in (b'16777216',b'10485760',b'timeout 3600s',b'CUDA_VISIBLE_DEVICES= ',b'OPENBLAS_NUM_THREADS=1',b'umask 077',b'mkdir -m 700')),True)
ck('primary shell',head.splitlines()[:2],[b'set -eu',b'nvidia-smi --help >/dev/null'])
env={'__name__':'fixture'}
exec(compile(body,'worker.py','exec'),env)
def static(name):
    t=ast.parse(src(3730))
    return next(ast.literal_eval(x.value) for x in t.body if isinstance(x,ast.Assign) and getattr(x.targets[0],'id','')==name)
ck('source roots match',(env['root']==static('NDP_ROOT'),env['prior']==static('ROOT')),(True,True))
ck('target exclusive sibling',env['out']==env['prior'].rsplit('/',1)[0]+'/AUX29L-ND01' and ('S='+env['out']+'\n').encode() in head,True)
manifest=[1641,1714,5125,1939,5124,5123,3709,3710,3734,3742,3739]
ck('all members',[(n,h) for n,b,h in env['modules']],[(Path(ref[str(i)][0]).stem,ref[str(i)][1]) for i in manifest])
for i,(_,b,h) in zip(manifest,env['modules']):ck('bytes '+str(i),b==src(i) and sha(b)==h,True)
W,core=env['load']()
ck('core count',len(core),7)
ck('seed sequence',W.SEEDS,('20261006','20261007','20261008'))
ck('six by seed',W.INPUTS,tuple(s+t for s in W.SEEDS for t in ('nd-meta','nd-actions')))
ck('fixed shape',(W.LENGTH,W.N),(20000,5858))
ck('receipt pin',recv.PIN,sha(shell))
ck('receiver call count',src(3744).count(b'subprocess.run('),1)
def encode(x):return json.dumps(x,separators=(',',':'),sort_keys=True).encode()+b'\n'
def fixture(i=0,j=0,pos=0):
    m=1+i%3
    k='synthetic-'+str(5858-i)
    f=int(hashlib.sha256(('womd-fold-v1|'+k).encode()).hexdigest(),16)%5
    return {'id':k,'fold':f,'index':pos+1,'slots':[91,92],'outside':list(range(m)),
        'actions':[['S0'],['D']]+[['R',1,v] for v in range(m)]+[['O']],
        'ignored':[{'a':'x , ] " \\\\ }'},False],
        'F0-29':dict(C_eval=16,S=28 if j==1 else 22,N6=18,W1=12 if j==1 else 6,
            W4=2,W2=10 if j==1 else 4,other_totals={'CG|F0':18,'unused':[0]},
            S_abstain=False,N6_abstain=False,S_action=['R',1,0])}
def draw_ref():
    h=hashlib.sha256()
    generator=np.random.Generator(np.random.PCG64(20261115))
    for _ in range(200):
        h.update(generator.integers(0,5858,size=(100,5858)).astype('<i8',copy=False).tobytes())
    return h.hexdigest()

# Synthetic POSIX surface. No connection, live wrapper, system hook or real files.
root,prior,out='/fake/input','/fake/previous','/fake/new'
class Stream(io.BytesIO):
    def __init__(self,fs,fd,data):
        super().__init__(data);self.fs=fs;self.fd=fd
    def fileno(self):return self.fd
    def close(self):
        if not self.closed and self.fd in self.fs.writers:self.fs.data[self.fs.fd[self.fd]]=self.getvalue()
        super().close()
class Memory:
    O_RDONLY=0;O_WRONLY=1;O_RDWR=2;O_CREAT=4;O_EXCL=8;O_APPEND=16;O_TRUNC=32
    O_NOFOLLOW=64;O_NONBLOCK=128;O_CLOEXEC=256;O_DIRECTORY=512
    path=NS(realpath=lambda p:p,abspath=lambda p:p)
    fsdecode=staticmethod(os.fsdecode)
    def __init__(self):
        self.data={};self.fd={};self.writers=set();self.opens=[];self.sync=[];self.hook=None
        self.paths=W.Local(root,prior,out).paths
    def getuid(self):return 44
    def getcwd(self):return out
    def stat(self,p,follow_symlinks=False):
        return NS(st_dev=1,st_ino=10+list(self.data).index(p) if p!=out else 1,
                 st_size=len(self.data[p]) if p!=out else 0,st_mtime_ns=8,st_ctime_ns=9,st_uid=44,st_nlink=1,
                 st_mode=stat.S_IFDIR|0o700 if p==out else stat.S_IFREG|0o600)
    def fstat(self,fd):return self.stat(self.fd[fd])
    def open(self,p,flags,mode=None):
        if self.hook:self.hook('open',(p,None,flags))
        fd=100+len(self.fd)
        self.fd[fd]=p
        if p!=out:
            if not flags&self.O_NOFOLLOW:raise ValueError('nofollow')
            if flags&self.O_WRONLY:
                if p in self.data or not flags&self.O_EXCL or mode!=0o600:raise ValueError('exclusive')
                self.writers.add(fd);self.data[p]=b''
        self.opens.append(p)
        return fd
    def fdopen(self,fd,mode):return Stream(self,fd,self.data[self.fd[fd]])
    def fsync(self,fd):self.sync.append(fd)
    def close(self,fd):pass
    def install(self,fn):self.hook=fn
    def import_fixture(self,pin):
        self.pins={}
        for j,s in enumerate(W.SEEDS):
            ms=s+'nd-meta';rs=s+'nd-actions'
            self.data[self.paths[ms]]=encode(dict(gate={'pass':j!=1},bootstrap=dict(sha=pin),unused='xx'))
            indexes=range(5858) if not j else range(5857,-1,-1)
            self.data[self.paths[rs]]=b''.join(encode(fixture(i,j,p)) for p,i in enumerate(indexes))
        for key in W.INPUTS:
            p=self.paths[key];b=self.data[p]
            self.pins[key]=[len(b),sha(b),W.marker(self.stat(p))]
        self.data[self.paths['prior']]=encode({'inputs':dict(self.pins,ignored=[1,2]),'ignored':'xx'})
def artificial_system(fs):
    W.os=fs
    W.sys=NS(prefix='/fake/python',base_prefix='/fake/python',version_info=(3,10),addaudithook=fs.install)

def positive():
    fs=Memory()
    fs.import_fixture(draw_ref())
    artificial_system(fs)
    t=time.perf_counter()
    ck('packaged execute',W.execute(root,prior,out,core),'STORED')
    print('synthetic execute wall time seconds',time.perf_counter()-t)
    dest=[out+'/'+k+'.json' for k in ('summary','receipt')]
    ck('all reads and two single-write readbacks',fs.opens,[out,fs.paths['prior']]+[
          fs.paths[s+t] for t in ('nd-meta','nd-actions') for s in W.SEEDS]+[p for p in dest for _ in range(2)])
    ck('output set',set(fs.data)-set(fs.paths.values()),set(dest))
    ck('fsync',len(fs.sync),3)
    b=fs.data[dest[0]]
    ck('no key or order table',b'synthetic-' in b or b'draw_ids' in b,False)
    d=json.loads(b)
    ck('three results',sorted(d),sorted(['A25','A27',W.E.TAG]))
    ck('missing H',d[W.E.TAG],{'missing':'H_native_mm'})
    a=d['A25']
    ck('registered members',(a['n'],a['sources'],a['comparator']),(5858,['record','record'],'N6'))
    def stat4(v):return dict(point=v,invalid_draws=0,A95=[v,v])
    for k,v in [('D_A',4),('D_I',4),('O_k',0),('B_S',0),('S-k',4)]:ck(k,a[k],stat4(v))
    layers=d['A27']['layers']
    ck('layer sizes',[z['n'] for z in layers],[1953,1953,1952])
    for j,g in enumerate(layers):
        for k,v in [('W2',4),('W4',2),('W1',6),('S-CG',4)]:ck(str(j)+k,g[k],stat4(v))
    ck('restricted receipt',json.loads(fs.data[dest[1]])==dict(order='AUX29L-ND01',inputs=6,
        output=[len(b),sha(b)],code={k:sha(v) for k,v in core.items()},readback=True),True)
    rejection('unlisted','file',lambda:fs.hook('open',('/fake/other',None,0)),PermissionError)
    return fs

fs=positive()
def source_checks():
    fresh=Memory()
    artificial_system(fresh)
    key=W.INPUTS[0]
    path=fresh.paths[key]
    fresh.data[path]=b'hello'
    pin=[5,sha(b'hello'),W.marker(fresh.stat(path))]
    def read(p):return b''.join(W.Local(root,prior,out).stream(key,p))
    ck('stream control',read(pin),b'hello')
    rejection('size-marker','input-marker',lambda:read(pin[:2]+[pin[2][:2]+[6]+pin[2][3:]]))
    rejection('byte','input-bytes',lambda:read([5,sha(b'jello'),pin[2]]))
    control=W.Local(root,prior,out)
    ck('unique control',b''.join(control.stream(key,pin)),b'hello')
    rejection('repeat','one',lambda:b''.join(control.stream(key,pin)))
    rejection('omit-one','six',lambda:W.old_inputs(encode({'inputs':{k:v for k,v in fs.pins.items() if k!=key}})))
    rejection('duplicate','duplicate',lambda:W.pick(b'{"id":1,"id":2}',W.ITEM))
    def bad_row(field,alter,reason):
        x=fixture()
        alter(x)
        rejection(field,reason,lambda:W.rows([encode(x)],{},True))
    bad_row('S choice',lambda x:x['F0-29'].update(S_action=['R',1,6]),'S-action')
    bad_row('R order',lambda x:x['actions'][2].__setitem__(2,3),'legal-R')
    bad_row('fold',lambda x:x.update(fold=(x['fold']+1)%5),'fold')
    rejection('monotone','index',lambda:W.rows([encode(fixture()),encode(fixture(1))],{},True))
    rejection('seed roster','menu',lambda:W.rows([encode(fixture())],{'synthetic-5858':(('91','92'),('3',))},False))
    def bad_meta():
        # Alter just the bootstrap statement. The file identity here is synthetic and re-bound.
        f=Memory()
        f.data=dict(fs.data)
        f.data[f.paths[key]]=encode({'gate':{'pass':True},'bootstrap':{'sha':'z'*64}})
        pins=dict(fs.pins)
        b=f.data[f.paths[key]]
        pins[key]=[len(b),sha(b),W.marker(f.stat(f.paths[key]))]
        f.data[f.paths['prior']]=encode({'inputs':pins})
        artificial_system(f)
        W.process(W.Local(root,prior,out),core,np.zeros((20000,5858),dtype='<i8'))
    rejection('bootstrap','bootstrap',bad_meta)
    fresh.data[out+'/summary.json']=b'old'
    artificial_system(fresh)
    rejection('existing summary','exclusive',lambda:W.Local(root,prior,out).save('summary',b'new'))
    ck('existing kept',fresh.data[out+'/summary.json'],b'old')
source_checks()
def receive():
    so=b'AUX29L-ND01 STORED\n'
    words=so+b'\n[ssh_log] #7 host='+recv.HOST.encode()+b' rc=0\n'
    meta=dict(n=7,host=recv.HOST,start='2026-01-01T10:00:00+08:00',end='2026-01-01T10:01:00+08:00',
              rc=0,request_sha256=sha(shell),stdout_sha256=sha(so),stderr_sha256=sha(b''))
    data={'request.txt':shell,'stdout.txt':so,'stderr.txt':b'','meta.json':encode(meta)}
    def check(args=None,changes=None):
        proc=NS(**dict(dict(returncode=0,stderr=b'',stdout=words),**(args or {})))
        log=dict(data,**(changes or {}))
        return recv.accept(proc,shell,lambda n,k:log[k] if n==7 else None)
    result=check()
    ck('admin',sorted(result),sorted('state order n start end host rc request'.split()))
    ck('admin status',(result['order'],result['state'],result['rc']),('AUX29L-ND01','STORED',0))
    rejection('extra output','terminal',lambda:check({'stdout':words+b'private'}))
    rejection('wrapper exit','wrapper',lambda:check({'returncode':1}))
    rejection('log status','identity',lambda:check(changes={'meta.json':encode(dict(meta,rc=1))}))
    rejection('audit stream','streams',lambda:check(changes={'stderr.txt':b'error'}))
    rejection('request content','audit request',lambda:check(changes={'request.txt':shell+b' '}))
    rejection('log bytes','digest',lambda:check(changes={'meta.json':encode(dict(meta,request_sha256='f'*64))}))
receive()
if sys.platform=='win32':
    class Counters(ctypes.Structure):
        _fields_=[('cb',ctypes.c_ulong),('faults',ctypes.c_ulong)]+[(k,ctypes.c_size_t) for k in ('peak','rss','a','b','c','d','e','f')]
    counters=Counters()
    counters.cb=ctypes.sizeof(counters)
    kernel=ctypes.windll.kernel32
    kernel.GetCurrentProcess.restype=ctypes.c_void_p
    handle=ctypes.c_void_p(kernel.GetCurrentProcess())
    ok=ctypes.windll.psapi.GetProcessMemoryInfo(handle,ctypes.byref(counters),counters.cb)
    print('own peak working set bytes',counters.peak if ok else 'unavailable')
for key in ref:raw(key)
print('total synthetic seconds',time.perf_counter()-start)
print('RESULT: PASS')
