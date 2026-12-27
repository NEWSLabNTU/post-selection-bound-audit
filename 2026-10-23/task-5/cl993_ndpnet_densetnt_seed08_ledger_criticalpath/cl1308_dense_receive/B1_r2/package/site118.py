"""Conditional B1/B2 entry for 118. Separate trusted parents own permissions, input manifests,
actual attestation, aggregate quotas and output descriptors. No startup, cache rewrite or B3."""
import gzip,hashlib,sqlite3,pickle,sys,os,stat,importlib
from pathlib import Path
from types import SimpleNamespace
from contextlib import contextmanager
from cl1306_keyan10.dense import b12,stream,storage
from cl1306_keyan10.dense.b12 import ok,h,SEEDS,WEIGHTS,DEVICES
PY='/home/thsxw/cl820/cl823/venv/bin/python'
BASE=Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202')
NATIVE=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
PACKS=Path('/mnt/renegade/ndpnet_densetnt_dense_packs_20261202')
MODEL={s:BASE/('formal_20261008_gpu0' if s==20261008 else 'serial_20261006_20261007')/('formal_%d'%s)/'last.pt' for s in SEEDS}
DENSE_INPUT='96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11'
def checked(root,p):
    ok(p.resolve(strict=True)==p and root in p.parents and p.is_file());return p
def file_sha(p):
    d=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):d.update(b)
    return d.hexdigest()
def expected(r,i):
    a=r['roster'];b=r['outside'];n=len(a)-1
    if i==0:return 'S0',a,None,None
    if i<=n:j=i;k='D:%d'%j;new=None
    elif i<=n*(1+len(b)):
        j,l=divmod(i-n-1,len(b));j+=1;k='R:%d:%d'%(j,l);new=b[l]
    else:
        j=i-n*(1+len(b));ok(1<=j<=n);k='O:%d'%j;new=a[j]
    return k,a[:j]+a[j+1:]+([] if new is None else [new]),a[j],new
class Common:
    def __init__(self,control,seed,card,domain):
        ok(sys.executable==PY and sys.dont_write_bytecode and not sys.flags.optimize)
        ok(card in DEVICES and seed in SEEDS and os.environ['CUDA_VISIBLE_DEVICES']==card)
        ok(control.validated_exclusive_process(domain,seed,card) is True)
        self.control,self.seed,self.card,self.domain=control,seed,card,domain
        self.modules=control.locked_modules()
        torch,np,e=self.modules
        ok(file_sha(Path(e.__file__))==b12.ENTRY and e.WINDOWS_SHA==b12.WINDOWS)
        ok(file_sha(Path(sys.modules[e.actions.__module__].__file__))==b12.GENERATOR)
        ok(control.source_context(e.ENTRY,e.SOURCES,domain) is True)
        self.loaded=False
    def __getattr__(self,k):return getattr(self.control,k)
    def locked_modules(self):return self.modules
    def checkpoint(self,s):
        ok(self.seed==s and not self.loaded);self.loaded=True
        p=checked(BASE,MODEL[s]);b=p.read_bytes();ok(h(b)==WEIGHTS[s])
        return p,b
    def live_environment(self,when,domain,card):
        t=self.modules[0]
        ok(card==self.card and domain==self.domain and t.get_num_threads()==1)
        ok(t.get_float32_matmul_precision()=='highest' and not t.backends.cuda.matmul.allow_tf32)
        ok(not t.backends.cudnn.allow_tf32 and not t.backends.cudnn.benchmark)
        if when!='forward':
            return self.control.live_environment(when,domain,card)
        return os.environ.get('CUDA_VISIBLE_DEVICES')==card and t.cuda.current_device()==0
    def confirm_history_inputs(self,item,domain):
        np=self.modules[1]
        ok(domain==self.domain and not np.any(item['labels']) and not np.any(item['labels_is_valid']))
        return self.control.confirm_history_inputs(item,domain)
class Main(Common):
    def __init__(self,ctrl,s,c):
        super().__init__(ctrl,s,c,'B1')
        self.original=checked(NATIVE,NATIVE/'windows.jsonl').read_bytes()
        self.windows=b12.layout(self.original)
        self.pending=None
    def history_only(self,r):
        path=checked(NATIVE,NATIVE/r['payload'])
        raw=gzip.decompress(path.read_bytes())
        ok(h(raw)==r['payload_sha256'])
        return raw
    def compare_physical(self,i,j,k,a,old,new):
        return expected(self.windows[i][1],j)==(k,list(a),old,new)
    def bind_pending_hash(self,s,c,i,k,n,d):
        ok(self.pending is None and (s,c)==(self.seed,self.card))
        self.pending=(s,c,i,k,n,d);return True
    def match_and_record(self,assignment,s,i,k,n,c,d,hx):
        ok(self.pending==(s,c,i,k,n,hx))
        ok(self.control.match_and_record(assignment,s,i,k,n,c,d,hx) is True)
        self.pending=None;return True
class Training(Common):
    def __init__(self,ctrl,s,c):
        super().__init__(ctrl,s,c,'B2')
        self.order=tuple(ctrl.training_projection_keys_only(s))
        ok(len(self.order)==len(set(self.order))==36854)
        self.roots=tuple(dict.fromkeys(q[0] for q in self.order))
        ok(len(self.roots)==100 and self.roots==tuple(ctrl.authenticated_root_roster(s)))
        self.used=set()
    def check_training_member(self,k,i):return k==self.order[i]
    def bound_training_input_modules(self,s):
        ok(s==self.seed)
        D=self.control.training_input_module()
        ok(file_sha(Path(D.__file__))==DENSE_INPUT)
        return D,self
    @contextmanager
    def open_bound_inference_only(self,root):
        ok(root in self.roots and root not in self.used and str(root)==Path(str(root)).name)
        self.used.add(root)
        p=checked(PACKS,PACKS/(str(root)+'.sqlite'))
        ok(self.control.bound_original_training_pack(root,p) is True)
        db=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
        try:
            db.execute('PRAGMA query_only=ON')
            row=db.execute('SELECT goals FROM metadata').fetchall()
            ok(len(row)==1)
            goals=pickle.loads(row[0][0])
            seq=tuple((a,b) for r,a,b in self.order if r==root)
            yield SimpleNamespace(connection=db,goals=goals,designated_sdc_in_order=lambda:iter(seq))
        finally:db.close()
def main_ledger(control,seed,card):
    env=Main(control,seed,card)
    return b12.b1(env,seed,card,env.original)
def training_predictions(control,seed,card):
    return b12.b2_forward(stream.B2(Training(control,seed,card)),seed,card)
def training_table(separate_control,seed):
    return b12.b2_table(stream.B2(separate_control),seed)
def receive(site,seed,original,ticket,receipts):
    return stream.b1_close(site,seed,original,ticket.items,ticket.assignment,ticket.fds,ticket.roots,receipts,ticket.wave)
