"""In-memory private exit checks for the original holder, not a CLI or launcher."""
import os,stat,sys,json,re,hashlib,datetime,math
from contextlib import ExitStack
from types import SimpleNamespace

# tree selected original definitions
def _part_tree():
    UID=1000090
    REL='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n'
    PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
    def host():
        import pwd,resource,socket
        need(os.getuid()==os.geteuid()==UID and pwd.getpwuid(UID).pw_name=='thsxw','user')
        need(socket.gethostname()=='newslab-server-241','host')
        need(sys.platform=='linux' and sys.implementation.name=='cpython' and sys.version_info[:2]>=(3,10)
             and sys.executable==PY and __debug__ and sys.flags.isolated and sys.flags.no_site
             and sys.dont_write_bytecode and resource.getrlimit(resource.RLIMIT_CORE)[0]==0,'python')
        need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void','gpu')
    def identity(s):
        return s.st_dev,s.st_ino
    def state(s):
        return identity(s)+(s.st_uid,s.st_mode,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    def folder(s,uid,private):
        need(stat.S_ISDIR(s.st_mode) and s.st_uid==uid,'owner')
        need((stat.S_IMODE(s.st_mode)==0o700 if private else not s.st_mode&0o022 or s.st_mode&stat.S_ISVTX),'directory')
        return identity(s)
    def regular(s,dev):
        need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600
             and s.st_uid==UID and s.st_nlink==1 and s.st_dev==dev,'file')
        return identity(s)
    return SimpleNamespace(**locals())
tree=_part_tree()

