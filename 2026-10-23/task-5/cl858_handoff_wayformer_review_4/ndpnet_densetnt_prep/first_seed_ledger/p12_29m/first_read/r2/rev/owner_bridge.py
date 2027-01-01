"""The holder supplies the live read capabilities and a batch-private directory fd."""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from types import ModuleType,SimpleNamespace
import io,json,os,re,sys,time
D=Path(__file__).resolve().parent
SITE='cl1329_keyan11/ndp_t1/r5/kit05/t1/t1_site.py'
SITE_SHA='5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'
REJOIN='cl1329_keyan11/ndp_t1/r6/host241/t1_rejoin3.py'
REJOIN_SHA='fe64fbb06b5ced1bfe28e1f508d179792203b6c38b7065b2bb518f20dd11f416'
CLIENT='client_q.py'
CLIENT_SHA='288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319'
KIT_SHA='ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6'
P01_SHA='4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
def need(t,k):
    if not t:raise ValueError(k)
class Intake:
    def __init__(self,custody,record=None):
        self.c=custody
        self.record=record
        self.reference_bytes=custody.reference_bytes
        self.landing_bytes=custody.landing_bytes
        self.members=custody.members
        self.taken=set()
    @contextmanager
    def open_member(self,role,pin):
        need(role not in self.taken and self.members[role]['sha256']==pin and
             self.members[role]['isolated_no_label'] is True,'member')
        self.taken.add(role)
        if self.record:self.record('open',role=role.split('/')[0])
        with self.c.open_member(role,pin) as fd:
            need(not fd.writable() and fd.tell()==0,'mode')
            # Tables/manifests are hashed in reader_n. For the three unordered
            # streams hash the whole immutable handle, rewind, then read exact spans.
            if role.startswith('stream/'):
                h=sha256()
                while True:
                    b=fd.read(4<<20)
                    if not b:break
                    h.update(b)
                need(h.hexdigest()==pin and fd.seek(0)==0,'stream-pin')
            yield fd
        if self.record:self.record('close',role=role.split('/')[0])
    def counts(self):return self.c.counts()
    def retain_in_domain(self,results):self.c.retain_in_domain(results)
def install(start,authorized_open,*,admission=None,channels=None):
    @contextmanager
    def acquire():
        with authorized_open() as custody:
            yield Intake(custody,getattr(admission,'record',None))
    if admission is not None:
        return start.mechanism(acquire,admission,channels=channels)
    need(channels is None,'simulation-only')
    return start.child(acquire)

def mechanism(authorized_open,admission,*,channels):
    """The authorized holder provides first_read, retain and readback for this batch."""
    need(admission is not None and channels is not None,'admission')
    path=D/'start_n.py'
    need(sha256(path.read_bytes()).hexdigest()=='00bc255aaef920c06c7bfd163dc87d683f670f520897b27c974059d4f981fe92','start')
    if str(D) not in sys.path:sys.path.insert(0,str(D))
    import start_n
    need(Path(start_n.__file__).resolve()==path,'start-origin')
    return install(start_n,authorized_open,admission=admission,channels=channels)

def _create(directory,name):
    fd=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=directory)
    return os.fdopen(fd,'wb')

def _json(value):
    def scalar(v):
        import numpy as np
        if isinstance(v,np.generic):return v.item()
        raise TypeError('non-scalar')
    return json.dumps(value,allow_nan=False,default=scalar,separators=(',',':')).encode('utf8')

def _software(path,pin):
    code=path.read_bytes()
    need(sha256(code).hexdigest()==pin,'bound-software')
    return code

def _module(path,pin):
    mod=ModuleType('ndp_p12_'+path.stem)
    mod.__file__=str(path)
    exec(compile(_software(path,pin),str(path),'exec'),mod.__dict__)
    return mod

