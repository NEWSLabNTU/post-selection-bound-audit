"""Pure PC exercise. No network, stage grant, production root or file operations."""
from pathlib import Path,PurePosixPath
import contextlib,io,stat,hashlib,sys,types,re,json,struct
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
def load(p,h):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
assert not sys.flags.optimize
d=load(D/'desk33.py','053f4793b80770ca31a5f3fbf5ec3a0e199da1331870deff45e29e07a030f94e')
h=load(D/'host33.py',d.BODY)
a=load(d.K/'own33.py',d.PROGRAM)
w=load(D/'witness13.py',d.CHECK)
trans=load(d.B/'ssh_log.py',d.SSH)
sample=dict(issue=d.ISSUE,program=d.PROGRAM,outer=d.BODY,grant=d.H(b'PC fixture only'),
            analysis=w.ANALYSIS,item13=w.OWNER,truth_join=False,root_proof=d.PROOF)
payload=d.render(sample)
assert not (trans.DENY.search(payload.decode()) or trans.RM.search(payload.decode()))
assert b'\r' not in payload and payload.count(b'WF33_END')==2
print('PC_SYNTHETIC_ONLY',len(payload),'bytes. Embedded program syntax and SSH filter OK.')
rejections=[]
def rejects(name,f):
    try:f()
    except (ValueError,FileExistsError,KeyError):rejections.append(name)
    else:raise AssertionError(name)
folders={}
files={}
class Sink(io.BytesIO):
    def __init__(self,p):
        super().__init__()
        self.p=p
    def fileno(self):return 33
    def flush(self):
        files[self.p]=self.getvalue()
        super().flush()
class Virtual(PurePosixPath):
    def mkdir(self,mode):
        assert mode==0o700
        if self in folders:raise FileExistsError('locked')
        folders[self]=len(folders)+1
    def lstat(self):
        assert self in folders or self in files
        return NS(st_mode=(stat.S_IFDIR|0o700) if self in folders else (stat.S_IFREG|0o600),
                  st_dev=2065,st_uid=1000090,st_nlink=1,st_ino=folders.get(self,123))
    stat=lstat
    def resolve(self,strict):return self
    def open(self,op):
        assert op=='xb' and self.parent in folders
        if self in files:raise FileExistsError('used')
        return Sink(self)
    def read_bytes(self):return files[self]
    def is_dir(self):return self in folders
    def is_symlink(self):return False
h.ROOT=Virtual(d.ROOT)
def reset():
    files.clear()
    folders.clear()
    folders[h.ROOT.parent]=1
sys.modules['resource']=NS(RLIMIT_CORE=1,setrlimit=lambda *args:None)
a.sys=h.sys=NS(platform='linux',flags=NS(isolated=1,dont_write_bytecode=1,no_site=1,optimize=0))
a.os=h.os=NS(umask=lambda x:None,getuid=lambda:1000090,geteuid=lambda:1000090,
             environ={'CUDA_VISIBLE_DEVICES':''},fsync=lambda x:None,
             O_RDONLY=1,O_DIRECTORY=2,O_NOFOLLOW=4,open=lambda p,m:33,close=lambda fd:None)
a.socket=h.socket=NS(gethostname=lambda:'newslab-server-241')
data={}
def arrays(keys,spec):
    blob=b''; rows=[]
    for name,(tp,shape) in sorted(spec.items()):
        rows.append(dict(key=name,dtype=tp,shape=shape,offset=len(blob)))
        val=1 if name=='sd' else 0
        blob+=struct.pack('<'+dict(int8='b',float64='d',float32='f')[tp],val)*a.math.prod(shape)
    data[keys[0]]=a.pack(dict(arrays=rows,bin_sha256=a.sha(blob),byte_order='little'))
    data[keys[1]]=blob
    return a.sha(blob)
for s,p in a.GROUPS:
    keys=a.names(s,p)
    chosen=dict(T=None if p=='H_cv' else 1000,tau=0.,grid=1)
    final=dict(chosen=chosen,candidates=[chosen])
    if p!='H_cv':
        f={'P_del':43,'G_direct':111}[p]
        final['standardizer_file_sha256']=arrays(keys[1:3],dict(mean=('float64',[f]),sd=('float64',[f]),mask=('int8',[f])))
        final['standardizer_sha256']=a.sha(struct.pack('<d',0)*f+struct.pack('<d',1)*f+b'\0'*f)
        weights={}
        for layer,n,shape in ((0,f,[f]),(1,64,[64,f]),(3,32,[32,64]),(5,1,[1,32])):
            weights[f'net.{layer}.bias']=('float32',[n])
            weights[f'net.{layer}.weight']=('float32',shape)
        final['weights_file_sha256']=arrays(keys[3:],weights)
        final['final_seed']=s*100+55
    data[keys[0]]=a.pack(dict(final=final))
man={k:dict(bytes=len(v),sha256=a.sha(v)) for k,v in data.items()}
man['report_P7.json']=dict(sha256=a.P7)
data[a.MAN]=a.pack(man)
opens=[]
def take():
    assert h.ROOT/'custody_before'/'reserved.json' in files and not opens
    opens.append(34)
    return data.copy()
a._read34=take
reset()
rejects('wrong history',lambda:h.run(a,sample))
assert h.ROOT/'custody_before'/'STOP' in files and opens==[34]
rejects('stopped root',lambda:h.run(a,sample))
reset()
opens.clear()
# Fixture-only anchors, in memory. No on-disk substitutions.
a.ANCHORS={k:a.sha(data[k]) for k in a.ANCHORS}
for key in ('issue','item13','program','truth_join'):
    rejects(key,lambda:h.run(a,dict(sample,**{key:True})))
assert len(folders)==1 and not opens
out=io.StringIO()
with contextlib.redirect_stdout(out):h.run(a,sample)
raw=out.getvalue().encode()
result=d.checked(raw,sample)
assert len(files)==3 and opens==[34] and a.sha(files[h.ROOT/'custody_before'/'receipt.json'])==result['receipt_sha']
assert 'entries' not in result and b'selection/' not in raw
rejects('reuse',lambda:h.run(a,sample))
rejects('different grant',lambda:d.checked(raw,dict(sample,grant=d.H(b'other'))))
rejects('extra output',lambda:d.checked(raw+b'\n',sample))
for k,v in (('root','other'),('lock_sha','1'*64),('done_sha','f'*64),('custody_id',result['root_id']),('status','STOP'),('fields',0)):
    rejects(k,lambda:d.checked(d.pack(dict(result,**{k:v}))+b'\n',sample))
print('Synthetic host.run + collect + verify + desk.checked. One lock, one synthetic 34 batch, 9 groups, three virtual files.')
print(len(rejections),'refusals',','.join(rejections))
print('No actual permit, stage, Linux filesystem, SSH or access to data.')
