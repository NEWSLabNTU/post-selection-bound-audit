# v0_collect.py 关键原文（仅本机候选）

## check_limits（53–58行）

```python
def check_limits(values):
    expected = {"memory.max": str(MEMORY), "memory.swap.max": "0", "pids.max": "64"}
    for key, value in expected.items():
        if values.get(key) != value:
            raise ValueError("effective cgroup mismatch: " + key)
    # CPU quota is not required or claimed; affinity is observed separately.
```

## check_controllers（61–63行）

```python
def check_controllers(text):
    if not {'memory', 'pids'}.issubset(set(text.split())):
        raise RuntimeError('required user-manager controllers unavailable')
```

## choose_cpu（66–70行）

```python
def choose_cpu(allowed):
    values = list(allowed)
    if not values or any(type(x) is not int or x < 0 for x in values):
        raise ValueError('nonempty valid allowed CPU set required')
    return min(values)
```

## check_affinity（73–78行）

```python
def check_affinity(actual, cpu):
    values = list(actual)
    if type(cpu) is not int or cpu < 0 or len(values) != 1:
        raise ValueError('single exact logical CPU affinity required')
    if type(values[0]) is not int or values[0] != cpu:
        raise ValueError('observed CPU affinity differs from selected CPU')
```

## check_affinity_observation（81–88行）

```python
def check_affinity_observation(value, cpu):
    if type(value.get('selected_cpu')) is not int or value['selected_cpu'] != cpu:
        raise ValueError('scope selected CPU mismatch')
    check_affinity(value.get('affinity', []), cpu)
    namespace = value.get('namespace', {})
    if type(namespace.get('selected_cpu')) is not int or namespace['selected_cpu'] != cpu:
        raise ValueError('namespace selected CPU mismatch')
    check_affinity(namespace.get('affinity', []), cpu)
```

## scope_probe（188–220行）

```python
def scope_probe(unit, cpu):
    signal.signal(signal.SIGALRM, expire)
    signal.alarm(15)
    for signum in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
        signal.signal(signum, expire)
    affinity = sorted(os.sched_getaffinity(0))
    check_affinity(affinity, cpu)
    cg = cgroup_path(required_text('/proc/self/cgroup'))
    if PurePosixPath(cg).name != unit:
        raise RuntimeError("scope membership differs from exact requested unit")
    root = Path('/sys/fs/cgroup') / cg.lstrip('/')
    values = {n: required_text(root / n) for n in ('memory.max','memory.swap.max','pids.max')}
    check_limits(values)
    cpu_max_observation = read_text(root / 'cpu.max')  # Informational, including ABSENT/UNKNOWN.
    show = checked(['systemctl','--user','show',unit,'--no-pager',
                    '--property=ControlGroup,RuntimeMaxUSec,TimeoutStopUSec,KillMode,SendSIGKILL'])
    p = properties(show['stdout'])
    if p.get('ControlGroup') != cg or p.get('RuntimeMaxUSec') != '30s' or p.get('TimeoutStopUSec') != '5s':
        raise RuntimeError('scope lifetime properties not verified: '+repr(p))
    if p.get('KillMode') != 'control-group' or p.get('SendSIGKILL') != 'yes':
        raise RuntimeError('scope cleanup properties not verified')
    # No mount-proc: empty namespace exercise does not mount tmpfs or procfs.
    # Child PID is obtained by getpid, not inferred from inherited /proc.
    ns = checked(['unshare','--user','--map-root-user','--mount','--pid','--fork',
                  sys.executable,'-B','-I','-S','-c',NAMESPACE_CODE,str(cpu)], timeout=5)
    n = parse_frame(ns['stdout'], 'namespace')
    if n.get('pid') != 1 or n.get('uid') != 0:
        raise RuntimeError('namespace identity mismatch')
    observation={'kind':'scope','unit':unit,'cgroup':cg,'limits':values,'properties':p,
          'selected_cpu':cpu,'affinity':affinity,'cpu_max_observation':cpu_max_observation,
          'cpu_hard_quota_claimed':False,'namespace':n,'namespace_exit':ns['exit_code']}
    check_affinity_observation(observation, cpu)
    emit(observation)
```

## scope_code（223–235行）

