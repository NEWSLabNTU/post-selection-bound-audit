"""Offline candidate for the separate history projection after accepted comparison.
This is not an authorization. The custodian authenticates order and custody first.
"""
import base64,fcntl,hashlib,json,os,resource,socket,stat,subprocess,sys,time,types
from pathlib import Path
R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ISSUE='WF7B241_PROJECT_A01'
HOST='newslab-server-241'
ACC='06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697'
INST='dc8c4ff0d79f5163d6985af0b7c7936e3ac47c875c7a0aaae7e2eb7254818677'
SEAL='ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'
ITEM='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
PAIR='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
BUILD_METER='37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5'
PARENT='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
PREVIOUS='7d1c64d82a21978010efbd3d00cfc181077e5034358565207bcecac885017d98'
PREVIOUS_FINISH='bde3a2f0596d85d278faaaca0f44857c170cd07b2c3719b12ccd32b2c10039f3'
FIRST_ORDER='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8'
JOINT='c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5'
SOCKET=A/'project01.sock'
METER='b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca'
FINISH='18c717010ed2d21dc20129fddd6644879100d1a8a76784b779cd55ff646bd726'
CL131='152e2c4becc83f8c8ec368fefa3b249dd99a04895d3410d0de3834c956b2bc8c'
THREE={'__init__.py':'989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
       'common.py':'26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
       'native_rows.py':'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
DIRS=('project_lib','project_lib/cl131','project_tmp')
def H(b):return hashlib.sha256(b).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def need(x):
    if not x:raise ValueError('HOLD')
def verify(b,h):
    need(type(b) is bytes and H(b)==h)
    return b
def clean(b):
    v=json.loads(b)
    need(pack(v)==b)
    return v
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return
    raise FileExistsError('reserved')
def fixed():
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(socket.gethostname()==HOST and os.getuid()==os.geteuid()==1000090 and sys.executable==PY)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ['CUDA_VISIBLE_DEVICES']=='')
    for p,ino in ((R,34294090),(R/'custody_before',34294091),(A,None)):
        s=p.lstat()
        need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and s.st_uid==1000090 and
             s.st_dev==2065 and stat.S_IMODE(s.st_mode)==0o700 and (ino is None or s.st_ino==ino))
    absent(R/'custody_before'/'STOP')
    absent(A/'install.hold.json')
def read(p,h=None):
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p and s.st_uid==1000090 and s.st_nlink==1)
    b=p.read_bytes()
    return verify(b,h) if h else b