def _formal_plan(first,raw,common,identity,full):
    """Private copy of the pinned kit05 module. Only the two bound tables are in memory."""
    site=_module(D.parents[5]/SITE,SITE_SHA)
    need(tuple(site.SEEDS)==tuple(common.SEEDS),'kit05-seeds')
    cfg={k:first[k] for k in ('roster','cache_sha','order_sha','folds')}
    cfg.update(native=raw['native'],cache=raw['cache'])
    truth=site.FormalTruth(SimpleNamespace(identity=identity,common=common),cfg)
    disk=site.bound_bytes
    def table_or_locator(p,h):
        for key,field in (('native','roster'),('cache','cache_sha')):
            if p is cfg[key]:
                need(type(p) is bytes and h==first[field]==site.sha(p),'kit05-table')
                return p
        need(p==site.LOCATOR_FILE and h==site.RELEASE,'kit05-locator')
        return disk(p,h)
    # No shared module or installed source is modified. Restore the original
    # bound_bytes before any read_world, including on a failed plan.
    site.bound_bytes=table_or_locator
    try:
        truth.plan()
    finally:
        site.bound_bytes=disk
    need(tuple(truth.rows)==tuple(k for k,p in full),'kit05-order')
    return truth

class _Admission:
    """All outputs belong to the holder's one admitted batch. No path from a record."""
    def __init__(self,held,directory,log):
        self.batch,self.first,self.proof=held.batch,held.first,held.proof
        self.directory,self.log=directory,log
        self.read=held.first_read
        self.windows=None
        self.attempted=0
        self.summary_written=False

    def record(self,event,**fields):
        self.log.write(_json(dict(event=event,time_ns=time.time_ns(),**fields))+b'\n')
        self.log.flush()
        os.fsync(self.log.fileno())

    def _original(self,src,full,common,identity,fold_of):
        """Project the three authenticated seed records and their ordered actions."""
        import numpy as np
        products=tuple(src.products)
        need(tuple(p['seed'] for p in products)==tuple(common.SEEDS),'first-seeds')
        census=tuple((key,ok) for key,ok in products[0]['census'])
        need(tuple(k for k,ok in census)==tuple(k for k,p in full) and
             all(type(ok) is bool for k,ok in census),'first-census')
        pairs=tuple(pair for pair,(_,ok) in zip(full,census) if ok)
        axis=tuple(key for key,pin in pairs)
        need(axis and identity(list(pairs))==self.proof['support_sha'],'first-axis')
        folds=[[key,fold_of(key)] for key in axis]
        order_sha=common.ids_digest(axis)
        fold_sha=identity(folds)
        prior={}
        for product in products:
            seed=product['seed']
            mask=tuple((k,ok) for k,ok in product['census'])
            need(product['model']=='NDPNet' and product['scope']=='T1' and
                 product['binding']==self.first['binding'] and
                 product['ordered_ids_sha256']==order_sha and product['fold_sha']==fold_sha and
                 mask==census and all(type(ok) is bool for k,ok in mask),'first-product')
            scenes=product['scenes']
            need([[s['id'],s['fold']] for s in scenes]==folds,'first-folds')
            amounts={k:[] for k in ('C','CG','N6','S')}
            acted,n6=[],[]
            for scene in scenes:
                v=scene['F0-29']
                other=v['other_totals']
                base=v['C_eval']
                for key,total in (('C',other['C|F0']),('CG',other['CG|F0']),
                                  ('N6',v['N6']),('S',v['S'])):
                    amounts[key].append(total-base)
                need(type(v['S_abstain']) is bool and
                     v['S_abstain']==(v['S_action'] is None),'first-action')
                acted.append(not v['S_abstain'])
                n6.append(v.get('N6_abstain'))
            gains={k:np.asarray(values,dtype=np.float64) for k,values in amounts.items()}
            need(all(np.isfinite(x).all() for x in gains.values()),'first-finite')
            stored={'S':np.asarray(acted,dtype=bool)}
            # kit05 flags31.attach writes Boolean flags or a missing whole view.
            if not all(flag is None for flag in n6):
                need(all(type(flag) is bool for flag in n6),'partial-N6-flags')
                stored['N6']=np.logical_not(np.asarray(n6,dtype=bool))
            tol=src.tol_mm[seed]
            need(not isinstance(tol,(bool,np.bool_)) and np.isfinite(tol) and tol>=0,'first-tolerance')
            prior[str(seed)[-2:]]=dict(model='NDPNet',seed=seed,axis=axis,
                gain_mm=gains,tol_mm=tol,
                gates={'stored':stored})
        # Same builder and whole-matrix equality as main.joint. No new random schedule.
        matrix=src.draws.build_matrix(len(axis))
        need(matrix.ndim==2 and matrix.dtype.kind in 'iu' and
             matrix.shape[1]==len(axis) and len(matrix)>=common.PREFIX_ROWS==2000,'first-matrix')
        digest=src.draws.matrix_digest(matrix)
        for product in products:
            b=product['bootstrap']
            need(b['sha']==digest and b['seed']==common.MATRIX_SEED and
                 tuple(b['shape'])==matrix.shape,'first-bootstrap')
        ids=np.array(matrix[:common.PREFIX_ROWS],dtype=np.int64,copy=True)
        need(0<=ids.min() and ids.max()<len(axis),'first-draws')
        ids.setflags(write=False)
        return pairs,ids,prior,census

    @contextmanager
    def first_read(self,batch,full,common,identity,fold_of):
        """The holder owns the current P12 permission, never a T1 per-seed reservation."""
        import numpy as np
        need(batch==self.batch and self.read is not None,'first-use')
        read,self.read=self.read,None
        self.record('first-read-request')
        with read(batch,full) as src:
            need(src.batch==batch,'first-batch')
            self.record('first-read-open')
            pairs,ids,prior,census=self._original(src,full,common,identity,fold_of)
            def targets(raw):
                # Called only after the original administrative and support joins.
                need(self.windows is None,'repeat-targets')
                self.windows=0
                world=[]
                self.record('locator-open')
                truth=_formal_plan(self.first,raw,common,identity,full)
                self.record('locator-verified',windows=len(full))
                self.record('targets-open')
                try:
                    for (key,pin),(_,expected) in zip(full,census):
                        self.attempted+=1
                        try:
                            valid,gt=truth.read_world(truth.rows[key])
                        except Exception:
                            raise RuntimeError('NDPNet P12 source HOLD') from None
                        need(valid.shape==(30,) and valid.dtype==bool and
                             bool(valid.all())==expected,'first-validity')
                        if not expected:
                            need(gt is None,'excluded-target')
                            continue
                        need(gt.shape==(30,2) and gt.dtype==np.float64 and
                             np.isfinite(gt).all(),'first-world-m')
                        world.append((key,pin,gt))
                        self.windows+=1
                    need(self.attempted==len(full) and self.windows==len(pairs),'first-count')
                finally:
                    self.record('targets-return',attempted=self.attempted,windows=self.windows)
                return tuple(world)
            yield SimpleNamespace(batch=batch,final_pairs=pairs,targets=targets,
                                  ids=ids,prior=prior)
        self.record('first-read-close',windows=self.windows)

    def retain(self,batch,protected):
        # JSON for scalar records, typed arrays for QR (including missing floats).
        import numpy as np
        need(batch==self.batch and len(protected)==3,'write-batch')
        meta=[]
        arrays={}
        for j,seed in enumerate(protected):
            qr=seed['qr']
            row={k:v for k,v in seed.items() if k!='qr'}
            row['qr']={'window_id':qr['window_id']}
            meta.append(row)
            for k,x in qr.items():
                if k=='window_id':continue
                need(isinstance(x,np.ndarray) and x.dtype.kind in 'biuf','qr-array')
                arrays[str(j)+'_'+k]=x
        buf=io.BytesIO()
        np.savez(buf,metadata=np.frombuffer(_json(meta),dtype=np.uint8),**arrays)
        payload=buf.getbuffer()
        with _create(self.directory,'windows.npz') as f:
            need(f.write(payload)==len(payload),'write')
            f.flush()
            os.fsync(f.fileno())
        self.record('windows-written')
        return sha256(payload).digest()

    def readback(self,batch,receipt):
        import numpy as np
        need(batch==self.batch,'readback-batch')
        fd=os.open('windows.npz',os.O_RDONLY|os.O_NOFOLLOW,dir_fd=self.directory)
        with os.fdopen(fd,'rb') as f:raw=f.read()
        need(sha256(raw).digest()==receipt,'stored-bytes')
        with np.load(io.BytesIO(raw),allow_pickle=False) as data:
            stored=json.loads(data['metadata'].tobytes())
            for key in data.files:
                if key=='metadata':continue
                j,field=key.split('_',1)
                stored[int(j)]['qr'][field]=data[key]
        self.record('windows-readback')
        return stored

    def protected_writer(self,projection):
        need(type(projection) is dict and not self.summary_written,'summary')
        raw=_json(projection)
        with _create(self.directory,'summary.json') as f:
            need(f.write(raw)==len(raw),'summary-write')
            f.flush()
            os.fsync(f.fileno())
        self.summary_written=True
        self.record('summary-written')