```python
def scope_code():
    # Only fixed audited functions are passed; no remote disk script needed.
    import inspect
    pieces = ['import json,os,signal,subprocess,sys,time,selectors',
              'from pathlib import Path,PurePosixPath',
              'MEMORY='+repr(MEMORY), 'PREFIX='+repr(PREFIX), 'MAX_OUTPUT='+repr(MAX_OUTPUT)]
    for fn in (properties,cgroup_path,check_limits,check_affinity,check_affinity_observation,
               parse_frame,read_text,required_text,
               command,checked,expire,emit,scope_probe):
        pieces.append(inspect.getsource(fn))
    pieces.append('NAMESPACE_CODE='+repr(NAMESPACE_CODE))
    pieces.append('scope_probe(sys.argv[1],int(sys.argv[2]))')
    return '\n'.join(pieces)
```

## scope_argv（238–245行）

```python
def scope_argv(unit, python, body, cpu):
    unit_name(unit)
    check_affinity([cpu], cpu)
    return ['systemd-run','--user','--scope','--collect','--quiet','--unit='+unit,
            '-p','MemoryMax='+str(MEMORY),'-p','MemorySwapMax=0','-p','TasksMax=64',
            '-p','RuntimeMaxSec=30s','-p','TimeoutStopSec=5s',
            '-p','KillMode=control-group','-p','SendSIGKILL=yes',
            python,'-B','-I','-S','-c',body,unit,str(cpu)]
```

## collect（248–339行）

```python
def collect(unit, body):
    unit_name(unit)
    if sys.platform != 'linux':
        raise RuntimeError('Linux-only; local syntax/parser tests cannot invoke V0')
    signal.signal(signal.SIGALRM, expire)
    signal.alarm(55)
    for signum in (signal.SIGHUP,signal.SIGTERM,signal.SIGINT):
        signal.signal(signum,expire)
    started=time.time_ns(); started_mono=time.monotonic()
    result={'kind':'v0_result','unit':unit,'started_ns':started,'status':'STOPPED'}
    attempted=False
    try:
        result['nvidia_smi']=checked(['nvidia-smi'],3)
        result['kernel']={'release':os.uname().release,'machine':os.uname().machine}
        if os.uname().machine != 'x86_64':
            raise RuntimeError('Landlock syscall number bound only for x86_64')
        libc=ctypes.CDLL(None,use_errno=True);libc.syscall.restype=ctypes.c_long
        abi=libc.syscall(ctypes.c_long(444),ctypes.c_void_p(0),ctypes.c_size_t(0),ctypes.c_uint(1))
        result['landlock']={'abi':abi,'errno':ctypes.get_errno() if abi<0 else 0,'operation':'VERSION_ONLY'}
        meta={p:read_text(p) for p in ('/sys/kernel/security/lsm','/proc/sys/kernel/unprivileged_userns_clone',
              '/proc/sys/user/max_user_namespaces','/proc/sys/kernel/apparmor_restrict_unprivileged_userns',
              '/proc/meminfo','/proc/self/mountinfo')}
        result['metadata']=meta
        if abi<3: raise RuntimeError('Landlock ABI<3 or unavailable; no scope')
        lsm=meta['/sys/kernel/security/lsm']
        if lsm['status']!='READ' or 'landlock' not in lsm['text'].split(','):
            raise RuntimeError('LSM metadata unknown or Landlock absent')
        for p,want in (('/proc/sys/kernel/unprivileged_userns_clone','1'),
                       ('/proc/sys/kernel/apparmor_restrict_unprivileged_userns','0')):
            row=meta[p]
            if row['status']=='UNKNOWN' or (row['status']=='READ' and row['text']!=want):
                raise RuntimeError('namespace policy unknown/restrictive: '+p)
        row=meta['/proc/sys/user/max_user_namespaces']
        if row['status']!='READ' or int(row['text'])<=0: raise RuntimeError('user namespaces unavailable/unknown')
        mem=meta['/proc/meminfo']
        if mem['status']!='READ': raise RuntimeError('memory metadata unknown')
        available=[x for x in mem['text'].splitlines() if x.startswith('MemAvailable:')]
        if len(available)!=1 or int(available[0].split()[1])*1024<2*MEMORY:
            raise RuntimeError('MemAvailable less than 2*MemoryMax or unknown')
        mount=meta['/proc/self/mountinfo']
        if mount['status']!='READ' or ' - cgroup2 ' not in mount['text']:
            raise RuntimeError('cgroup2 mount not established')
        result['versions']=[checked(['systemd-run','--version']),checked(['unshare','--version'])]
        userunit='user@'+str(os.getuid())+'.service'
        u=checked(['systemctl','show',userunit,'--no-pager','--property=ControlGroup'])
        ucg=properties(u['stdout']).get('ControlGroup','')
        if not ucg.startswith('/') or '..' in PurePosixPath(ucg).parts: raise RuntimeError('user manager cgroup unknown')
        result['user_manager']={'unit':userunit,'cgroup':ucg,
            'controllers':required_text(Path('/sys/fs/cgroup')/ucg.lstrip('/')/'cgroup.controllers')}
        check_controllers(result['user_manager']['controllers'])
        before=command(['systemctl','--user','show',unit,'--no-pager','--property=LoadState,ActiveState'],2)
        result['scope_before']=before
        if properties(before['stdout']).get('LoadState')!='not-found':
            raise RuntimeError('unique scope absence not established')
        # This process is standard-library-only. Set only its own affinity while single-threaded.
        own_tasks = list(Path('/proc/self/task').iterdir())
        if len(own_tasks) != 1: raise RuntimeError('collector is not single-threaded')
        allowed = sorted(os.sched_getaffinity(0))
        cpu = choose_cpu(allowed)
        os.sched_setaffinity(0, {cpu})
        actual = sorted(os.sched_getaffinity(0))
        check_affinity(actual, cpu)
        result['parent_affinity']={'task_count':len(own_tasks),'allowed_before':allowed,
            'selected_cpu':cpu,'observed_after':actual,'target_pid_argument':0,
            'cpu_hard_quota_claimed':False}
        # Do not start after a slow metadata phase; retain cleanup/report budget.
        if time.monotonic()-started_mono>15: raise RuntimeError('preflight time allowance exhausted')
        attempted=True
        run=command(scope_argv(unit,sys.executable,body,cpu),timeout=36)
        result['scope_run']=run
        if run['exit_code']!=0: raise RuntimeError('scope/namespace refused or failed')
        result['scope_observation']=parse_frame(run['stdout'],'scope')
        check_affinity_observation(result['scope_observation'], cpu)
        result['status']='V0_PREREQUISITES_OBSERVED_ONLY'
    except BaseException as exc:
        result['error']=type(exc).__name__+': '+str(exc)
    finally:
        # One exact-unit observation only. No stop/kill/reset-failed, no retry.
        if attempted:
            try:
                after=command(['systemctl','--user','show',unit,'--no-pager',
                               '--property=LoadState,ActiveState,SubState,ControlGroup'],2)
                result['scope_after']=after
                p=properties(after['stdout'])
                if p.get('LoadState')!='not-found' and p.get('ActiveState')!='inactive':
                    result['status']='STOPPED_CLEANUP_NOT_CONFIRMED'
            except BaseException as exc:
                result['scope_after_unknown']=str(exc);result['status']='STOPPED_CLEANUP_UNKNOWN'
        result['finished_ns']=time.time_ns()
        emit(result)
        signal.alarm(0)
    return 0 if result['status']=='V0_PREREQUISITES_OBSERVED_ONLY' else 1
```

