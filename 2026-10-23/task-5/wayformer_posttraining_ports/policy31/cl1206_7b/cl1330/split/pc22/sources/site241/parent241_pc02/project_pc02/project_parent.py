"""Independent PC candidate for an authenticated, isolated 241 project only.
No CLI, credentials, issue, transfer, fitting or scoring. External issuer verifies
the order, real PC acceptances and scope before placement. Launcher owns the
dedicated session, environment, precheck, parent wait and terminal retention.
"""
import fcntl, hashlib, importlib.util, os, resource, stat, sys, time, types
from pathlib import Path
R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
LIB=R/'project_lib'
PKG=LIB/'cl131'
TMP=R/'project_tmp'
ISSUE='WF7B241_PROJECT_A01'
STAGE='project'
PAIR='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
FIRST='bde3a2f0596d85d278faaaca0f44857c170cd07b2c3719b12ccd32b2c10039f3'
JOINT='c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5'
BUILD_ORDER='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8'
PHASE='0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa'
ARCHIVE='152e2c4becc83f8c8ec368fefa3b249dd99a04895d3410d0de3834c956b2bc8c'
THREE={'__init__.py':'989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
       'common.py':'26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
       'native_rows.py':'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
OUTPUTS=('common_windows','projection_inputs','SPEED_WINDOWS','B10_ORDERS','inputs','batch')
def need(x):
    if not x:raise ValueError('PROJECT HOLD')

def record(kind):
    return A/('first241.project.'+kind+'.json')

def first():
    need(Path(__file__)==R/'project_parent.py')
    p=R/'finish_first.py'
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and s.st_nlink==1)
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==FIRST)
    f=types.ModuleType('finish_first')
    f.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(f))
    return f

def no_stop(m):
    for stage in ('build','compare','project'):
        m.absent(A/(stage+'01.hold'))
        m.absent(A/('first241.'+stage+'.hold.json'))
        m.absent(R/(stage+'.stop.json'))
    m.absent(R/'compare.rejected.json')
    m.absent(R/'custody_before/STOP')
    m.absent(A/'install.hold.json')

def context(raw,pin):
    f=first()
    m=f.site()
    no_stop(m)
    g=m.parse(m.check(raw,pin))
    need(m.pack(g)==raw and g['phase']==STAGE and g['issue']==ISSUE and g['root']==str(R))
    need(g['truth_join'] is False and m.pack(g['attempt'])==b'1' and g['item13_sha256']==m.ITEM)
    need(g['inventory']==PAIR and g['accepted']==f.ACCEPT and g['installation']==f.INSTALL)
    need(g['parent_sha256']==f.PARENT and g['entry_sha256']==m.TRUST and g['project_only_sha256']==ARCHIVE)
    need(g['analysis']==m.ANALYSIS and g['analysis_seal_sha256']==m.SEAL and g['joint_seal_sha256']==JOINT)
    need(g['analysis_sealed_ns']==m.SEALED_NS<=time.time_ns() and g['build_order']==BUILD_ORDER)
    need(g['exclusive_continuity'] is True and g['precheck_before_authorization'] is True)
    need(g['custody_chain_sha256']==f.ACCEPT and g['s05_limit_bytes']==137438953472)
    need(g['log_sha256']==g['compare_accepted_sha256'] and g['finish']==g['project_parent_sha256'])
    for k in ('grant_sha256','review_sha256','s05_sha256','accepted_comparison','permit','meter_sha256'):
        m.pin(g[k])
    m.read(R/'project_parent.py',m.pin(g['project_parent_sha256']))
    m.read(R/'meter_project.py',g['meter_sha256'])
    return f,m,g

def check_start(m,g):
    no_stop(m)
    need(g['issue']==ISSUE and g['phase']==STAGE and g['inventory']==PAIR)
    need(os.environ.get('TMUX','').startswith(str(A/'project01.sock')+','))
    need(all(os.environ.get(k)==str(TMP) for k in
             ('HOME','TMPDIR','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR')))
    m.directory(TMP)
    need(TMP.stat().st_dev==2065)
    for name in (*OUTPUTS,'project.access','project.done'):m.absent(R/(name+'.json'))
    for k in ('submit','spent','pending','exit','hold'):m.absent(record(k))
    m.absent(R/'cache')
    m.valid_window(g)

def dependencies(m):
    m.directory(LIB)
    m.directory(PKG)
    need(set(LIB.iterdir())=={PKG} and set(PKG.iterdir())=={PKG/n for n in THREE})
    need(not any(k=='cl131' or k.startswith('cl131.') for k in sys.modules))
    return {n:m.read(PKG/n,h) for n,h in THREE.items()}