def run_admitted(held):
    """Call inside the original holder's active production lease, after approval."""
    need('--p12-meter-worker' not in sys.argv[1:],'simulation-command')
    program,inputs=held.program_sha256,held.input_sha256
    need(all(type(h) is str and len(h)==64 and all(c in '0123456789abcdef' for c in h)
             for h in (program,inputs)),'admitted-digests')
    directory=held.output_dir_fd
    with _create(directory,'access.jsonl') as log:
        admission=_Admission(held,directory,log)
        status=1
        try:
            admission.record('start',program_sha256=program,input_sha256=inputs)
            mechanism(held.authorized_open,admission,channels=held.channels)
            need(admission.summary_written,'summary-required')
            held.finish_nine()
            status=0
        finally:
            admission.record('return',exit_code=status,attempted=admission.attempted,windows=admission.windows)
    return status

class _Members:
    """Use the original holder's live nine-role capability, never its simulation sink."""
    def __init__(self,cap,proof):
        self.cap=cap
        self.reference_bytes=cap.reference_bytes
        self.landing_bytes=cap.landing_bytes
        self.members=proof['members']
        need(len(self.members)==9 and set(cap.proofs)==set(self.members),'roles')
        for role,m in self.members.items():
            a=cap.proofs[role]
            need(a['epoch']==cap.epoch and a['sha256']==m['sha256']
                 and a['isolated_no_label'] is m['isolated_no_label'] is True,'role-binding')

    @contextmanager
    def open_member(self,role,pin):
        need(self.members[role]['sha256']==pin,'role-pin')
        with self.cap.open_readonly(role,pin) as stream:
            yield stream
        need(stream.closed,'member-close')
        self.cap.snapshot(last=False)

    def counts(self):
        state=self.cap.snapshot(last=False)
        need(state['epoch']==self.cap.epoch and state['current'] is True
             and state['closed']==state['members'],'nine-closed')
        return state