## main（342–355行）

```python
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--unit',type=unit_name,required=True)
    parser.add_argument('--request',action='store_true')
    args=parser.parse_args()
    if not args.request: parser.error('--request required; remote run uses separately approved stdin payload')
    if args.request:
        print(json.dumps({'scope':args.unit,'memory_max':MEMORY,'swap_max':0,'tasks_max':64,
          'cpu_control':'single_logical_cpu_affinity','cpu_selection':'minimum_of_own_sched_getaffinity',
          'cpu_hard_quota_claimed':False,'required_cgroup_controllers':['memory','pids'],
          'scope_runtime_seconds':30,'scope_stop_seconds':5,
          'collector_alarm_seconds':55,'wall_budget_seconds':60,
          'server_execution_approved':False,'next_phase':None},indent=2))
        return 0
```

## NAMESPACE_CODE（172–185行）

```python
NAMESPACE_CODE = r'''
import json,os,signal,sys
def stop(signum,frame): raise SystemExit(124)
for s in (signal.SIGALRM,signal.SIGTERM,signal.SIGINT,signal.SIGHUP): signal.signal(s,stop)
signal.alarm(3)
assert os.getpid()==1
cpu=int(sys.argv[1])
affinity=sorted(os.sched_getaffinity(0))
if affinity != [cpu]: raise RuntimeError('namespace affinity differs from selected CPU')
os.set_blocking(1,False)
os.write(1,('CL52_V0 '+json.dumps({'kind':'namespace','pid':os.getpid(),'uid':os.getuid(),
 'selected_cpu':cpu,'affinity':affinity,
 'namespaces':{n:os.readlink('/proc/self/ns/'+n) for n in ('user','mnt','pid')}})+'\n').encode())
'''
```