def preload(buffers):
    for file,digest in THREE.items():
        raw=buffers[file]
        need(hashlib.sha256(raw).hexdigest()==digest)
        name='cl131' if file=='__init__.py' else 'cl131.'+Path(file).stem
        need(name not in sys.modules)
        p=PKG/file
        spec=importlib.util.spec_from_file_location(name,p)
        mod=importlib.util.module_from_spec(spec)
        sys.modules[name]=mod
        exec(compile(raw,str(p),'exec'),vars(mod))
        need(sys.modules[name] is mod and mod.__file__==str(p))
        if name!='cl131':setattr(sys.modules['cl131'],p.stem,mod)

def accepted(m,g,stage,raw):
    x=m.parse(m.check(raw,g[stage+'_accepted_sha256']))
    need(m.pack(x)==raw and x['order']==m.pin(g[stage+'_order']) and x['truth_join'] is False)
    need(x['compare_permit' if stage=='build' else 'project_permit'] is False)
    b,r,t=(x[k] for k in ('begin','ready','terminal'))
    need(all(type(a['n']) is int and m.pack(a['rc'])==b'0' for a in (b,r,t)))
    need(b['n']<r['n']<t['n'])
    y=x['receipt']
    need(t['stdout']==m.H(m.pack(y)+b'\n') and y['status']=='COMPLETE' and m.pack(y['wait_rc'])==b'0')
    need(y['issue']=='WF7B241_'+stage.upper()+'_A01' and y['order']==x['order'])
    h=m.pin(g[stage+'_receipt_sha256'])
    need(h==y['receipt_sha256'] and y['exit_sha256']==m.pin(g[stage+'_exit_sha256']))
    need(y['done']==m.pin(g[stage+'_done_sha256']) and y['ended_ns']<g['not_before_ns'])
    need(m.parse(m.read(A/(stage+'01.ready')))==dict(exit=h,order=x['order']))
    need(m.read(A/(stage+'01.exit'),h)==m.pack({k:v for k,v in y.items() if k!='receipt_sha256'}))
    old=m.parse(m.read(m.record(stage,'exit'),y['exit_sha256']))
    need(old['phase']==stage and old['issue']==y['issue'] and old['status']=='EXIT_ZERO' and m.pack(old['rc'])==b'0')
    need(old['inventory']==PAIR and old['accepted']==m.ACCEPTED and old['grant']!=g['grant_sha256'])
    need(all(m.pin(y[k])==old[k] for k in ('spent','pending','done','access')))
    prior=m.parse(m.read(A/(stage+'01.order'),x['order']))
    need(prior['permit']==old['permit'] and prior['grant_sha256']==old['grant'])
    if stage=='build':
        need(b['n']==10448 and y['checked']['types'] is True and y['checked']['visualization'] is True)
    else:
        need(all(prior[k]==g[k] for k in ('build_order','build_exit_sha256','build_done_sha256',
             'build_accepted_sha256','build_receipt_sha256','joint_seal_sha256')))
        z=y['checked']
        need(z['pass'] is True and z['windows']==4817 and z['bits_checked']==144510)
        need(m.pin(z['comparison_sha256'])==g['accepted_comparison'])
        m.pin(z['coverage_sha256'])
    return b['n'],t['n']

def verify(m,g,comparison):
    old=accepted(m,g,'build',m.read(A/'compare01.build',m.pin(g['build_accepted_sha256'])))
    new=accepted(m,g,'compare',comparison)
    need(old[1]<new[0])
    m.read(A/'item13.md',m.ITEM)
    cfg=m.parse(m.read(R/'inventory.json',PAIR))['241']
    need(cfg['state']=='BOUND' and cfg['root']==str(R) and cfg['sources']['phase.py']==PHASE)
    for k in ('models','input_roots','selected_csv'):need(cfg[k]==g[k])
    need(cfg['writer_static']['limit_bytes']==g['s05_limit_bytes'])
    permit=m.parse(m.read(A/'project.json',g['permit']))
    need(permit['prior']==dict(build=g['build_done_sha256'],compare=g['compare_done_sha256']))
    need(permit['scope']=='Wayformer-nuPlan-7b' and permit['inventory_sha256']==PAIR)
    for k in ('phase','truth_join','attempt','item13_sha256','owner','signed_at',
              'required_free_bytes','required_inodes','accepted_comparison'):
        need(m.pack(permit[k])==m.pack(g[k]))
    need(g['owner'] and g['signed_at'])
    return cfg,permit