def from_holder(*,cap,first,proof,p12,products,draws,tol_mm,channels,output_dir_fd):
    """Inside the holder's authenticated single-pass P12 admission only.
    p12 is the holder's projection of the current approval, never a grant made here.
    products carry the signed seed metadata and actions in SEEDS order.
    draws is the original T1 module. tol_mm is indexed by the integer seed.
    """
    need(sys.flags.isolated and sys.dont_write_bytecode and
         '--p12-meter-worker' not in sys.argv[1:],'production-only')
    need(type(output_dir_fd) is int and output_dir_fd>=0,'holder')
    batch=cap.epoch
    need(p12['scope']=='P12' and p12['batch']==batch and p12['model']=='NDPNet' and
         p12['view']=='F0-29' and tuple(p12['seeds'])==(20261006,20261007,20261008)
         and type(p12['passes']) is int and p12['passes']==1,'P12-shared-only')
    @contextmanager
    def first_read(epoch,full):
        need(epoch==batch==cap.epoch and full,'first-generation')
        yield SimpleNamespace(batch=epoch,products=products,draws=draws,tol_mm=tol_mm)
    @contextmanager
    def authorized_open():
        need(cap.epoch==batch,'batch')
        yield _Members(cap,proof)
    held=SimpleNamespace(batch=batch,first=first,proof=proof,first_read=first_read,
                         finish_nine=lambda:cap.snapshot(last=True),
                         authorized_open=authorized_open,channels=tuple(channels),
                         output_dir_fd=output_dir_fd,program_sha256=p12['program_sha256'],
                         input_sha256=p12['input_sha256'])
    return run_admitted(held)

