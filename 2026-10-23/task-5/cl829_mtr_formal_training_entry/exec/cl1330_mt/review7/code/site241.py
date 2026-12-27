"""PC source only. No issuer. Invoke only from a verified, isolated 241 parent."""
import os,sys,json,shutil,time,subprocess,fcntl,socket,resource
from contextlib import contextmanager
from pathlib import Path
from controller import run_one,accepted_origin
from current_snapshot import LiveMetadata
from launch_cpu import PY,UID,local,hashed,check_code,require,digest,SCIENCE,REQUEST,OWNER
from cpu_origin import create,pack,sha,syncdir
from origin241 import tables as parse
from cpu_origin import BASE,CONFIG
import deps241
from contract import (APP,ROOT,HOST,RUN,PACKAGE,RELEASE,CLOSED,EXIT,PARENT,START,DEVICES,
                      GPU,ENV,CODE,mounts,tables,grant_hash)

def record(path,pin):
    local(path,0o400)
    raw=path.read_bytes()
    obj=json.loads(raw)
    require(digest(pin) and sha(raw)==pin and raw==pack(obj))
    return obj

def room30(p,now,free,busy,ram,credit,minimum,work):
    for k in ('from_ns','expires_ns','duration_ns','host_bytes'):
        if type(p[k]) is not int or p[k]<=0:return False
    if not (p['from_ns']<=now and now+p['duration_ns']<p['expires_ns']):return False
    if p['mode'] not in ('shared','exclusive','group_idle') or p['exclusive'] is not (p['mode']=='exclusive'):return False
    if busy and p['mode']!='shared':return False
    if p['cpu_io_ok'] is not True or p['priority_clear'] is not True:return False
    if p['mode']=='group_idle':
        if p['peak_mib'] is not None or p['margin_mib'] is not None or free<max(32000,minimum):return False
    elif not all(type(p[k]) is int and p[k]>0 for k in ('peak_mib','margin_mib')) or free<max(minimum,p['peak_mib']+p['margin_mib']):return False
    if not 0<=credit<=70*2**30:return False
    return ram>=p['host_bytes']+work-credit

def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0