def before(compare_accepted_bytes,authenticated_order,verified_sha256):
    f,m,g=context(authenticated_order,verified_sha256)
    m.valid_window(g)
    verify(m,g,compare_accepted_bytes)
    dependencies(m)
    need(f.before(m.read(A/'build01.own',f.ACCEPT),m.read(A/'build01.install',f.INSTALL),PAIR) is True)
    no_stop(m)
    m.valid_window(g)
    return True

def project_result(m,phase,cfg,permit,g):
    from forward142 import recheck_projection
    import split
    from wfledger.history import load_cache_index
    ctx=phase.Context(cfg,permit)
    prior=phase.check_chain(ctx,['build','compare'])
    need(prior['compare']['comparison']['sha256']==g['accepted_comparison'])
    bound=m.phase_files(STAGE,g)
    doc=m.parse(m.read(R/'project.done.json',bound['done']))
    prior['project']=doc['private']
    p=recheck_projection(ctx,prior)
    need(p['windows']==4817 and type(p['actions']) is int and p['actions']>=4817)
    need(p['batch']==ctx.bound(R/'batch.json'))
    cache=load_cache_index(R/'cache',p['cache_sha256'])
    result=split.project_pin(p,cache)
    members=split.cache_members(cache,p['cache_sha256'])
    need(len(members)==4818 and members['cache/INDEX.json']==result['cache_sha256'])
    for row in cache['windows']:
        need(members.get('cache/'+row['window_id']+'.npz')==m.pin(row['shard_sha256']))
    manifest=m.pin(split.canonical_hash(members))
    need(manifest!=result['cache_sha256'])
    need(result['comparison_sha256']==g['accepted_comparison'])
    return dict(bound,project_pin=result,manifest_sha256=manifest,batch_sha256=m.pin(p['batch']['sha256']))

def worker(m,g,cfg,permit,submit,package):
    with open(os.devnull,'r+b') as f:
        for fd in (0,1,2):os.dup2(f.fileno(),fd)
    no_stop(m)
    space=m.available(g)
    m.valid_window(g)
    spent=m.put(record('spent'),dict(submit=submit,grant=g['grant_sha256'],permit=g['permit'],
        inventory=PAIR,s05=g['s05_sha256'],limit=g['s05_limit_bytes'],space=space,spent_ns=time.time_ns()))
    preload(package)
    phase=m.module('code/phase.py',PHASE)
    need(phase.ROOT==R and not phase.STARTED)
    try:
        phase.run(STAGE,PAIR,g['permit'])
        need(phase.STARTED)
        out=project_result(m,phase,cfg,permit,g)
        no_stop(m)
        m.put(record('pending'),dict(out,spent=spent))
    except BaseException:
        if phase.STARTED and not os.path.lexists(R/'project.stop.json'):
            phase.new(R/'project.stop.json',dict(status='STOP',phase=STAGE))
        raise