def _accepted_products(p12,first):
    """Read only the accepted seed metadata and its actions inside the access log."""
    root=Path(p12['t1_root'])
    need(root.is_absolute() and root.resolve(strict=True)==root,'T1-root')
    site=_module(D.parents[5]/SITE,SITE_SHA)
    rejoin=_module(D.parents[5]/REJOIN,REJOIN_SHA)
    session=p12['t1_session_sha256']
    original=json.loads(site.bound_bytes(root/'launch/session.json',session),object_pairs_hook=site.unique)
    attempt=original['attempt']
    need(original['mode']=='formal' and re.fullmatch(r'NDPNet-CL1330-T1-a[0-9]{2}',attempt)
         and root.name=='cl1330_ndp_t1_'+attempt and original['root']==str(root)
         and original['kit_sha256']==KIT_SHA and original['package_sha256']==P01_SHA,'T1-original')
    order,records,_=rejoin.journal_state(root/'journal',attempt,session)
    begin=records['begin']['body']
    pin=begin['pin']
    need(begin['mode']=='formal' and begin['kit']==KIT_SHA and begin['package']==P01_SHA
         and pin==first['binding'] and order[0]=='begin','T1-begin')
    receipts={}
    prev=0
    for seed in rejoin.SEEDS:
        for stage in ('reserve-','accepted-','closed-'):
            key=stage+str(seed)
            pos=order.index(key)
            need(pos>prev and records[key]['body']['seed']==seed,'T1-receipt-order')
            prev=pos
        need(records['reserve-'+str(seed)]['body']['truth']=='formal','T1-source')
        receipts[seed]=records['accepted-'+str(seed)]['body']['private']
        need(re.fullmatch('[0-9a-f]{64}',receipts[seed]),'T1-private')
    def project_scene(line):
        # Drop the full decoded action arrays before decoding the next row.
        scene=json.loads(line,object_pairs_hook=site.unique)
        view=scene['F0-29']
        totals=view['other_totals']
        return {'id':scene['id'],'fold':scene['fold'],'F0-29':{
            'C_eval':view['C_eval'],'N6':view['N6'],'S':view['S'],
            'other_totals':{'C|F0':totals['C|F0'],'CG|F0':totals['CG|F0']},
            'S_action':view['S_action'],'S_abstain':view['S_abstain'],
            'N6_abstain':view.get('N6_abstain')}}

    # T1 signs seed.json, which binds actions.jsonl. P12 consumes only these two.
    for seed in rejoin.SEEDS:
        folder=root/'restricted'/str(seed)
        product=json.loads(site.bound_bytes(folder/'seed.json',receipts[seed]),
                           object_pairs_hook=site.unique)
        need(type(product['seed']) is int and product['seed']==seed and product['binding']==pin
             and re.fullmatch('[0-9a-f]{64}',product['rows']),'T1-product')
        with io.BytesIO(site.bound_bytes(folder/'actions.jsonl',product['rows'])) as rows:
            product['scenes']=[project_scene(line) for line in rows]
        yield product

def start_production(*,nine,first,proof,p12,draws,tol_mm,channels,output_dir_fd):
    """Current holder only. The inherited broker covers the nine non-label roles only."""
    need(sys.flags.isolated and sys.dont_write_bytecode and
         '--p12-meter-worker' not in sys.argv[1:],'production-only')
    epoch=nine['epoch']
    need(epoch==p12['batch'] and p12['scope']=='P12' and p12['model']=='NDPNet'
         and p12['view']=='F0-29' and p12['passes']==1,'admission')
    site=_module(D.parents[5]/SITE,SITE_SHA)
    wire=_module(D/CLIENT,CLIENT_SHA)
    need(set(nine['proofs'])==set(wire.ROLES) and tuple(p12['seeds'])==site.SEEDS
         and re.fullmatch('[0-9a-f]{64}',nine['request_sha']),'nine-binding')
    client=wire.Client.from_parent(epoch,nine['request_sha'])
    try:
        initial=client.snapshot()
        need(initial['members']==initial['closed']=={},'nine-used')
        cap=SimpleNamespace(epoch=epoch,proofs=nine['proofs'],
            reference_bytes=site.bound_bytes(nine['reference'],nine['reference_sha']),
            landing_bytes=site.bound_bytes(nine['landing'],nine['landing_sha']),
            open_readonly=client.open_readonly,snapshot=client.snapshot)
        return from_holder(cap=cap,first=first,proof=proof,p12=p12,
            products=_accepted_products(p12,first),draws=draws,tol_mm=tol_mm,
            channels=channels,output_dir_fd=output_dir_fd)
    finally:
        client.stop()