def save(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(p.parent,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
    need(read(p)==b)
    return H(b)
def module(name,h):
    p=R/(name+'.py')
    m=types.ModuleType(name)
    m.__file__=str(p)
    exec(compile(read(p,h),str(p),'exec'),vars(m))
    return m
def tag(name):return A/('project01.'+name)
def when(g):
    n=time.time_ns()
    need(g['not_before_ns']<=n<g['expires_ns'] and g['expires_ns']-g['not_before_ns']==7200000000000)
def validate(b,pin):
    g=clean(verify(b,pin))
    need(g['phase']=='project' and g['issue']==ISSUE and g['root']==str(R) and g['truth_join'] is False)
    need(g['accepted']==ACC and g['installation']==INST and g['inventory']==PAIR and g['item13_sha256']==ITEM)
    need(g['analysis_seal_sha256']==SEAL and g['meter_sha256']==METER and g['parent_sha256']==PARENT)
    need(g['s05_limit_bytes']==137438953472 and g['attempt']==1 and g['attempt'] is not True)
    need(g['prior_launcher']==PREVIOUS and g['prior_finish']==PREVIOUS_FINISH)
    need(g['build_order']==FIRST_ORDER and g['joint_seal_sha256']==JOINT)
    need(g['screen_bytes']>=g['required_free_bytes']>0 and g['screen_inodes']>=g['required_inodes']>0)
    need(g['finish']==g['project_parent_sha256']==FINISH and g['project_only_sha256']==CL131)
    need(g['log_sha256']==g['compare_accepted_sha256'])
    return g
def space(g):
    x=os.statvfs(R)
    free=x.f_frsize*x.f_bavail
    n=x.f_favail
    need(not x.f_flag & os.ST_RDONLY)
    return dict(bytes=free,inodes=n,measured_ns=time.time_ns(),
                sufficient=free>=g['screen_bytes'] and n>=g['screen_inodes'])
def mode():
    env=dict(PATH='/usr/bin:/bin',HOME='/home/thsxw',LANG='C.UTF-8',LC_ALL='C.UTF-8',SHELL='/bin/bash',
                CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',
                VECLIB_MAXIMUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',USER='thsxw')
    for key in ('HOME','TMPDIR','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR'):
        env[key]=str(R/'project_tmp')
    return env
def exact_names(g,pin):
    names={'launch_project.py':g['launcher'],'project_parent.py':FINISH,'meter_project.py':METER,
           'authority/project.json':g['permit'],'authority/project01.order':pin,
           'authority/project01.s05':g['s05_sha256'],'authority/project01.compare':g['compare_accepted_sha256']}
    for name,h in THREE.items():names['project_lib/cl131/'+name]=h
    return names
def previous(g):
    for k,h in [('launch241.py',PREVIOUS),('finish_first.py',PREVIOUS_FINISH),('inventory.json',PAIR),
                ('meter241.py',BUILD_METER),('authority/item13.md',ITEM),('authority/build01.own',ACC),
                ('authority/build01.install',INST),('authority/build01.order',FIRST_ORDER)]:
        read(R/k,h)
    for path in (A/'build01.hold',A/'first241.build.hold.json',R/'build.stop.json'):
        absent(path)
    s=(R/'access.lock').lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_dev==2065 and s.st_uid==1000090 and s.st_nlink==1)
    need(clean(read(A/'build01.ready'))==dict(order=FIRST_ORDER,exit=g['build_receipt_sha256']))
    outcome=clean(read(A/'build01.exit',g['build_receipt_sha256']))
    need(outcome['status']=='COMPLETE' and outcome['order']==FIRST_ORDER and outcome['wait_rc']==0)
    need(outcome['done']==g['build_done_sha256'] and outcome['exit_sha256']==g['build_exit_sha256'])
    for path in (A/'compare01.hold',A/'first241.compare.hold.json',R/'compare.stop.json'):
        absent(path)
    read(A/'compare01.order',g['compare_order'])
    read(A/'compare01.build',g['build_accepted_sha256'])
    proof=clean(read(A/'compare01.ready'))
    need(proof==dict(order=g['compare_order'],exit=g['compare_receipt_sha256']))
    y=clean(read(A/'compare01.exit',proof['exit']))
    need(y['status']=='COMPLETE' and y['order']==proof['order'] and y['wait_rc']==0)
    need(y['done']==g['compare_done_sha256'] and y['exit_sha256']==g['compare_exit_sha256'])
    need(y['checked']['pass'] is True and y['checked']['comparison_sha256']==g['accepted_comparison'])
def place(encoded,pin):
    fixed()
    files={k:base64.b64decode(v,validate=True) for k,v in encoded.items()}
    g=validate(files['authority/project01.order'],pin)
    hashes=exact_names(g,pin)
    need({k:H(v) for k,v in files.items()}==hashes)
    need(g['exclusive_continuity'] is True and g['precheck_before_authorization'] is True)
    fd=os.open(R,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        fixed()
        previous(g)
        for n in (*hashes,*DIRS,'project.access.json','project.done.json','project.stop.json','cache',
                  'common_windows.json','projection_inputs.json','SPEED_WINDOWS.json','B10_ORDERS.json',
                  'inputs.json','batch.json'):
            absent(R/n)
        for k in ('submit','spent','exit','pending','hold','s05_close'):absent(A/('first241.project.'+k+'.json'))
        absent(A/'first241.project.s05.jsonl')
        absent(SOCKET)
        for k in ('placement','hold','began','child','exit','ready'):absent(tag(k))
        when(g)
        info=space(g)
        if not info['sufficient']:
            return dict(status='UNRESERVED_SPACE_REVIEW',issue=ISSUE,order=pin,space=info)
        tx=save(tag('placement'),pack(dict(order=pin,space=info,files=hashes,submitted=time.time_ns())))
        try:
            for name in DIRS:
                where=R/name
                where.mkdir(mode=0o700)
                need(where.resolve()==where and where.lstat().st_dev==2065)
            for n,b in files.items():save(R/n,b)
            for n,h in hashes.items():read(R/n,h)
            soft=module('project_parent',g['finish'])
            need(soft.before(files['authority/project01.compare'],files['authority/project01.order'],pin) is True)
            # A fresh dedicated tmux server under the authorized root, no shared server state.
            when(g)
            bootstrap=('import sys,hashlib,pathlib; p=pathlib.Path(sys.argv[1]); b=p.read_bytes();'
                       'ok=hashlib.sha256(b).hexdigest()==sys.argv[2] and p.resolve()==p;'
                       'm={"__file__":str(p)};exec(compile(b if ok else b"raise SystemExit(2)",str(p),"exec"),m);'
                       'm["watch"](sys.argv[3],sys.argv[4])')
            subprocess.run(['/usr/bin/tmux','-S',str(SOCKET),'-f','/dev/null','new-session','-d','-s',ISSUE,'-c',str(R),
                          PY,'-IB','-c',bootstrap,str(R/'launch_project.py'),g['launcher'],pin,tx],
                         stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True,env=mode())
            # Only a short local wait for the child's administrative access record.
            deadline=time.monotonic()+90
            while time.monotonic()<deadline:
                absent(tag('hold'))
                absent(A/'first241.project.hold.json')
                absent(R/'project.stop.json')
                if (R/'project.access.json').exists() and (A/'first241.project.spent.json').exists():
                    marker=read(R/'project.access.json')
                    expected=pack(dict(inventory=PAIR,permit=g['permit'],phase='project'))+b'\n'
                    if not marker:
                        time.sleep(.1)
                        continue
                    need(marker==expected)
                    started=clean(read(tag('began')))
                    need(started['placement']==tx and started['order']==pin)
                    return dict(status='STARTED',issue=ISSUE,order=pin,placement=tx,access=H(marker),
                                spent=H(read(A/'first241.project.spent.json')),began=started,space=info)
                if tag('ready').exists():break
                time.sleep(.25)
            raise ValueError('unknown start')
        except BaseException:
            save(tag('hold'),pack(dict(order=pin,placement=tx,unconfirmed_ns=time.time_ns())))
            raise
    finally:os.close(fd)
def watch(pin,tx):
    fixed()
    need(os.environ.get('TMUX') and os.environ['TMUX'].startswith(str(SOCKET)+','))
    order=read(tag('order'),pin)
    g=validate(order,pin)
    need(clean(read(tag('placement'),tx))['order']==pin)
    previous(g)
    for k,v in exact_names(g,pin).items():read(R/k,v)
    absent(tag('hold'))
    when(g)
    began=dict(order=pin,placement=tx,session=ISSUE,pid=os.getpid(),began_ns=time.time_ns())
    save(tag('began'),pack(began))
    # Record the actual metered parent exit. No private output is sent through tmux or SSH.
    rc=None
    try:
        pid=os.fork()
        if pid==0:
            try:
                with open(os.devnull,'r+b') as f:
                    for n in (0,1,2):os.dup2(f.fileno(),n)
                meter=module('meter_project',METER)
                budget=clean(read(tag('s05'),g['s05_sha256']))
                x=meter.run_metered('project',accepted_bytes=read(A/'build01.own',ACC),budget=budget,
                               authenticated_order=order,verified_sha256=pin)
                save(tag('child'),pack(x))
            except BaseException:os._exit(2)
            os._exit(0)
        got,status=os.waitpid(pid,0)
        rc=os.waitstatus_to_exitcode(status)
        need(got==pid and rc==0)
        fixed()
        absent(tag('hold'))
        result=clean(read(tag('child')))
        checked=module('project_parent',g['finish']).after('project',result,order,pin)
        need(set(checked)=={'pass','project_pin','batch_sha256','manifest_sha256'} and checked['pass'] is True)
        z=checked['project_pin']
        need(set(z)=={'cache_sha256','windows','actions','projection_sha256','common_sha256',
            'comparison_sha256','preflight_sha256'})
        need(z['windows']==4817 and type(z['actions']) is int and z['actions']>=4817)
        need(z['comparison_sha256']==g['accepted_comparison'])
        need(checked['manifest_sha256']==result['parent']['manifest_sha256']!=z['cache_sha256'])
        for h in (checked['batch_sha256'],checked['manifest_sha256'],*[v for k,v in z.items() if k.endswith('sha256')]):
            need(len(h)==64 and bytes.fromhex(h).hex()==h)
        r=result['parent']
        need(r['issue']==ISSUE and r['status']=='EXIT_ZERO' and r['rc']==0 and r['inventory']==PAIR)
        body=dict(status='COMPLETE',issue=ISSUE,order=pin,began=began,pid=pid,wait_rc=rc,
           exit_sha256=r['exit_sha256'],access=r['access'],done=r['done'],spent=r['spent'],pending=r['pending'],
           trace_sha256=result['trace_sha256'],summary_sha256=result['summary_sha256'],samples=result['samples'],
           peak=result['sampled_max'],increase=result['max_increase'],checked=checked,ended_ns=time.time_ns())
        h=save(tag('exit'),pack(body))
        save(tag('ready'),pack(dict(exit=h,order=pin)))
    except BaseException:
        if not os.path.lexists(tag('hold')):save(tag('hold'),pack(dict(order=pin,rc=rc,held_ns=time.time_ns())))
        raise
def collect(pin,tx):
    fixed()
    read(tag('placement'),tx)
    absent(tag('hold'))
    absent(A/'first241.project.hold.json')
    absent(R/'project.stop.json')
    proof=clean(read(tag('ready')))
    need(proof['order']==pin)
    y=clean(read(tag('exit'),proof['exit']))
    need(y['order']==pin and y['began']['placement']==tx and y['status']=='COMPLETE' and y['wait_rc']==0)
    return dict(y,receipt_sha256=proof['exit'])

def state(pin):
    # Same operation, administrative files only. Never submit or derive a completion
    # from elapsed time, liveness, a phase.done file, or the absence of a process.
    fixed()
    out=dict(issue=ISSUE,order=pin,status='UNKNOWN',observed_ns=time.time_ns())
    if not os.path.lexists(tag('placement')):return out
    p=read(tag('placement'))
    need(clean(p)['order']==pin)
    out['placement']=H(p)
    for path in (tag('hold'),A/'first241.project.hold.json',R/'project.stop.json'):
        if os.path.lexists(path):return dict(out,status='HOLD')
    if not os.path.lexists(tag('began')):return out
    started=clean(read(tag('began')))
    need(started['order']==pin and started['placement']==H(p) and started['session']==ISSUE)
    out['began']=started
    if not all(os.path.lexists(x) for x in (R/'project.access.json',A/'first241.project.spent.json')):return out
    g=validate(read(tag('order'),pin),pin)
    q=read(R/'project.access.json')
    need(q==pack(dict(inventory=PAIR,permit=g['permit'],phase='project'))+b'\n')
    out.update(access=H(q),spent=H(read(A/'first241.project.spent.json')),status='STARTED')
    if os.path.lexists(tag('ready')):
        marker=clean(read(tag('ready')))
        need(marker['order']==pin)
        out.update(status='READY',receipt_sha256=marker['exit'])
    return out