def run_once(authenticated_order,*,verified_sha256,accepted_bytes):
    f,m,g=context(authenticated_order,verified_sha256)
    own=m.accepted(accepted_bytes)
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    fd=os.open(A,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        check_start(m,g)
        m.check_root(own)
        cfg,permit=verify(m,g,m.read(A/'project01.compare',g['compare_accepted_sha256']))
        package=dependencies(m)
        trusted=m.module('trust241.py',m.TRUST)
        assets=trusted.tree(R,g)
        need(cfg['sources']=={n[5:]:h for n,h in assets.items() if n.startswith('code/')})
        trusted.packages()
        space=m.available(g)
        m.valid_window(g)
        submit=m.put(record('submit'),dict(order=verified_sha256,accepted=f.ACCEPT,
                      phase=STAGE,space=space,submitted_ns=time.time_ns()))
        rc=None
        try:
            pid=os.fork()
            if pid==0:
                try:worker(m,g,cfg,permit,submit,package)
                except BaseException:os._exit(2)
                os._exit(0)
            waited,status=os.waitpid(pid,0)
            rc=os.waitstatus_to_exitcode(status)
            need(waited==pid and rc==0)
            no_stop(m)
            m.check_root(own)
            spent=m.read(record('spent'))
            need(m.parse(spent)['submit']==submit)
            pending=m.read(record('pending'))
            y=m.parse(pending)
            need(y['spent']==m.H(spent) and y['project_pin']['comparison_sha256']==g['accepted_comparison'])
            need(m.pin(y['manifest_sha256'])!=y['project_pin']['cache_sha256'])
            need(m.phase_files(STAGE,g)==dict(access=y['access'],done=y['done']))
            fs=os.statvfs(R)
            entry=dict(y,phase=STAGE,issue=ISSUE,grant=g['grant_sha256'],status='EXIT_ZERO',rc=rc,
                submit=submit,accepted=f.ACCEPT,inventory=PAIR,permit=g['permit'],pending=m.H(pending),
                s05=g['s05_sha256'],s05_limit_bytes=g['s05_limit_bytes'],remaining_bytes=fs.f_frsize*fs.f_bavail,
                remaining_inodes=fs.f_favail,ended_ns=time.time_ns())
            return dict(entry,exit_sha256=m.put(record('exit'),entry))
        except BaseException:
            m.put(record('hold'),dict(submit=submit,rc=rc,stopped_ns=time.time_ns()))
            raise
    finally:os.close(fd)

def after(stage,result,authenticated_order,verified_sha256):
    need(stage==result['stage']==STAGE)
    f,m,g=context(authenticated_order,verified_sha256)
    e=result['parent']
    need(e['phase']==STAGE and e['issue']==ISSUE and e['accepted']==m.ACCEPTED and e['inventory']==PAIR)
    need(e['status']=='EXIT_ZERO' and m.pack(e['rc'])==b'0' and e['s05_limit_bytes']==g['s05_limit_bytes'])
    need(e['grant']==g['grant_sha256'] and e['permit']==g['permit'] and e['s05']==g['s05_sha256'])
    def doc(k,h):return m.parse(m.read(record(k),m.pin(h)))
    need(m.pack(doc('exit',e['exit_sha256']))==m.pack({k:v for k,v in e.items() if k!='exit_sha256'}))
    submit=doc('submit',e['submit'])
    need(submit['order']==verified_sha256 and submit['phase']==stage and submit['accepted']==m.ACCEPTED)
    spent=doc('spent',e['spent'])
    need(all(spent[k]==e[k] for k in ('submit','grant','permit','inventory','s05')) and spent['limit']==g['s05_limit_bytes'])
    need(doc('pending',e['pending'])=={k:e[k] for k in ('access','done','spent','project_pin','batch_sha256','manifest_sha256')})
    close=doc('s05_close',result['summary_sha256'])
    need(close['stage']==stage and close['status']=='EXIT_ZERO' and close['parent_exit']==e['exit_sha256'])
    need(close['order']==verified_sha256 and close['trace_sha256']==result['trace_sha256'])
    trace=m.read(record('s05').with_suffix('.jsonl'),m.pin(result['trace_sha256']))
    need(len(trace)==close['trace_bytes']==result['trace_bytes'])
    rows=[m.parse(line) for line in trace.splitlines()]
    need(len(rows)==result['samples']>=2 and rows[-1]['outcome']=='EXIT_ZERO')
    need(rows[0]['order']==verified_sha256 and m.H(m.pack(rows[0]['budget']))==e['s05'])
    meter=m.module('meter_project.py',g['meter_sha256'])
    meter.limits(stage,rows[0]['budget'],g)
    for k,v in meter.statistics(rows).items():need(m.pack(v)==m.pack(close[k]))
    need(all(m.pack(result[k])==m.pack(close[k]) for k in ('sampled_max','max_increase')))
    need(m.phase_files(stage,g)==dict(access=e['access'],done=e['done']))
    done=m.parse(m.read(R/'project.done.json',m.pin(e['done'])))['private']
    z=e['project_pin']
    need(set(z)=={'windows','actions','cache_sha256','projection_sha256','common_sha256',
                  'comparison_sha256','preflight_sha256'})
    need(z['windows']==done['windows']==4817 and type(z['actions']) is int and z['actions']==done['actions']>=4817)
    need(z['comparison_sha256']==done['comparison']['sha256']==g['accepted_comparison'])
    need(m.pin(z['common_sha256'])==done['common']['sha256'] and m.pin(z['preflight_sha256'])==done['preflight']['sha256'])
    need(m.pin(z['cache_sha256'])==done['cache_sha256'] and m.pin(z['projection_sha256']))
    need(m.pin(e['batch_sha256'])==done['batch']['sha256'])
    need(m.pin(e['manifest_sha256'])!=z['cache_sha256'])
    no_stop(f.site())
    return {'pass':True,'project_pin':z,'batch_sha256':e['batch_sha256'],
            'manifest_sha256':e['manifest_sha256']}
