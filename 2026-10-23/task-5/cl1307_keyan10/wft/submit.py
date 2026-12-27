"""142 WF-T single-use entry. Only the original operator may invoke, after PC release.
The PC verifies the signed order, payload and this program before transfer. An SHA
or a local file cannot sign or authorize anything. Never retry an uncertain start."""
from pathlib import Path
import contextlib, datetime as dt, hashlib, importlib, json, os, re, resource, stat, sys, time, socket
ROOT=Path('/tmp3/thsxw_wf/womd_v1')
APP=ROOT/'wft_cl1307_entry'
RUN='WF-T-CL1307-a01'
SEEDS=(20261006,20261007,20261008)
def need(b):
    if not b: raise RuntimeError("WF_T_HOLD")
def H(b):return hashlib.sha256(b).hexdigest()
def wire(o):return (json.dumps(o,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def regular(p):
    a=p.lstat()
    need(stat.S_ISREG(a.st_mode) and p.resolve(strict=True)==p and a.st_size>0)
    return (a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns)
def sync(d):
    fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
    sync(p.parent)
def utc():return dt.datetime.now(dt.timezone.utc).isoformat()
class Owner:
    def __init__(self,orig,flags):
        self.o=orig;self.flags=flags;self.claimed=False;self.out=False
        self.loaded={};self.pairs=[];self.done=None
        self.sizes=json.loads((APP/'roots.json').read_bytes())
    def verified_session(self,job):
        return job=='TRAIN' and not self.claimed and self.flags['run']==RUN
    def claim_one_training_session(self,seeds,shards,repeat200):
        need(not self.claimed and seeds==SEEDS and repeat200 and shards==H((APP/'TRAIN_SHARDS_v1.txt').read_bytes()))
        self.claimed=True
        self.root_tsv=(APP/'ROOTS.tsv').read_bytes()
        self.root_record_bytes=self.o.ROOT_RECORD.read_bytes()
        self.acceptance_basis_bytes=self.o.ACCEPTANCE.read_bytes()
        import torch
        need(torch.cuda.is_available() and torch.cuda.device_count()==1)
        props=torch.cuda.get_device_properties(0)
        need('A100' in props.name and os.environ['CUDA_VISIBLE_DEVICES']==self.o.MIG)
        self.flags.update(device=props.name,total_memory=int(props.total_memory),visible=self.o.MIG,
                          torch=str(torch.__version__),cuda=torch.version.cuda,cudnn=torch.backends.cudnn.version())
        return True
    def pinned_cl254_modules(self):
        return tuple(importlib.import_module(n) for n in ['cl254_core','cl131.cache_build','cl243_core','cl240_core'])
    def verified_p6_code(self,stage):
        need(self.claimed and stage=='TRAIN')
        return importlib.import_module('ref_xy30'),importlib.import_module('wfledger.adapter')
    def manifest(self,seed):
        need(seed in SEEDS)
        return (APP/('P6_%d.json'%seed)).read_bytes()
    def verified_context(self,job,s,pins):
        return self.claimed and job=='TRAIN' and s==SEEDS[len(self.loaded)] and pins==self.o.PINS[s]
    def verify_live_model(self,job,s,m):
        need(self.verified_context(job,s,self.o.PINS[s]))
        need(m['epoch']==150 and m['model']=='Wayformer')
        for k in ('config','source','checkpoint'):need(m[k+'_sha256']==self.o.PINS[s][k])
        self.loaded[s]=m.copy()
        return self.live_guard(s)
    def live_guard(self,s):
        import torch
        return (s in self.loaded and self.flags['pid']==os.getpid() and
            os.environ.get('CUDA_VISIBLE_DEVICES')==self.o.MIG and
            torch.get_float32_matmul_precision()=='highest' and torch.are_deterministic_algorithms_enabled()
            and torch.backends.cudnn.deterministic and not torch.backends.cudnn.benchmark)
    def attest_readonly_pair(self,i,h,hsha,s,ssha):
        need(i==len(self.pairs) and i<100)
        p,q=Path(h),Path(s)
        d=p.parent/'DONE_LZF.json'
        z=self.sizes[p.parent.name]
        need(z['id_sha']==ssha and regular(p)[2]==z['bytes'])
        need(regular(d) and regular(q))
        raw=d.read_bytes()
        need(H(raw)==z['done_sha'] and json.loads(raw)['h5_sha256']==hsha)
        # P10 already compared content digests. No full H5 scan. Inputs are opened
        # read-only by the bound loader. The operator confirms a stable source.
        self.pairs.append([(a,regular(a)) for a in (p,q,d)])
        return True
    def intact(self):
        need(len(self.pairs)==100 and all(regular(p)==before for group in self.pairs for p,before in group))
    @contextlib.contextmanager
    def single_private_output(self):
        self.intact()
        need(not self.out and all(self.live_guard(s) for s in SEEDS))
        self.out=True
        d=self.o.DEST
        d.mkdir(mode=0o700);sync(d.parent)
        fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            yield fd
            os.fsync(fd)
        finally:os.close(fd)
    def confirm_closed_training_only(self,seeds,hashes):
        self.intact()
        need(self.out and seeds==SEEDS and self.done is None and
          set(hashes)=={'RECORDS.npz','GATE_VALUES.json','SEALED_SHA256SUMS.txt'})
        need(all(re.fullmatch('[0-9a-f]{64}',v) for v in hashes.values()))
        self.done=hashes.copy()
        return True
    def lock_incomplete(self):self.done=None
def run():
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(len(sys.argv)==3 and Path(__file__).resolve()==APP/'submit.py')
    mh,grant=sys.argv[1:]
    need(all(re.fullmatch('[0-9a-f]{64}',s) for s in (mh,grant)))
    manifest=(APP/'FILES.json').read_bytes()
    need(H(manifest)==mh)
    files=json.loads(manifest)
    for rel,h in files.items():
        p=APP/rel
        need(APP in p.resolve().parents and regular(p) and H(p.read_bytes())==h)
    need('submit.py' in files and ROOT.resolve()==ROOT)
    flags=dict(run=RUN,manifest=mh,owner_record=grant,started=utc(),host=socket.gethostname(),
               pid=os.getpid(),exe=sys.executable,python=sys.version,interpreter_sha=H(Path(sys.executable).read_bytes()))
    put(ROOT/(RUN+'.intent'),wire(flags))
    sys.path.insert(0,str(APP))
    from bound_origin import origin
    need(not os.path.lexists(origin.DEST))
    owner=Owner(origin,flags)
    public=origin.private(owner)
    need(set(public)=={'counts','v0','sha256'} and public['sha256']==owner.done)
    need(len(public['counts'])==100 and set(owner.loaded)==set(SEEDS))
    import torch
    # Operational evidence stays with execution. No data-dependent intermediate logs.
    libs=sorted({x.split()[-1] for x in Path('/proc/self/maps').read_text().splitlines()
        if '.so' in x and any(a in x for a in ('cuda','cublas','cudnn','libtorch','hdf5'))})
    flags.update(finished=utc(),identities=owner.loaded,peak_alloc=torch.cuda.max_memory_allocated(),
                 peak_reserved=torch.cuda.max_memory_reserved(),loaded_libraries=libs,
                 readback=False,artifact_sha256=owner.done)
    put(ROOT/(RUN+'.administrative.json'),wire(flags))
    return wire(public)
if __name__=='__main__':
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    out=os.dup(1)
    with open(os.devnull,'wb') as null:
        for fd in (1,2):os.dup2(null.fileno(),fd)
    try:
        b=run()
        with os.fdopen(out,'wb') as f:need(f.write(b)==len(b));f.flush()
    except BaseException:os._exit(41)
    os._exit(0)
