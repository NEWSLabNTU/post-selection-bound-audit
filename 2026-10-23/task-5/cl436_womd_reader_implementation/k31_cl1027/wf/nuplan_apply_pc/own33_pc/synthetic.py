"""PC synthetic only. All 241 file operations, credentials and seals are simulated in memory."""
import hashlib, io, json, os, stat, sys, types
from pathlib import Path
from types import SimpleNamespace as NS
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
import numpy as np
import torch
torch.set_num_threads(1)
here=Path(__file__).resolve().parent
ref=here.parent/'ref22'
T=here.parents[4]
V=T/'wayformer_posttraining_ports/policy31'
def sha(b):
    return hashlib.sha256(b).hexdigest()
def source(name,path,h):
    data=path.read_bytes()
    assert sha(data)==h
    m=types.ModuleType(name)
    m.__package__=name.rpartition('.')[0]
    sys.modules[name]=m
    exec(compile(data,str(path),'exec'),vars(m))
    return m
assert not sys.flags.optimize
program='8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b'
A=source('own33',here/'own33.py',program)
cat=(here.parent/'WF241_OWN_BASE_CATALOG.json').read_bytes()
assert sha(cat)==A.PINS['catalog']
c=json.loads(cat)
assert (c['host'],c['root'])==(A.HOST,A.ROOT)
bound={k:v for g in c['learned']+c['hcv'] for k,v in g['files'].items()}
assert len(bound)==len(A.FILES)==33 and set(bound)==set(A.FILES)
assert {k:v for k,v in bound.items() if v}==A.ANCHORS and len(A.ANCHORS)==3
assert c['anchors']['historical_report']['sha256']==A.P7
assert sha((ref/'REF22.tsv').read_bytes())==A.PINS['ref22']
for name in ('wfpc','wfpc.variants_v12'):
    sys.modules[name]=types.ModuleType(name)
source('wfpc.contract',V/'contract.py',c['pc_sources_sha256']['wayformer_posttraining_ports/policy31/contract.py'])
C=source('wfpc.variants_v12.core',V/'variants_v12/core.py',c['pc_sources_sha256']['wayformer_posttraining_ports/policy31/variants_v12/core.py'])
source('pairs241',ref/'pairs241.py','52212af5484f08a172b1dd1340ee6c4beb495a17620840484246d6efa23db776')
R=source('own_final',ref/'own_final.py',A.PINS['consumer'])
pack=A.pack
print('PC_SYNTH_ONLY original pins and C11 paths 33/33 anchors 3/3 PASS')
data={}
for s,p in A.GROUPS:
    paths=R.files(s,p)
    assert paths==A.names(s,p)
    ch=dict(T=None if p=='H_cv' else 1000,tau=['-Infinity',0.0,'Infinity'][s-20261006],grid=[11,12,1][s-20261006])
    final=dict(chosen=ch,candidates=[ch])
    if p!='H_cv':
        n=R.DIMS[p]
        sd=np.ones(n)
        sd[0]=0
        std=C.Standardizer(np.arange(n,dtype=float),sd,sd<1e-6)
        final.update(standardizer_sha256=std.digest(),final_seed=C.derived_seed(s,C.FINAL_A,5))
        for part,ix,arr in [('standardizer',1,dict(mean=std.mean,sd=sd,mask=std.mask.astype(np.int8))),
                           ('weights',3,{k:t.numpy() for k,t in C.make_net(n,s).state_dict().items()})]:
            buf=b''
            rows=[]
            for k,t in sorted(arr.items()):
                rows.append(dict(key=k,shape=list(t.shape),offset=len(buf),dtype=str(t.dtype)))
                buf+=t.tobytes()
            data[paths[ix+1]]=buf
            data[paths[ix]]=pack(dict(byte_order='little',arrays=rows,bin_sha256=sha(buf)))
            final[part+'_file_sha256']=sha(buf)
    data[paths[0]]=pack(dict(final=final,nested='not used'))
def wrap(d):
    man={k:dict(bytes=len(b),sha256=sha(b)) for k,b in d.items()}
    man['report_P7.json']=dict(bytes=1,sha256=A.P7)
    man['unrelated']=dict(bytes=1,sha256='1'*64)
    return dict(d,**{A.MAN:pack(man)})
files=wrap(data)
kw=dict(owner_sha=sha(b'fake owner'),permit_sha=sha(b'fake permit'),program_sha=program)
req=A.request(**kw)
rejections=[]
def refuse(name,f):
    try:f()
    except (ValueError,KeyError,RuntimeError):
        rejections.append(name)
        return
    raise AssertionError(name)
def inspect(d):
    return A._inspect(d,req,sha(b'fake lock'),1)
