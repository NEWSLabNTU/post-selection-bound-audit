"""Run one externally signed phase under tmux. No signature authority in this tree.
External reviewer verifies signer, signature, immutable program tree and permitted scope before invocation."""
import hashlib,json,os,sys,socket,platform,re,resource,fcntl
from pathlib import Path as P
ROOT=P(__file__).resolve().parent.parent
HERE=P(__file__).resolve().parent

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
    from forward142 import recheck_projection
    from port241 import seed_check as recheck_seed
    p=recheck_projection(ctx,prior)
    return {int(name[1:]):recheck_seed(ctx,int(name[1:]),p,prior[name]) for name in ORDER[3:] if name in prior}


def run(stage,inventory_sha,permit_sha):
    need(stage in ORDER)
    return _run(stage,inventory_sha,permit_sha,None)


def _run(stage,inventory_sha,permit_sha,authority):
    global STARTED
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ.get('TMUX'))
    transfer={'send_history':'project',**{'receive_'+s:s for s in ORDER[3:]}}
    moving=stage in transfer
    need((stage in ('build','compare','project','apply') or moving) and os.getuid()==os.geteuid()==1000090)
    need(ROOT.parent==P('/home/thsxw') and ROOT!=P('/home/thsxw/cl999_heldout_build'))
    need(socket.gethostname()=='newslab-server-241' and platform.machine()=='x86_64')
    app=stage=='apply'
    need(not STARTED and HERE==ROOT/'code')
    need(((app or moving) and authority is not None) or (stage in ORDER[:3] and authority is None))
    for suffix in ['access','stop','done']:
        need(not os.path.lexists(ROOT/(stage+'.'+suffix+'.json')))
    permit=load(verified(ROOT/'authority'/(stage+'.json'),permit_sha))
    need(permit['scope']=='Wayformer-nuPlan-7b' and permit['phase']==stage and permit['owner']
         and permit['signed_at'] and permit['item13_sha256'] and permit['inventory_sha256']==inventory_sha
         and permit['truth_join'] is False and permit['attempt']==1)
    verified(ROOT/'authority/item13.md',permit['item13_sha256'])
    bundle=load(verified(ROOT/'inventory.json',inventory_sha))
    cfg=bundle['241']
    need(set(bundle)=={'241','142'} and bundle['142']['host']=='arm-a100')
    need(cfg['peer']['sources']==bundle['142']['sources'] and cfg['peer']['mig_uuid']==bundle['142']['mig_uuid'])
    need(cfg['python']==sys.executable==cfg['writer_static']['python'])
    need(cfg['grouping_sha256']=='96334abe06a097a9464e33a9a1586ff5f1f43d43dc7a53bdb51728804c9038bb')
    need('roster' not in cfg and cfg['peer']['mig_uuid']=='MIG-1f985427-c4d5-5325-8248-9d6294931ce8')
    need(cfg['origin']=='/home/thsxw/cl999_heldout_build')
    need(cfg['state']=='BOUND' and complete({k:cfg[k] for k in ('grouping_proof','grid','sources','converted_sdc_identity',
           'origin','anchor_grid','peer','writer','writer_static','models','projector','environment','input_roots')}))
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
    required.update(('speed.py','port241.py','reference241.py','keys241.py','split.py',
                     'anchor_keys_v1.py','return_bridge.py','receive.py'))
    for k,h in [('eligibility_v1_0_1.py','0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'),
                ('registered_counts.py','c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9'),
                ('anchor_keys_v1.py','4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e')]:
        need(cfg['sources'][k]==h)
    required.update(('attach241.py','synthetic_validation.py','roster22.py'))
    need(cfg['sources']['synthetic_validation.py']=='e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a')
    need(cfg['sources']['roster22.py']=='8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8')
    need(cfg['sources']['forward142.py']==cfg['peer']['sources']['forward142.py']=='e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88')
    need(required<=set(cfg['sources']))
    env=ctx.read(cfg['environment'])
    need(env['python']==sys.version and env['arch']==platform.machine() and env['uname']==platform.release())
    need(digest(P(sys.executable).resolve())==env['exe_sha256']=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    for dep in env['runtime_files']:ctx.file(dep)
    need(bool(env['runtime_files']))
    import subprocess
    host_cpu=subprocess.check_output(['lscpu'],env={'PATH':'/usr/bin:/bin','LC_ALL':'C'},text=True)
    need(env['cpu_model'] and env['cpu_model'] in host_cpu and env['arch']=='x86_64')
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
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
    names=ORDER[:ORDER.index(transfer[stage])+1] if moving else ORDER if app else ORDER[:ORDER.index(stage)]
    importing=moving and transfer[stage]!='project'
    prior=None if importing else check_chain(ctx,names)
    if not importing and (moving or app or stage in ORDER[2:]):
        need(permit['accepted_comparison']==prior['compare']['comparison']['sha256'])
    access=dict(inventory=inventory_sha,permit=permit_sha,phase=stage)
    if app:access['grant']=token
    ctx.save(stage+'.access',access)
    STARTED=True
    sys.path.insert(0,str(HERE))
    import attach241
    if moving:
        # The verified, single-use broker owns peer authentication, failure retention and channel closure.
        with authority.verified_channel(ctx,inventory_sha,permit_sha) as channel:
            if importing:
                prior=authority.prebind(ctx,channel,names,check_chain)
                need(permit['accepted_comparison']==prior['compare']['comparison']['sha256'])
            result=attach241.exchange(ctx,prior,channel,transfer[stage])
            channel.finish(result)  # Require authenticated closure before phase.done.
    elif app:
        attach241.restore(ctx,prior)
        need(permit['batch']==prior['project']['batch'])
        from port241 import localize
        from wfledger.history import load_cache_index
        idx=load_cache_index(ctx.root/'cache',prior['project']['cache_sha256'])
        local=localize(ctx,prior,idx)
        result=application(ctx,local,authority,token)
    elif stage=='build':
        from build142 import build
        cfg['roster']=attach241.build_roster(ctx)
        result=build(ctx)
        result['roster']=cfg['roster']
    elif stage=='compare':
        from build142 import audit
        attach241.restore(ctx,prior)
        result=audit(ctx,prior['build'])
    elif stage=='project':
        from build142 import project
        from forward142 import lock_controls
        attach241.restore(ctx,prior)
        result=project(ctx,prior['build'],prior['compare'])
        result['preflight']=lock_controls(ctx,result)
        from wfledger.history import load_cache_index
        result['batch']=attach241.batch(ctx,result,load_cache_index(ctx.root/'cache',result['cache_sha256']))
    else:
        raise ValueError('wrong host')
    ctx.save(stage+'.done',dict(phase=stage,status='PASS',inventory=inventory_sha,
             item13=permit['item13_sha256'],permit=permit_sha,private=result))
def exchange_from_verified_bootstrap(authority):
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    g=authority.verified_transfer_for_this_process()
    need(g.phase in ['send_history']+['receive_'+s for s in ORDER[3:]])
    try:
        _run(g.phase,g.inventory,g.permit,authority)
    except BaseException:
        if STARTED:new(ROOT/(g.phase+'.stop.json'),dict(status='STOP',phase=g.phase))
        raise SystemExit(2) from None
    raise SystemExit(0)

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
