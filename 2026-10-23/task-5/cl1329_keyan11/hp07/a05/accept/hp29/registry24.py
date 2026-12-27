"""HP07-a05 host coordinator, invoked only by the original authenticated parent.
The coordinator owns the slot, not the guest. No CLI, fallback, service or re-entry.
Origin and CL253 are distinct pinned in-process callers of this registry. The
common uid is NOT a technical guarantee of independent counting.
"""
import hashlib,json,os,stat,time,socket
from pathlib import Path
from types import SimpleNamespace as NS

BASE=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
RUN='HP07-a05'
PC='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
ORIGIN='01a26fb4-fe0d-71a1-9379-297cee1e1da9'
COMBO='01a27480-fcd3-7771-b726-fc95ee4377f5'
PROJ='84d627d5fad7cf02db472e877afe595dec3a010e0482dc37e516515a84ce6a1b'
REVIEW='5b3ad61e5e20a34ad6e096e5641a62a6bd5c2a0ecc88bf5dd937b3de20dc8668'
GRANT='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
MANIFEST='4205355ff4238896948fec31ebf2f8f161ad9190fbdb592888e508239cda7f9d'
PLAN='04e5b98f580ca72dbf0d1cf43039f24a1b28e7655e71a497acd17fec9c130c03'
ORDER=('P','PA','CL253','origin','outer','durable','close')

def need(x):
    if not x:raise RuntimeError('HP07 LOCK')

def sha(b):return hashlib.sha256(b).hexdigest()
def pin(h):
    need(type(h) is str and len(h)==64 and all(x in '0123456789abcdef' for x in h) and int(h,16))
    return h
def encode(o):
    return json.dumps(o,sort_keys=True,ensure_ascii=True,allow_nan=False,
                      separators=(',',':'),default=vars).encode('ascii')