class Site(LiveMetadata):
    def __init__(self,seed,role,release_sha,source_sha):
        require(type(seed) is int and seed in (20261006,20261007,20261008) and role in ('predict','pair'))
        self.seed,self.role=seed,role
        self.stage=ROOT/(str(seed)+'_'+role)
        self.path=ROOT/(self.stage.name+'.grant.json')
        self.release_sha=release_sha
        self.source_sha=source_sha
        self.release=record(self.path,release_sha)
        r=self.release
        for k,v in dict(role=role,seed=seed,run=RUN,host=HOST,owner=OWNER,recovery=REQUEST,science=SCIENCE,
                        source=source_sha,origin=CLOSED,review='PASS',start=START).items():require(r[k]==v)
        for k in ('review_sha','review_receipt','immutable','isolation','capacity','heading'):
            require(digest(r[k]))
        require(type(r['expires_ns']) is int)
        for k in ('free_bytes','memory_bytes'):require(type(r[k]) is int and r[k]>0)
        if role=='predict':
            require(r['model']['uuid']==GPU and digest(r['priority_sha']) and r['prediction_close'] is None)
        else:
            require(r['model'] is None and digest(r['prediction_close']))
        self.busy=False
        self.envelopes={}
    def origin_pins(self):
        for file,pin in [('release',RELEASE),('START',START),('PARENT',PARENT),('EXIT',EXIT),('CLOSED',CLOSED)]:
            local(ROOT/(file+'.json'),0o400 if file=='release' else 0o600)
            require(hashed(ROOT/(file+'.json'))==pin)
        return PACKAGE,RELEASE,223947
    def bound_table_bytes(self):return tables(CODE)
    def bound_configuration(self,seed):
        require(seed==self.seed)
        pins,self.rows,_=parse(*self.bound_table_bytes())
        self.pin,=[p for p in pins if int(p['seed'])==seed]
        return self.pin
    def reviewed_grant(self,req):
        require((req['seed'],req['role'],req['origin'],req['ego'])==(self.seed,self.role,CLOSED,36854))
        require(req.get('prediction_close')==self.release['prediction_close'])
        require(req['cut_atol']==req['value_atol']==0)
        return grant_hash(req,self.release_sha)
    def current(self):
        return (record(self.path,self.release_sha)==self.release and time.time_ns()<self.release['expires_ns']
                and not os.path.lexists(ROOT/'TRAINING_HOLD'))
    def grant_current(self,req,grant):
        return (self.current() and self.reviewed_grant(req)==grant and
                (self.pair_ready() if self.role=='pair' else (self.lease_current() and self.hp07_and_wfo_clear() and self.gpu0_released())))
    def verify_binding_capacity_and_isolation(self,req,grant):
        require(self.current() and grant==self.reviewed_grant(req))
        require(shutil.disk_usage(ROOT).free>=self.release['free_bytes'])
        line,=[v for v in Path('/proc/meminfo').read_text().splitlines() if v.startswith('MemAvailable:')]
        require(int(line.split()[1])*1024>=self.release['memory_bytes'])
        require(not os.path.lexists(self.stage))
        require(sha((APP/'FILES.tsv').read_bytes())==self.source_sha)
        if self.role=='predict':
            for dev in DEVICES:require(Path(dev).is_char_device())
            m=self.release['model']
            require(all(digest(v) for v in m['libraries'].values()))
            require(all(any(n in p for p in m['libraries']) for n in ('libtorch_cuda','libcuda.so')))
            require(all(self.pin[k] in m['files'].values() for k in ('anchors_sha256','mtr_source_sha256','nms_source_sha256')))
        return True
    def preflight_imports(self,model,base_args,variables):
        # Only the reviewed source subset. No stage files, training objects, CUDA device or writable output.
        entry=BASE/CONFIG[self.seed]/'entry_evo'
        probe=base_args.copy()
        for k,v in dict(variables,CUDA_VISIBLE_DEVICES='').items():probe+=['--setenv',k,v]
        for f,h in model['files'].items():
            p=Path(f)
            if p.suffix not in ('.py','.so'):continue
            require(p.parent==entry or deps241.SRC in p.parents)
            deps241.regular(p,h,False)
            probe+=['--ro-bind',f,f]
        probe+=[str(deps241.PRED),'-Bsu','/app/deps241.py',str(entry),model['pyvenv_sha256']]
        outcome=subprocess.run(probe,cwd='/',env={'PATH':'/usr/bin'},stdin=subprocess.DEVNULL,
                               stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)
        require(outcome.returncode==0)
    def pair_ready(self):
        p=self.release
        credit=credit30(p)
        ram=available30()
        now=time.time_ns()
        require(type(p['duration_ns']) is int and p['duration_ns']>0 and digest(p['resource_proof']))
        if not (p['priority_clear'] is True and p['cpu_io_ok'] is True and self.current()
                and now+p['duration_ns']<p['expires_ns'] and shutil.disk_usage(ROOT).free>=p['free_bytes']
                and ram>=p['memory_bytes']+94*2**30-credit):return False
        self.admission=dict(mode='cpu',at_ns=now,available=ram,credit=credit)
        return True
    def priority(self):
        return record(ROOT/(str(self.seed)+'.GPU0.priority.json'),self.release['priority_sha'])
    def gpu0_released(self):
        p=self.priority()
        require((p['run'],p['seed'],p['gpu'])==(RUN,self.seed,GPU))
        require(all(digest(p[k]) for k in ('priority_proof','resource_proof')))
        require(p['mode']!='exclusive')
        require(p['mode']=='group_idle' or digest(p['peak_proof']))
        require(p['host_bytes']>=self.release['memory_bytes'])
        if not self.current() or p['expires_ns']>self.release['expires_ns']:return False
        if shutil.disk_usage(ROOT).free<self.release['free_bytes']:return False
        def q(arg):
            return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',arg,'--format=csv,noheader,nounits'],
                env={'PATH':'/usr/bin'},text=True,timeout=10).strip()
        samples=[]
        for i in range(2):
            if i:time.sleep(1)
            u,d,f,t=map(str.strip,q('--query-gpu=uuid,driver_version,memory.free,utilization.gpu').split(','))
            require(u==GPU and d=='610.57.04')
            busy=bool(q('--query-compute-apps=pid')) or int(t)>0
            credit=credit30(p)
            ram=available30()
            now=time.time_ns()
            if not room30(p,now,int(f),busy,ram,credit,0,94*2**30):return False
            samples.append([now,int(f),int(t),busy,ram,credit])
        self.admission=dict(priority=self.release['priority_sha'],mode=p['mode'],samples=samples)
        return True
    def hp07_and_wfo_clear(self):
        x=self.priority()
        return x['hp07_clear'] is True and x['wfo_clear'] is True
    def lease_current(self):
        p=self.priority()
        return (self.busy and self.current() and p['run']==RUN and p['seed']==self.seed and
                p['gpu']==GPU and p['mode'] in ('shared','exclusive','group_idle') and p['exclusive'] is (p['mode']=='exclusive') and p['from_ns']<=time.time_ns()<p['expires_ns'] and
                self.hp07_and_wfo_clear())
    @contextmanager
    def resources(self,req):
        if self.role=='pair':
            yield self
            return
        # The external priority record is independently pinned. This lock serializes only this line.
        fd=os.open(self.path,os.O_RDONLY|os.O_NOFOLLOW)
        try:
            fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            self.busy=True
            yield self
        finally:
            self.busy=False
            os.close(fd)
    def isolated_commands(self,req,d,grant,reader_only):
        reader,proofs=reader_only
        require(d==self.stage and reader==('history' if self.role=='predict' else 'pair'))
        require(sha(pack(proofs))==req['h5_index'])
        start,closure,z=accepted_origin(*self.origin_pins())
        require(z==CLOSED and closure['roster']==req['roster'])
        result={}
        for role in ((reader,'predict') if reader=='history' else (reader,)):
            predict=role=='predict'
            model=self.release['model'] if predict else None
            token=dict(role=role,request=req,grant=grant,release=self.release_sha,source=self.source_sha,model=model)
            if not predict:token.update(snapshot=proofs,closure=closure)
            self.envelopes[role]=token
            args=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv',
                  '--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64',
                  '--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(ENV),str(ENV),
                  '--ro-bind',str(CODE),'/cpu','--ro-bind',str(APP),'/app','--chdir','/app']
            selected=mounts(role,self.pin,self.rows,model)
            variables=dict(PATH='/usr/bin',CUDA_VISIBLE_DEVICES='0' if predict else '',OPENBLAS_NUM_THREADS='1',
                           MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',HDF5_PLUGIN_PATH='/nonexistent',HOME='/tmp')
            if predict:
                import pwd
                login=pwd.getpwuid(os.getuid()).pw_name
                if os.getuid()!=os.geteuid() or login!='thsxw':raise PermissionError('identity')
                variables.update(LOGNAME=login,CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',
                                 PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',PYTHONHASHSEED=str(self.seed))
                args+=deps241.arguments(model['pyvenv_sha256'])
                self.preflight_imports(model,args,variables)
                for dev in DEVICES:args+=['--dev-bind',dev,dev]
                args+=['--bind',str(d/'runtime'),'/live']
            args+=['--ro-bind',str(d/(role+'.json')),'/ticket','--ro-bind',str(d/'START.json'),'/start']
            for k,v in variables.items():args+=['--setenv',k,v]
            for p,target in selected:
                require(p.resolve(strict=True)==p and p.is_file() and os.access(p,os.R_OK))
                args+=['--ro-bind',str(p),str(target)]
            if role!='history':args+=['--bind',str(d/'out'),'/out']
            # -I would silently ignore the ordered training hash seed in the GPU process.
            args+=[str(deps241.PRED if predict else PY),'-Bsu' if predict else '-IB','/app/worker241.py',role,grant,self.source_sha]
            result[role]=args
        return result
    def commit_tickets(self,req,d,grant,token):
        require(self.current() and d==self.stage and grant==self.reviewed_grant(req))
        if self.role=='predict':require(self.lease_current())
        require(hashed(d/'START.json')==token)
        if self.role=='predict':(d/'runtime').mkdir(mode=0o700)
        for role,obj in self.envelopes.items():
            create(d/(role+'.json'),pack(dict(**obj,start_sha=token)))
        syncdir(d)
        self.envelopes.clear()
    def verify_runtime(self,req,d,grant):
        f=d/'runtime/live.json'
        local(f,0o600)
        live=json.loads(f.read_bytes())
        require(live['request']==req and live['grant']==grant and live['uuid']==GPU)
        approved=self.release['model']['libraries']
        require(live['interpreter']==str(deps241.PRED) and live['pth']==deps241.PTH_SHA)
        require(live['dependency_index']==deps241.INDEX and live['pyvenv_sha256']==self.release['model']['pyvenv_sha256'])
        require(all(n in live['imports'] for n in deps241.REQUIRED))
        require(live['precision']=='highest' and live['libraries'])
        require(all(approved.get(n)==h for n,h in live['libraries'].items()))
        return create(d/'RUNTIME.json',pack(dict(grant=grant,live=hashed(f),admission=self.admission)))

def run(seed,role,release_sha,source_sha):
    # Trusted parent supplies both independently authenticated pins. Never accept an unsigned fallback.
    require(socket.gethostname()==HOST and os.getuid()==os.geteuid()==UID)
    require(sys.flags.isolated and sys.dont_write_bytecode and Path(sys.executable)==PY)
    require(Path(__file__).resolve()==APP/'site241.py')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    local(ROOT,0o700,True)
    local(APP,0o500,True)
    check_code(PACKAGE)
    from integrity import verify
    verify(APP,source_sha)
    site=Site(seed,role,release_sha,source_sha)
    require(Site.existing_metadata_snapshot is LiveMetadata.existing_metadata_snapshot)
    if not site.current():return 'queued'
    if role=='predict' and not (site.gpu0_released() and site.hp07_and_wfo_clear()):return 'queued'
    if role=='pair' and not site.pair_ready():return 'queued'
    return run_one(site,seed,role)