def _serve_nine(service,parent,events,wire,nine,pid,rx,tx,deadline,journal):
    # The isolated broker has only the original physical role API. It never
    # starts a simulator or receives a product, target or numerical channel.
    import stat
    class Nine(service.Gate):
        def __init__(self):
            self.guard=service.companion('worker_q3.py',service.GUARD)[1]
            self.proc=(os.getpid(),time.time_ns())
            self.roles=service.authority(nine)
            self.eligible=frozenset(self.roles.values())
            self.paths=self.software=self.admin=self.dirs=self.out=self.libs=()
            self.lock=service.threading.RLock()
            self.tally,self.traces=service.Counter(),service.Counter()
            self.active,self.errors,self.opened={},[],set()
            self.pending=self.phase=None
            self.event_no=self.serial=0
            self.probe=self.popen=self.list_reported=False
            self.tx=service.Journal(str(journal))
    inv={}
    for role,f in nine['files'].items():
        path=Path(f['path'])
        st=path.lstat()
        need(path.is_absolute() and path.resolve(strict=True)==path and stat.S_ISREG(st.st_mode),'member-path')
        inv[role]=dict(f,id=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns))
    gate=Nine()
    try:
        need(gate.eligible==frozenset(wire.ROLES) and service.startup_ok(os.environ),'server-scope')
        sys.addaudithook(gate.audit)
        sys.audit('p12.ready')
        gate.phase='bound'
        need(gate.probe and service.threading.active_count()==1,'broker')
        base=service.count(gate.tally)['usage']
        pool=parent.Handles(events,wire,inv,gate.proc,gate.append)
        session=parent.Session(pool,pid,nine['epoch'],parent.REQUEST)
        def snapshot(i,last):
            gate.tx.check()
            pool.log.barrier(pool.rec.through,len(gate.errors),(gate.proc,))
            need(os.getppid()==pid and not gate.popen and not gate.active and gate.pending is None
                 and not any(os.get_inheritable(fd) for fd in (rx,tx,gate.tx.fd))
                 and gate.opened==set(pool.log.closed) and not pool.rec.broken
                 and gate.traces['last']==int(last) and time.time_ns()<deadline,'barrier')
            row=service.count(gate.tally)
            gate.append('account','last' if last else 'read',pid,time.time_ns(),row)
            return dict(epoch=nine['epoch'],request_sha=parent.REQUEST,pid=pid,
                        current=True,includes_children=True,sequence=i,at_ns=time.time_ns(),
                        expires_ns=deadline,members=dict(pool.log.members),
                        closed=dict(pool.log.closed),**parent.checked_counts(row,base))
        try:
            while not session.last:
                session.reply(rx,tx,snapshot)
            pool.log.complete()
            pool.rec.exit(gate.proc,0)
            gate.tx.check()
        finally:
            if pool.active:pool.discard()
    finally:
        gate.tx.close()

