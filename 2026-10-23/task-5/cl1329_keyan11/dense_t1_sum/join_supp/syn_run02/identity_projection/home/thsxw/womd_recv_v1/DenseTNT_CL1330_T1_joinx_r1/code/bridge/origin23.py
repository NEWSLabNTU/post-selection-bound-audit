"""B3 adapter only, no main. All public bindings are digests. The 118
custodian opens its own 08 package only after the ordinary source grant."""
import os,sys,stat,json,threading,importlib.util
from contextlib import contextmanager
from types import SimpleNamespace as NS
from .transfer import need,pinned,SEEDS,N,sha
from .origin import VOL,data,document
from .lineage22 import RUN,proof_hash
from .source22 import LocalSource

KIT='720d678c69a792cc855524be7e36250b78eec7e5f2d4404ed501501810b716e8'
REVIEW='4f39d194623615e9a8559084295a04e895c133853eb9eb65592be8e9149fd90b'
ARM='75be5068283e6edde3ad8033b8f0d3d01e22ead8a192f892e1c4d29921cddbc5'
WAIT='a9c3653ae49baabb50228647ad8dcc935d57a854a0f9bac16a2a4c6a65d25124'
LOCAL='67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
PROFILES={'whole':LOCAL,'split':LOCAL,
 'sealed':'222ec171712be3f3e2735fc123014958edb9d7b87ab5c33e9b3c169d99e1d55d',
 'compact':'6da2eb7be411cbe05765dfdb05d16c0dd7c4363fd48cab9ac8ef2d81bb645c64'}
S=SEEDS[2]
R=VOL/'CL1323_dense_07_08'
Q=VOL/RUN[2]
def profile(e):
    ref=e['relay']
    need(set(ref)=={'kit','review','branch','accepted07','choice','issue.intent','accepted08','catalogue'})
    need((ref['kit'],ref['review'])==(KIT,REVIEW))
    for n in ('accepted07','choice','issue.intent','accepted08'):pinned(ref[n])
    name=ref['branch']
    need(e['manifest']==PROFILES[name] and e['seed']==S and e['id']==RUN[2])
    if e['manifest']==LOCAL:
        need(e['storage']=='local' and ref['catalogue'] is None)
    else:
        need(e['storage']=='full60')
        pinned(ref['catalogue'])
    return name
def private(p):
    st=p.lstat()
    need(p.resolve(strict=True)==p and st.st_uid==os.getuid() and stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700)
    return [st.st_dev,st.st_ino]
def admin(line):
    """118 only, prior to seed 06 source access. No status substitution."""
    seven,eight=[line['seeds'][str(s)] for s in SEEDS[1:]]
    name=profile(eight);ref=eight['relay']
    d=R/'evidence'
    private(R);private(d)
    data(R/'KIT.json',KIT)
    need(data(d/'rc')==b'0\n' and data(d/'end').strip() and not os.path.lexists(d/'HOLD'))
    def ev(n,h=None):
        z=document(d/n,h or ref[n])
        need(z['kit']==KIT and z['review']==REVIEW)
        return z
    need(ev('armed',ARM)['owner']=='68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0')
    need(ev('waiting07',WAIT)['start']==seven['start'])
    prior=ev('accepted07')
    choice=ev('choice');intent=ev('issue.intent');last=ev('accepted08')
    need(prior['prior']==choice['prior']==last['prior']==eight['previous'])
    need(last['outer_rc']==0 and name==intent['branch']==choice['branch'])
    need(last['evidence']['catalogue']==ref['catalogue'])
    need(intent['manifest']==choice['manifest']==eight['manifest'])
    need(intent['route']==eight['ticket_route'] and intent['assignment']==eight['assignment'])
    for n in ('ticket','registry','binding'):need(intent[n]==eight[n])
    need(prior['b2next']==intent['b2']==last['evidence']['b2'])
    for seed,obj in ((seven,prior),(eight,last)):
        z=obj['evidence']
        for k in ('ticket','binding','registry','manifest','start','complete','provenance'):need(z[k]==seed[k])
        need(z['close']==seed['close_result'] and z['outer']==seed['outer_exit'] and z['route']==seed['ticket_route'])
        need([x['rc'] for x in z['exits']]==[0,0,0] and z['b2']['build']==seed['B2_build'])
    need(private(Q)==eight['roots'][1])
    if name in ('sealed','compact'):need(not os.path.lexists(Q/'all/b3.once'))