# e selected original definitions
def _part_e():
    U=1<<30
    PENDING=32*U
    SLACK=2*U
    HEAP=6*U
    DRAW=7*U
    FLOOR=16029416030
    INPUT_LIMIT=PENDING-SLACK-HEAP-DRAW-FLOOR
    def demand(test,key):
        if not test: raise ValueError(key)
    def positive(v,zero=False):
        return type(v) is int and v>=int(not zero)
    def pin(v):
        return type(v) is str and re.fullmatch('[a-f0-9]{64}',v) is not None and v!='0'*64
    def raw(value):
        return json.dumps(value,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
    def strict(b):
        v=json.loads(b)
        demand(type(v) is dict and raw(v)==b,'canonical')
        return v
    def pair(root,child,digest,parent):
        demand(pin(digest) and root['lease']==child['lease']==digest and
               root['pid']==child['ppid']==parent and positive(child['pid']) and
               child['pid']!=parent and child['generation']==root['generation'],'parent-child')
    def closing(root,claim,opened,returned,digest,pid,rc):
        pair(root,claim,digest,pid)
        demand(opened['lease']==digest and (opened['roles'],opened['administrative'],opened['provider'])==
               (12,1,0) and positive(opened['extras']) and opened['extras']<=INPUT_LIMIT,'audit')
        demand(returned==dict(lease=digest,pid=claim['pid'],private=True),'return')
        demand(type(rc) is int and rc==0,'exit')
    return SimpleNamespace(**locals())
e=_part_e()

# j selected original definitions
def _part_j():
    DOMAIN='P12_DT_29O_AUDIT01'
    HOST='10.4.42.241'
    LABELS={'total','read','project-and-draw'}|{w+'/'+step for w in ('AB','none','A','B')
        for step in ('generate','fit-combine','fixed','profile')}
    FILES={'request.txt','meta.json','stdout.txt','stderr.txt'}
    def need(ok,key):
        if not ok:raise ValueError(key)
    def sha(b):
        return hashlib.sha256(b).hexdigest()
    def wire(x):
        return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
    def digest(s):
        return type(s) is str and s!='0'*64 and re.fullmatch('[0-9a-f]{64}',s)
    def serial(n):
        need(type(n) is int and n in (1,2),'slot')
        return '%04d_%s'%(n,HOST)
    def key(n,attempt,purpose):
        serial(n)
        need(purpose==('software','control-supervise')[n-1] and type(attempt) is str
             and re.fullmatch('[A-Za-z0-9_.-]{1,96}',attempt) and attempt not in ('.','..'),'role')
        return dict(cell='DenseTNT',purpose=purpose,attempt=attempt,domain=DOMAIN,sequence=n)
    def stages(out):
        a=json.loads(out)
        need(type(a) is dict and wire(a)+b'\n'==out and set(a)==set(
            'terminal worker_exit stages sample_misses unmeasured failed_stages'.split()),'projection')
        need(a['terminal']=='ok' and all(type(a[k]) is int and a[k]==0 for k in ('worker_exit','sample_misses'))
             and a['unmeasured']==[] and a['failed_stages']==[] and type(a['stages']) is dict and set(a['stages'])==LABELS,'worker')
        for v in a['stages'].values():
            need(type(v) is dict and set(v)=={'seconds','tree_peak_rss_bytes','status','misses'} and
                 v['status']=='ok' and type(v['misses']) is int and v['misses']==0 and
                 type(v['seconds']) in (int,float) and math.isfinite(v['seconds']) and v['seconds']>=0 and
                 type(v['tree_peak_rss_bytes']) is int and v['tree_peak_rss_bytes']>0,'row')
        return a
    return SimpleNamespace(**locals())
j=_part_j()

# f selected original definitions
def _part_f():
    CELLS=('NDPNet','DenseTNT')
    STAGES=('total','read','project-and-draw')+tuple(
        w+'/'+s for w in ('AB','none','A','B') for s in ('generate','fit-combine','fixed','profile'))
    FIELDS={'terminal','worker_exit','stages','sample_misses','failed_stages','unmeasured'}
    def check(ok,msg):
        if not ok:raise ValueError(msg)
    def _validate(r):
        check(type(r) is dict and set(r)==FIELDS,'response')
        check(r['terminal']=='ok' and type(r['worker_exit']) is int and r['worker_exit']==0,'exit')
        check(type(r['sample_misses']) is int and r['sample_misses']==0 and
              r['unmeasured']==[] and r['failed_stages']==[],'coverage')
        check(type(r['stages']) is dict and set(r['stages'])==set(STAGES),'stages')
        for s in r['stages'].values():
            check(type(s) is dict and set(s)=={'seconds','tree_peak_rss_bytes','misses','status'},'fields')
            sec=s['seconds']
            check(s['status']=='ok' and type(sec) in (float,int) and math.isfinite(sec) and sec>=0 and
                  type(s['tree_peak_rss_bytes']) is int and s['tree_peak_rss_bytes']>0 and
                  type(s['misses']) is int and s['misses']==0,'meter')
        return r
    return SimpleNamespace(**locals())
f=_part_f()
check=f.check

# U selected original definitions
def _part_U():
    GiB=1<<30
    TREE=32*GiB
    SECONDS=86400
    DENSE='DenseTNT'
    ND='NDPNet'
    def _valid(name,row):
        check(type(row) is tuple and len(row)==5 and name in f.CELLS and row[0]==name
              and all(type(x) is int for x in row[1:]) and row[1:3]==(SECONDS,TREE)
              and 0<row[3]<row[4],'grant')
    def _overrun(row,clock_ns,receipt,child_peak):
        # Whole call and measured worker tree. Do not claim instantaneous whole-tree enforcement.
        return dict(elapsed_over=clock_ns>row[1]*10**9,
                    observed_rss_over=max(child_peak,receipt['stages']['total']['tree_peak_rss_bytes'])>row[2])
    return SimpleNamespace(**locals())
U=_part_U()
U.f=f
ND,DT=U.ND,U.DENSE

# p selected original definitions
def _part_p():
    def require(x,reason):
        if not x: raise ValueError(reason)
    def pin(s):
        return type(s) is str and bool(re.fullmatch('[a-f0-9]{64}',s)) and s!='0'*64
    def num(x,minimum=0):
        return type(x) is int and x>=minimum
    def reconcile(cell,row,wait,receipt):
        """Consume original wait evidence, never wait again. Return only internal overrun flags.
        Custodian still checks parent/child linkage, hold markers, actual counters and raw integrity.
        """
        U._valid(cell,row)
        require(type(wait) is dict and all(num(wait.get(k),1) for k in ('elapsed_ns','child_peak_kib'))
                and type(wait.get('exit')) is int and wait['exit']==0 and
                all(type(wait.get(k)) in (int,float) and 0<=wait[k]<float('inf')
                    for k in ('user_s','system_s')),'wait')
        U.f._validate(receipt)
        require(receipt['worker_exit']==wait['exit'],'exit')
        return U._overrun(row,wait['elapsed_ns'],receipt,wait['child_peak_kib']*1024)
    return SimpleNamespace(**locals())
p=_part_p()

# desk selected original definitions
def _part_desk():
    def need(test,key):
        if not test:
            raise ValueError(key)
    def dense_limits(row,wait,report,expected_lease):
        """Custodian only. Invoke after C6305 closing and original lease/counter checks."""
        need(p.pin(expected_lease) and wait.get('lease')==expected_lease,'dense-lease')
        return p.reconcile(DT,row,wait,report)
    def close_index(expected,local,*,wrapper_exit,parent_exit,worker_exit,flags):
        """Use only after independent full-stream and per-owner verification.
        Compare public index tuples only. A failure never frees an attempt for replay.
        """
        need(type(expected) is tuple and len(expected)==5 and expected[0] in (ND,DT)
             and all(type(x) is str and x.strip() for x in expected[:4])
             and p.num(expected[4],1) and type(local) is tuple and local==expected
             and type(local[4]) is int,'index')
        need(all(type(x) is int and x==0 for x in (wrapper_exit,parent_exit,worker_exit)),'exit')
        need(type(flags) is dict and set(flags)=={'elapsed_over','observed_rss_over'}
             and all(v is False for v in flags.values()),'hold')
        return expected
    return SimpleNamespace(**locals())
desk=_part_desk()

# dt selected original definitions
def _part_dt():
    M=1<<20
    MARKS=('start','claim','opened','returned','wait','administrative','failed','incomplete')
    def need(v,k):
        if not v:raise ValueError(k)
    def outgoing(index):
        need(type(index) is dict and type(index.get('sequence')) is int and
             j.wire(index)==j.wire(j.key(2,index.get('attempt'),'control-supervise'))
             and index['attempt']!='P12_DT_INSTALL_29O01','business-index')
        return tuple(index[k] for k in ('cell','purpose','attempt','domain','sequence'))
    def limits(*,row,lease,generation,markers,stdout,parent_pid,child_pid):
        """Only on authenticated original administrative bytes and independent PID
        association. Caller proves absence of both hold markers and authenticates the
        evidence in private. No access to a file, clock, collector or process here.
        """
        need(type(markers) is dict and set(markers)==set(MARKS[:6]) and
             all(type(v) is bytes and 0<len(v)<M for v in markers.values()),'held-or-missing')
        need(e.pin(lease) and e.pin(generation) and e.positive(parent_pid) and e.positive(child_pid),'identity')
        root,child,opened,returned,wait=(e.strict(markers[k]) for k in MARKS[:5])
        need(type(stdout) is bytes and markers['administrative']+b'\n'==stdout,'report-binding')
        report=j.stages(stdout)
        need(e.positive(root['start']) and markers['start']==e.raw(dict(lease=lease,generation=generation,
             pid=parent_pid,start=root['start'])) and markers['claim']==e.raw(dict(lease=lease,
             generation=generation,pid=child_pid,ppid=parent_pid)),'parent-link')
        need(markers['opened']==e.raw(dict(lease=lease,roles=12,administrative=1,provider=0,
             extras=opened['extras'])) and markers['returned']==e.raw(dict(lease=lease,pid=child_pid,
             private=True)),'worker-link')
        need(set(wait)=={'lease','exit','elapsed_ns','child_peak_kib','user_s','system_s'},'wait-fields')
        e.closing(root,child,opened,returned,lease,parent_pid,wait['exit'])
        return desk.dense_limits(row,wait,report,lease)
    def reconcile(*,expected,local,wrapper_exit,parent_exit,**proof):
        """After original full journal, observer, clock and counters only. Keep
        overrun flags with no closure. A failure/exception never releases a key.
        """
        flags=limits(**proof)
        if any(flags.values()):return flags,None
        child_exit=e.strict(proof['markers']['wait'])['exit']
        return flags,desk.close_index(expected,outgoing(local),wrapper_exit=wrapper_exit,
                       parent_exit=parent_exit,worker_exit=child_exit,flags=flags)
    return SimpleNamespace(**locals())
dt=_part_dt()
need=dt.need

def _absent(fs,fd):
    for k in dt.MARKS[6:]:
        try:fs.stat(k,dir_fd=fd,follow_symlinks=False)
        except FileNotFoundError:continue
        raise ValueError('hold')

def _markers(fs,base,identity):
    """Only already authorized handles. No path selector, directory scan or data file."""
    need(type(base) is int and base>=0 and type(identity) is tuple and len(identity)==2
         and all(e.positive(x) for x in identity),'base')
    secured=fs.fstat(base)
    need(tree.folder(secured,tree.UID,True)==identity,'installation')
    unique={identity}
    with ExitStack() as stack:
        held=[]
        def leaf(parent,name,folder):
            stamp=fs.stat(name,dir_fd=parent,follow_symlinks=False)
            ident=tree.folder(stamp,tree.UID,True) if folder else tree.regular(stamp,identity[0])
            need(ident[0]==identity[0] and ident not in unique,'alias')
            unique.add(ident)
            flags=fs.O_RDONLY|fs.O_NOFOLLOW|(fs.O_DIRECTORY if folder else fs.O_NONBLOCK)
            fd=fs.open(name,flags,dir_fd=parent)
            stack.callback(fs.close,fd)
            before=tree.state(stamp)
            need(tree.state(fs.fstat(fd))==before,'open-identity')
            held.append((parent,name,fd,before))
            return fd,stamp.st_size
        folder=base
        for part in (*tree.REL.split('/'),'once'):
            folder,_=leaf(folder,part,True)
        _absent(fs,folder)
        records={}
        for name in dt.MARKS[:6]:
            fd,n=leaf(folder,name,False)
            need(type(n) is int and 0<n<dt.M,'size')
            data=bytearray()
            while len(data)<n:
                part=fs.read(fd,n-len(data))
                need(type(part) is bytes and 0<len(part)<=n-len(data),'short')
                data.extend(part)
            need(fs.read(fd,1)==b'','growth')
            records[name]=bytes(data)
        _absent(fs,folder)
        for parent,name,fd,before in reversed(held):
            need(tree.state(fs.fstat(fd))==before==tree.state(
                  fs.stat(name,dir_fd=parent,follow_symlinks=False)),'changed')
        need(tree.state(secured)==tree.state(fs.fstat(base)),'base-changed')
        return records

def _join(fs,*,t5_fd,t5_identity,expected,after,wrapper_exit,request_log_pin,
          lease,generation,row,parent_pid,child_pid):
    # after is the exact result of custody_o.after for this call, authenticated
    # inside the holder. request_log_pin is the independently checked logged
    # representation (CRLF on this wrapper), not the LF transmission digest.
    need(type(wrapper_exit) is int and wrapper_exit==0,'outer')
    need(type(after) is tuple and len(after)==2,'journal')
    local,last=after
    actual=dt.outgoing(local)
    need(type(expected) is tuple and len(expected)==5 and type(expected[4]) is int
         and expected==actual,'index')
    need(type(last) is dict and set(last)=={'number','exit','start','end','fields'}
         and type(last['number']) is int and last['number']==2 and type(last['exit']) is int
         and last['exit']==0,'exit-record')
    a,b=[datetime.datetime.fromisoformat(last[k]) for k in ('start','end')]
    need(a.tzinfo and b.tzinfo and a<=b,'clock')
    fields=last['fields']
    need(type(fields) is dict and set(fields)==j.FILES and all(j.digest(v) for v in fields.values())
         and fields['request.txt']==request_log_pin and fields['stderr.txt']==j.sha(b''),'audit')
    U._valid(DT,row)
    need(e.pin(lease) and e.pin(generation) and e.positive(parent_pid) and e.positive(child_pid)
         and parent_pid!=child_pid,'origin')
    records=_markers(fs,t5_fd,t5_identity)
    stdout=records['administrative']+b'\n'
    need(j.sha(stdout)==fields['stdout.txt'],'report-origin')
    return dt.reconcile(expected=expected,local=local,wrapper_exit=wrapper_exit,parent_exit=last['exit'],
             row=row,lease=lease,generation=generation,markers=records,stdout=stdout,
             parent_pid=parent_pid,child_pid=child_pid)

def after_wait(**authenticated):
    """Original owner only after genuine exit and complete protected journal.
    Requires a trusted in-domain caller, exclusive custody, the retained verified
    T5 installation identity and active protected anchor, actual child/parent
    observations, the exact confirmed row and approved control and request links.
    No external call, print, signing, transmission, second wait or release.
    Unmatched or missing evidence: stop, preserve the original failure.
    The two flags are private. Only the approved key and authorized disposition
    may leave custody, following the original independent reconciliation.
    """
    tree.host()
    return _join(os,**authenticated)