class Registry:
    def __init__(self,plan,release_pin,scheduling_pin,expires_ns):
        need(sha(plan)==PLAN and type(expires_ns) is int and time.time_ns()<expires_ns)
        self.expiry=expires_ns
        self.base=dict(run=RUN,grant=GRANT)
        self.plan=plan
        self.identity=dict(parent=os.getpid(),coord=PC,release=pin(release_pin),
                           schedule=pin(scheduling_pin),expires_ns=expires_ns)
        self.records={};self.consumed=set();self.fd=None
        self.phase='new'
    def step(self,expected):
        old,self.phase=self.phase,'LOCK'
        need(old==expected and time.time_ns()<self.expiry and os.getpid()==self.identity['parent'])
    def fresh(self):
        need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
        need(BASE.resolve(strict=True)==BASE and BASE.stat().st_uid==os.geteuid())
        need(not os.path.lexists(BASE/(RUN+'.coord')))
        original=BASE/'pair1303_a05'
        if os.path.lexists(original):
            need(original.resolve(strict=True)==original and original.is_dir() and original.stat().st_uid==os.getuid())
            need(not os.path.lexists(original/RUN))
    def check_live_original(self,run,grant,manifest,plan):
        self.step('new')
        need((run,grant,manifest,plan)==(RUN,GRANT,MANIFEST,PLAN))
        self.fresh()
        self.phase='checked'
        return True
    def ready_for_original(self,run,projection,review,origin):
        self.step('checked')
        need((run,projection,review,origin)==(RUN,PROJ,REVIEW,ORIGIN))
        self.phase='ready'
        return True
    def persist(self,role,fields):
        need(ORDER[len(self.records)]==role)
        previous=sha(next(reversed(self.records.values()))) if self.records else self.identity['release']
        data=encode([role,self.identity,previous,fields])
        fd=os.open(role,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_RDWR,0o600,dir_fd=self.fd)
        try:
            need(os.write(fd,data)==len(data))
            os.fchmod(fd,0o400)
            os.fsync(fd);os.fsync(self.fd)
            st=os.fstat(fd)
            need(st.st_nlink==1 and stat.S_ISREG(st.st_mode) and st.st_size==len(data))
            need(os.pread(fd,len(data)+1,0)==data)
        finally:os.close(fd)
        self.records[role]=data
        return data
    def commit_prefix(self,run,grant,manifest,plan,items):
        self.step('ready')
        need((run,grant,manifest,plan)==(RUN,GRANT,MANIFEST,PLAN))
        import csv,io
        rows=list(csv.DictReader(io.StringIO(self.plan.decode('utf-8-sig')),delimiter='\t'))
        expected=tuple((r['item'],r['phase'],r['historical_bindings'],int(r['members'])) for r in rows)
        need(items==expected and len(items)==18 and len(set(i[0] for i in items))==18)
        self.fresh()
        parent=os.open(BASE,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
        try:
            os.mkdir(RUN+'.coord',0o700,dir_fd=parent)
            os.fsync(parent)
            self.fd=os.open(RUN+'.coord',os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent)
            st=os.fstat(self.fd)
            need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
        finally:os.close(parent)
        fields=dict(self.base,manifest=manifest,plan_sha=plan,entries=items,original_holder=ORIGIN,
                    combo_holder=COMBO,pc=PC,activation=time.time_ns())
        raw=self.persist('P',fields)
        self.p=sha(raw);self.phase='P'
        return raw
    def commit_continuation(self,run,p,a):
        self.step('P')
        need(run==RUN and p==self.p and pin(a)!=p and self.consumed=={'P'})
        self.a=a
        raw=self.persist('PA',dict(self.base,pc=PC,pc_prelog=p,admission_sha256=a))
        self.phase='PA'
        return raw
    def capture_combo(self,run,p,a,combo_holder,pending_sha,rows):
        self.step('PA')
        need((run,p,a,combo_holder)==(RUN,self.p,self.a,COMBO) and len(rows)==3)
        need(self.consumed=={'P','PA'})
        self.pending=pin(pending_sha)
        self.persist('CL253',dict(self.base,executor=COMBO,pc_prelog=p,admission_sha256=a,
                                 pending_sha=self.pending,rows=rows))
        self.phase='witness'
        return True
    def holder_pair(self,p,a,origin,outer):
        self.step('witness')
        need((p,a)==(self.p,self.a) and origin.executor==ORIGIN)
        need(origin.pending_sha==self.pending==outer.proof and outer.bound[1]==a)
        need(outer.exit==0 and outer.original is True and outer.stop<=time.time_ns())
        left,right=self.persist('origin',vars(origin)),self.persist('outer',vars(outer))
        self.phase='attested'
        return left,right
    def receipts(self,run,p,a):
        self.step('attested')
        need((run,p,a)==(RUN,self.p,self.a))
        # Independent original observation has just re-read pending.pc and
        # reconciled its digest to the true wait and CL253. Do not open it again.
        d=self.persist('durable',dict(self.base,pending_sha=self.pending,durable=True,
                       pc_prelog=p,admission_sha256=a,proofs={k:sha(v) for k,v in self.records.items()}))
        self.phase='evidence'
        return self.records['CL253'],d
    def authenticate_original(self,kind,raw,digest):
        need(self.phase==({'P':'P','PA':'PA'}.get(kind,'evidence')))
        need(kind in ORDER[:-1] and kind not in self.consumed and raw is self.records[kind] and sha(raw)==digest)
        need(os.getpid()==self.identity['parent'] and time.time_ns()<self.expiry)
        self.consumed.add(kind)
        role,ident,prev,fields=json.loads(raw)
        need(role==kind and ident==self.identity and (fields['run'],fields['grant'])==(RUN,GRANT))
        need(prev==(self.identity['release'] if role=='P' else sha(self.records[ORDER[ORDER.index(kind)-1]])))
        if kind=='P':
            fields['entries']=tuple(map(tuple,fields['entries']))
            fields['sha256']=digest
        if kind=='origin':fields['tickets']={k:NS(**v) for k,v in fields['tickets'].items()}
        need('authenticated' not in fields)
        return NS(**fields,authenticated=True)
    def same_original_exchange(self,pre,pa,origin,combo,outer,durable):
        self.step('evidence')
        need(self.consumed==set(ORDER[:-1]))
        need(self.p==pre.pc_prelog==pa.pc_prelog==combo.pc_prelog==durable.pc_prelog)
        need(self.a==pa.admission_sha256==combo.admission_sha256==outer.bound[1]==durable.admission_sha256)
        need(self.pending==origin.pending_sha==combo.pending_sha==outer.proof==durable.pending_sha)
        self.phase='linked'
        return True
    def finish(self,run,p,a,result):
        self.step('linked')
        need((run,p,a)==(RUN,self.p,self.a))
        need(result==dict(run=RUN,retry=False,state='ACCOUNTED_ONLY',technical_independence=False,pending=self.pending))
        self.persist('close',result)
        os.close(self.fd)
        self.fd=None;self.phase='accounted'
        return True