def issue_production(*,nine,first,proof,p12,draws_path,draws_pin,tol_mm,output,software,installed):
    """Called by the original authenticated holder in a fresh, isolated process."""
    import subprocess
    from multiprocessing import Pipe
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and
         os.sched_getaffinity(0)==set(range(16,22)) and
         not {'P12Q_SEND','P12Q_RECEIVE'}.intersection(os.environ),'holder-environment')
    tree=D.parents[5]
    home=installed/'support_q3/parent'
    parent=_module(home/'parent_q.py','6f72748e9d29755ca7ebfe0a93e1e8e5cd811feab792c7a65ac0ea7eccc23027')
    events=_module(home/'events_p.py',parent.EVENTS)
    service=_module(installed/'side_q4/service_q3.py','9b5aadad0f717c1bc624eae5d99ad28e3446052c80e6e8fb5c26fa0cf76784fa')
    wire=_module(D/CLIENT,parent.CLIENT)
    need(nine['request_sha']==parent.REQUEST and parent.CLIENT==CLIENT_SHA and
         service.startup_ok(os.environ) and all(tol_mm[k]==1e-8 for k in p12['seeds']),'binding')
    service.protected(output)
    files=[(str(tree/name),software[name]) for name,_ in service.NUMERICAL]
    for path,h in files:parent.pinned(path,h)
    # Only a numerical endpoint is inherited by each clean interpreter.
    peer="""import os,sys,json
from pathlib import Path
from multiprocessing.connection import Connection
from hashlib import sha256
fd=int(sys.argv[1])
files=json.loads(sys.argv[2])
sys.path[:0]=list(dict.fromkeys(str(Path(n).parent) for n,_ in files))
import parts_30p
for n,h in files:
    p=Path(n)
    if Path(sys.modules[p.stem].__file__).resolve()!=p or sha256(p.read_bytes()).hexdigest()!=h:
        raise SystemExit(2)
with Connection(fd) as channel:
    parts_30p.worker(channel)
"""
    deadline=time.time_ns()+86400*10**9
    rx,send=os.pipe()
    receive,tx=os.pipe()
    pid=os.getpid()
    child=os.fork()
    if child==0:
        rc=1
        try:
            os.close(send)
            os.close(receive)
            _serve_nine(service,parent,events,wire,nine,pid,rx,tx,deadline,output/'nine-access.jsonl')
            rc=0
        finally:
            os._exit(rc)
    os.close(rx)
    os.close(tx)
    channels,jobs=[],[]
    try:
        for _ in range(6):
            local,remote=Pipe(duplex=True)
            channels.append(local)
            with remote:
                fd=remote.fileno()
                jobs.append(subprocess.Popen([sys.executable,'-IB','-X','utf8','-c',peer,str(fd),json.dumps(files)],
                    pass_fds=(fd,),close_fds=True,stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
        os.environ[parent.SEND]=str(send)
        os.environ[parent.RECV]=str(receive)
        parent.pinned(draws_path,draws_pin)
        sys.path.append(str(draws_path.parents[1]))
        from womdr import draws
        need(Path(draws.__file__).resolve()==draws_path,'draw-origin')
        directory=os.open(output,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
        try:
            result=start_production(nine=nine,first=first,proof=proof,p12=p12,draws=draws,
                                    tol_mm=tol_mm,channels=channels,output_dir_fd=directory)
        finally:
            os.close(directory)
    finally:
        for key in (parent.SEND,parent.RECV):os.environ.pop(key,None)
        for fd in (send,receive):
            try:os.close(fd)
            except OSError:pass
        for ch in channels:ch.close()
        exits=[proc.wait() for proc in jobs]
        _,status=os.waitpid(child,0)
    need(status==0 and exits==[0]*6,'return')
    return result

def entry(keeper_hash):
    """Return exact sole child source. Original approved keeper_n.acquire is the only dependency
    that cannot be signed or supplied by this build. No invocation or signing here."""
    need(type(keeper_hash) is str and len(keeper_hash)==64 and all(x in '0123456789abcdef' for x in keeper_hash),'keeper')
    locks=(('start_n','00bc255aaef920c06c7bfd163dc87d683f670f520897b27c974059d4f981fe92'),
           ('owner_bridge',sha256(Path(__file__).read_bytes()).hexdigest()),('keeper_n',keeper_hash))
    return f'''import sys
from pathlib import Path
from hashlib import sha256
if __name__!='__main__' or not (sys.flags.isolated and sys.dont_write_bytecode) or sys.argv[1:]!=['--p12-meter-worker','NDPNet']:
    raise SystemExit(2)
d=Path(__file__).resolve().parent
locks={locks!r}
for name,h in locks:
    p=d/(name+'.py')
    if name in sys.modules or p.resolve()!=p or sha256(p.read_bytes()).hexdigest()!=h:
        raise SystemExit(2)
sys.path.insert(0,str(d))
import start_n,owner_bridge,keeper_n
if any(Path(sys.modules[name].__file__).resolve()!=d/(name+'.py') for name,_ in locks):
    raise SystemExit(2)
raise SystemExit(owner_bridge.install(start_n,keeper_n.acquire))
'''.encode('utf8')

if __name__=='__main__':
    # The holder invokes this file in-process. No argv, path or environment
    # variable can supply a grant, a source opener or a target.
    if 'ndpnet_production' not in globals():
        raise SystemExit(2)
    exit_code=start_production(**globals().pop('ndpnet_production'))
