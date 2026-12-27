"""Run one externally signed phase under tmux. No signature authority in this tree.
External reviewer verifies signer, signature, immutable program tree and permitted scope before invocation."""
import hashlib,json,os,sys,socket,platform,re,resource,fcntl
from pathlib import Path as P
ROOT=P('/tmp3/thsxw_wf/wf1206')
HERE=P(__file__).resolve().parent
PY='/home/thsxw/cl464/venv310/bin/python'
ORDER=['build','compare','project','s20261006','s20261007','s20261008']
STARTED=False

def need(value):
    if not value:raise ValueError('refused')
def digest(path):
    d=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):d.update(b)
    return d.hexdigest()
def verified(path,h):
    need(re.fullmatch('[a-f0-9]{64}',h) and path.is_absolute() and path.resolve()==path and digest(path)==h)
    return path
def load(path):
    def unique(items):
        need(len(dict(items))==len(items))
        return dict(items)
    return json.loads(path.read_bytes(),object_pairs_hook=unique)
def new(path,value):
    with path.open('xb') as f:
        f.write((json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode())
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(path.parent,os.O_DIRECTORY)
    os.fsync(fd)
    os.close(fd)
def complete(x):
    if x is None or x=='':return False
    if isinstance(x,dict):return all(complete(v) for v in x.values())
    if isinstance(x,list):return all(complete(v) for v in x)
    return True

class Context:
    digest=staticmethod(digest)
    root=ROOT
    def __init__(self,config,permit):
        self.config=config
        self.permit=permit
    def file(self,binding):
        path=P(binding['path'])
        need(any(P(root) in path.parents for root in self.config['input_roots']+[str(ROOT)]))
        return verified(path,binding['sha256'])
    def read(self,binding):return load(self.file(binding))
    def bound(self,path):
        need(ROOT in path.parents and path.resolve()==path)
        return dict(path=str(path),sha256=digest(path))
    def output(self,path):return self.read(self.bound(path))
    def save(self,stem,data):
        path=ROOT/(stem+'.json')
        new(path,data)
        return self.bound(path)

def check_chain(ctx,names):
    pins=ctx.permit['prior']
    inv=ctx.permit['inventory_sha256']
    item=ctx.permit['item13_sha256']
    need(set(pins)==set(names))
    prior={}
    for name in names:
        prev=load(verified(ROOT/(name+'.done.json'),pins[name]))
        need(not os.path.lexists(ROOT/(name+'.stop.json')))
        need(prev['phase']==name and prev['inventory']==inv and prev['status']=='PASS' and prev['item13']==item)
        old=load(verified(ROOT/'authority'/(name+'.json'),prev['permit']))
        need(old['scope']=='Wayformer-nuPlan-7b' and old['phase']==name and old['attempt']==1
             and old['owner'] and old['signed_at'] and old['truth_join'] is False and old['item13_sha256']==item
             and old['inventory_sha256']==inv and old['prior']=={k:pins[k] for k in prior})
        if name in ORDER[2:]:need(old['accepted_comparison']==prior['compare']['comparison']['sha256'])
        access=ctx.output(ROOT/(name+'.access.json'))
        need(access==dict(inventory=inv,permit=prev['permit'],phase=name))
        prior[name]=prev['private']
    return prior


def reopen(ctx,prior):
    from forward142 import recheck_projection,recheck_seed
    p=recheck_projection(ctx,prior)
    return {int(name[1:]):recheck_seed(ctx,int(name[1:]),p,prior[name]) for name in ORDER[3:] if name in prior}


def run(stage,inventory_sha,permit_sha):
    need(stage in ORDER)
    return _run(stage,inventory_sha,permit_sha,None)


def _run(stage,inventory_sha,permit_sha,authority):
    global STARTED
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ.get('TMUX'))
    need(sys.executable==PY and socket.gethostname()=='arm-a100' and platform.machine()=='aarch64')
    app=stage=='apply'
    need(not STARTED and HERE==ROOT/'code')
    need((app and authority is not None) or (stage in ORDER and authority is None))
    for suffix in ['access','stop','done']:
        need(not os.path.lexists(ROOT/(stage+'.'+suffix+'.json')))
    permit=load(verified(ROOT/'authority'/(stage+'.json'),permit_sha))
    need(permit['scope']=='Wayformer-nuPlan-7b' and permit['phase']==stage and permit['owner']
         and permit['signed_at'] and permit['item13_sha256'] and permit['inventory_sha256']==inventory_sha
         and permit['truth_join'] is False and permit['attempt']==1)
    verified(ROOT/'authority/item13.md',permit['item13_sha256'])
    cfg=load(verified(ROOT/'inventory.json',inventory_sha))
    need(cfg['state']=='BOUND' and complete({k:cfg[k] for k in ('roster','grid','sources','converted_sdc_identity',
           'converter','conversion_config','writer','writer_static','models','projector','environment','input_roots')}))
    need(cfg['root']==str(ROOT) and cfg['host']==socket.gethostname() and cfg['recordings']==243)
    need(cfg['grid']['sha256']=='bc71ee8074bd98b4f1eaa04adf95cc1fa97047bef4ba8178eb95c10c5b349283')
    need(cfg['converted_sdc_identity']=='ego' and cfg['selected_csv']['sha256']=='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494')
    ctx=Context(cfg,permit)
    ctx.file(cfg['grid'])
    for rel,h in cfg['sources'].items():
        path=HERE/rel
        need(HERE in path.parents)
        verified(path,h)
    required={'convert142.py','phase.py','census.py','build142.py','forward142.py','control04.py','model.py','production_ledger_r6.py',
              'production_ledger_r3.py','project_r2.py','controls_r5.py','prechecks_r2.py','r6_scope.py',
              'eligibility_v1_0_1.py','registered_counts.py','wfledger/adapter.py','wfledger/ledger.py',
              'wfledger/storage.py','wfledger/preflight.py','wfledger/history.py','wfledger/__init__.py'}
    required.update(['actions.py', 'apply_session.py', 'bridge.py', 'census.py', 'cl162/__init__.py', 'cl162/core.py', 'cl162/features_v1.py', 'cl240_core.py', 'cl243_core.py', 'cl244_core.py', 'cl247_core.py', 'cl248_core.py', 'cl253_core.py', 'cl259_core.py', 'cl449/__init__.py', 'cl449/inputs.py', 'handoff.py', 'project_r2.py'])
    required.add('speed.py')
    need(required<=set(cfg['sources']))
    env=ctx.read(cfg['environment'])
    need(env['python']==sys.version and env['arch']==platform.machine() and env['uname']==platform.release())
    need(digest(P(sys.executable).resolve())==env['exe_sha256'])
    for dep in env['runtime_files']:ctx.file(dep)
    need(bool(env['runtime_files']))
    import subprocess
    host_cpu=subprocess.check_output(['lscpu'],env={'PATH':'/usr/bin:/bin','LC_ALL':'C'},text=True)
    need(env['cpu_model']=='Neoverse-N1' and env['cpu_model'] in host_cpu)
    if app or stage in ORDER[:3]:need(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    else:need(permit['coordinator_clearance'] and permit['minimum_free_MiB']>0)
    stat=os.statvfs(ROOT)
    need(stat.f_bavail*stat.f_frsize>=permit['required_free_bytes']>0 and stat.f_favail>=permit['required_inodes']>0)
    lock=os.open(ROOT/'access.lock',os.O_CREAT|os.O_RDWR,0o600)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    # A single-use process holds this descriptor through commit/STOP and exits.
    for suffix in ['access','stop','done']:
        need(not os.path.lexists(ROOT/(stage+'.'+suffix+'.json')))
    if app:
        from apply_session import consume,application
        token=consume(authority,ctx,inventory_sha,permit_sha)
    prior=check_chain(ctx,ORDER if app else ORDER[:ORDER.index(stage)])
    if app or stage in ORDER[2:]:
        need(permit['accepted_comparison']==prior['compare']['comparison']['sha256'])
    access=dict(inventory=inventory_sha,permit=permit_sha,phase=stage)
    if app:access['grant']=token
    ctx.save(stage+'.access',access)
    STARTED=True
    sys.path.insert(0,str(HERE))
    if app:
        result=application(ctx,prior,authority,token)
    elif stage=='build':
        from build142 import build
        result=build(ctx)
    elif stage=='compare':
        from build142 import audit
        result=audit(ctx,prior['build'])
    elif stage=='project':
        from build142 import project
        from forward142 import lock_controls
        result=project(ctx,prior['build'],prior['compare'])
        result['preflight']=lock_controls(ctx,result)
    else:
        reopen(ctx,prior)
        from forward142 import forward
        result=forward(ctx,int(stage[1:]),prior['project'],prior)
    ctx.save(stage+'.done',dict(phase=stage,status='PASS',inventory=inventory_sha,
             item13=permit['item13_sha256'],permit=permit_sha,private=result))
if __name__=='__main__':
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    try:run(*sys.argv[1:])
    except BaseException:
        stage=sys.argv[1] if len(sys.argv)>1 else ''
        if STARTED:
            try:new(ROOT/(stage+'.stop.json'),dict(status='STOP',phase=stage))
            except BaseException:pass
        sys.exit(2)