def original_keeper(e):
    """No import from a remote mount. Verify the original installed 118
    keeper modules against their exact B1 bytes before entering the custodian."""
    need(profile(e) in ('sealed','compact') and private(Q)==e['roots'][1])
    pkg=Q/'package';private(pkg)
    pins=document(pkg/'MANIFEST.B1',e['manifest'])
    names=('batch08','full60','keeper22')
    need(len(pins)==21 and all(n not in sys.modules for n in names))
    for n in names:
        p=pkg/(n+'.py')
        st=p.lstat()
        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1 and stat.S_IMODE(st.st_mode)==0o600)
        data(p,pins[p.name])
    saved=list(sys.path)
    try:
        for n in names:
            p=pkg/(n+'.py')
            spec=importlib.util.spec_from_file_location(n,p)
            mod=importlib.util.module_from_spec(spec)
            sys.modules[n]=mod
            spec.loader.exec_module(mod)
            need(mod.__file__==str(p) and data(p,pins[p.name]))
        need(mod.BASE==Q and mod.PY==sys.executable and mod.S==S)
        return mod
    finally:
        sys.path[:]=saved

class ArchiveSource(LocalSource):
    """Same physical inspector, source order and R9 sink. The only second
    thread is a bounded anonymous pipe from the approved 118 decryptor."""
    def separate_r9_authority(self,m,receiver):
        need(self.m.seed==S and receiver is self and not hasattr(self,'thread'))
        need(super().separate_r9_authority(m,receiver) is True)
        e=self.anchor['lineage']['seeds'][str(S)]
        self.e=e
        keeper=original_keeper(e)
        self.lease=False
        self.sent=self.got=0
        self.done=None
        rd,wr=os.pipe()
        self.input=os.fdopen(rd,'rb')
        def send(offset,block):
            need(self.lease and offset==self.sent and len(block)%5845==0)
            need(self.sent+len(block)<=N*5845 and dst.write(block)==len(block))
            self.sent+=len(block)
            return len(block)
        def produce():
            nonlocal dst
            with os.fdopen(wr,'wb') as dst:
                self.done=keeper.b3_once(self,e['ticket'],e['close_result'],e['relay']['catalogue'],send)
        dst=None
        self.thread=threading.Thread(target=produce)
        self.thread.start()
        return True
    def verified_118_b3_lease(self,tag,s,th,close,cat):
        need(not self.lease and (tag,s,th,close,cat)==(RUN[2],S,self.e['ticket'],self.e['close_result'],self.close['catalogue']))
        need(self.cap.role=='B3-source' and self.cap.current==S and self.cap.ch is self.pipe)
        need(self.anchor==self.cap.anchor and all((k,S) in self.cap.claimed for k in ('producer-evidence-and-source-lease','export')))
        need(self.cap.verified_origin(self.anchor) is True)
        self.lease=True
        return True
    @contextmanager
    def locked_source(self,u):
        need(self.got==5845*u.start and u.source==(RUN[2],1))
        end=self.got+5845*u.count
        def take(n):
            if n==1:
                need(self.got==end)
                return b''
            need(n==5845 and self.got+n<=end)
            z=self.input.read(n)
            need(len(z)==n)
            self.got+=n
            self.ids.update(z[5813:])
            return z
        yield NS(read=take)
        need(self.got==end)
    def confirm_global(self,m,full,r9):
        need(self.input.read(1)==b'')
        self.thread.join()
        need(self.lease and self.done==(N*5845,full) and self.sent==self.got==N*5845)
        need(self.validate_whole_roots(m))
        return super().confirm_global(m,full,r9)
    def transfer(self):
        try:return super().transfer()
        finally:
            if hasattr(self,'input'):self.input.close()
            if hasattr(self,'thread') and self.thread.ident is not None:self.thread.join()
