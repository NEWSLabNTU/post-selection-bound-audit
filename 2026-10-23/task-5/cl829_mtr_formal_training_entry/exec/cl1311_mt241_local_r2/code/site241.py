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

def gpu():
    def query(args):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',args,'--format=csv,noheader,nounits'],
                                       env={'PATH':'/usr/bin'},text=True).strip()
    return query('--query-gpu=uuid'),query('--query-compute-apps=pid')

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
        require(type(r['expires_ns']) is int and time.time_ns()<r['expires_ns'])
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
                (self.role=='pair' or (self.lease_current() and self.hp07_and_wfo_clear() and self.gpu0_released())))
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
    def priority(self):
        return record(ROOT/'GPU0.priority.json',self.release['priority_sha'])
    def gpu0_released(self):
        uuid,pids=gpu()
        require(uuid==GPU)
        return not pids and self.priority()['gpu0_released'] is True
    def hp07_and_wfo_clear(self):
        x=self.priority()
        return x['hp07_clear'] is True and x['wfo_clear'] is True
    def lease_current(self):
        p=self.priority()
        return (self.busy and self.current() and p['run']==RUN and p['seed']==self.seed and
                p['gpu']==GPU and p['exclusive'] is True and time.time_ns()<p['expires_ns'] and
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
                variables.update(CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',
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
        return create(d/'RUNTIME.json',pack(dict(grant=grant,live=hashed(f))))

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
    if role=='predict' and not (site.gpu0_released() and site.hp07_and_wfo_clear()):return 'queued'
    return run_one(site,seed,role)