refuse('fake_history_with_real_pins',lambda:inspect(files))
# The test's private, in-memory module only. No production switch or file changes.
A.ANCHORS={k:sha(data[k]) for k in A.ANCHORS}
class Fake:
    O_RDONLY,O_DIRECTORY,O_NOFOLLOW,O_NONBLOCK=0,1,2,4
    def __init__(self):
        self.nodes={}
        self.read=[]
        self.fds=0
        self.claimed=False
        self.sealed=None
    def claim_first(self,q):
        A.need(not self.claimed and req==q)
        self.claimed=True
        return sha(b'fake lock')
    def seal_first(self,l,b):
        A.need(self.claimed and not self.sealed and l==sha(b'fake lock'))
        self.sealed=b
        return sha(b)
    def getuid(self):return 1000090
    geteuid=getuid
    def open(self,k,flags,dir_fd=None):
        assert self.claimed and flags in (3,6)
        p='' if dir_fd is None else self.nodes[dir_fd]+'/'+k
        if flags==6:
            assert p.startswith(A.ROOT+'/')
            key=p[len(A.ROOT)+1:]
            assert key in files and key not in self.read
            self.read.append(key)
        self.fds+=1
        self.nodes[self.fds]=p
        return self.fds
    def close(self,fd):del self.nodes[fd]
    def fdopen(self,fd,mode,closefd):
        assert mode=='rb' and not closefd
        return io.BytesIO(files[self.nodes[fd][len(A.ROOT)+1:]])
    def fstat(self,fd):
        return NS(st_mode=stat.S_IFREG,st_dev=1,st_ino=fd,st_size=len(self.fdopen(fd,'rb',False).getvalue()),st_mtime_ns=1,st_ctime_ns=1)
    def stat(self,n,dir_fd,follow_symlinks):
        assert not follow_symlinks
        return self.fstat(next(fd for fd,path in self.nodes.items() if path==self.nodes[dir_fd]+'/'+n))
f=Fake()
A.os=f
A.sys=NS(platform='linux')
A.socket=NS(gethostname=lambda:A.HOST)
lock,h=A.collect(f,**kw)
assert not f.nodes and tuple(f.read)==(A.MAN,*A.FILES)
refuse('reuse',lambda:A.collect(f,**kw))
assert len(f.read)==34
auth=dict(**kw,lock_sha=lock,receipt_sha=h)
groups=A.verify(f.sealed,**auth)
doc=A.parse(f.sealed)
assert len(groups)==9 and sum(x['basis']=='observed now' for x in doc['entries'].values())==30
for (s,p),(b,digest) in groups.items():
    packet={k:data[k] for k in R.files(s,p)}
    model=R.load_final(s,p,digest,dict(packet,manifest=b),C)
    assert digest==model.source
print('PASS mocked exclusive service and 34 one-time opens, no enumeration or report, 9/9 REF22 groups, 12 sidecars, current=30')
for name in auth:
    refuse('wrong_'+name,lambda:A.verify(f.sealed,**dict(auth,**{name:'d'*64})))
other=A.parse(f.sealed)
other['groups'].reverse()
x=pack(other)
refuse('reordered_groups',lambda:A.verify(x,**dict(auth,receipt_sha=sha(x))))
def change(key,fn):
    d=dict(data)
    x=A.parse(d[key])
    fn(x)
    d[key]=pack(x)
    return wrap(d)
sel,st,sb,wt,wb=R.files(20261006,'P_del')
refuse('missing',lambda:inspect({k:v for k,v in files.items() if k!=wb}))
refuse('manifest_bytes',lambda:inspect(dict(files,**{wb:files[wb]+b'x'})))
refuse('extra_file',lambda:inspect(dict(files,other=b'x')))
refuse('wrong_sidecar',lambda:inspect(change(st,lambda x:x['arrays'][0].update(offset=1))))
refuse('wrong_bin',lambda:inspect(wrap(dict(data,**{wb:data[wb][::-1]}))))
refuse('wrong_std',lambda:inspect(change(sel,lambda x:x['final'].update(standardizer_sha256='f'*64))))
refuse('wrong_seed',lambda:inspect(change(sel,lambda x:x['final'].update(final_seed=1))))
refuse('choice',lambda:inspect(change(sel,lambda x:x['final']['chosen'].update(grid=8))))
refuse('historical',lambda:inspect(wrap(dict(data,**{next(iter(A.ANCHORS)):data[next(iter(A.ANCHORS))]+b' '}))))
man=A.parse(files[A.MAN])
man['report_P7.json']['sha256']='a'*64
refuse('P7_witness',lambda:inspect(dict(files,**{A.MAN:pack(man)})))
print('PASS',len(rejections),'rejections',','.join(rejections))
print('No site, permit, actual first lock, signature, sealed object, result, or model forward.')
