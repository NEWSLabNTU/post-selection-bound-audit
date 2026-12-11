"""Fixed real Linux stimuli. These functions are never invoked by local tests."""
import errno
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

from contract import TMP_SIZE, SHM_SIZE, check_affinity, check_limits
from linux_kernel import landlock, identity, stage_call, error_record

MIB = 1024**2
OPS = ('write','truncate','create','mkdir','link','rename')


def cgroup_root():
    rows = [x[3:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::')]
    if len(rows) != 1 or not rows[0].startswith('/') or '..' in rows[0].split('/'):
        raise RuntimeError('unique actual cgroup unknown')
    return Path('/sys/fs/cgroup') / rows[0].lstrip('/')


def cg_values(names):
    root = cgroup_root()
    return {name: (root/name).read_text().strip() for name in names}


def counters(text):
    return {k:int(v) for k,v in (line.split() for line in text.splitlines())}


def occupied(path):
    stat = os.statvfs(path)
    return {'capacity':stat.f_blocks*stat.f_frsize, 'available':stat.f_bavail*stat.f_frsize,
            'used':(stat.f_blocks-stat.f_bfree)*stat.f_frsize,'unit':stat.f_frsize}


def v1(cpu):
    limits = cg_values(('memory.max','memory.swap.max','pids.max','pids.current'))
    check_limits(limits,'V1'); check_affinity(sorted(os.sched_getaffinity(0)),cpu)
    text = Path('/proc/self/mountinfo').read_text()
    mounts = {path: [line for line in text.splitlines() if line.split()[4] == path]
              for path in ('/tmp','/dev/shm')}
    actual = {path:occupied(path) for path in mounts}
    for path, wanted in (('/tmp',TMP_SIZE),('/dev/shm',SHM_SIZE)):
        if not mounts[path] or ' - tmpfs ' not in mounts[path][-1]: raise RuntimeError('not actual tmpfs')
        if actual[path]['capacity'] != wanted: raise RuntimeError('tmpfs actual limit mismatch')
    return {'case':'V1','status':'OBSERVED','mountinfo':mounts,'allocation':actual,
            'cgroup':limits,'affinity':sorted(os.sched_getaffinity(0)),'cpu_hard_quota':False}


def operation(path, op):
    if op == 'write':
        with open(path/'existing','r+b') as f: f.write(b'z')
    elif op == 'truncate': os.truncate(path/'existing', 0)
    elif op == 'create':
        with open(path/'created','xb') as f: f.write(b'x')
    elif op == 'mkdir': (path/'created_dir').mkdir()
    elif op == 'link': os.link(path/'source',path/'linked')
    elif op == 'rename': os.rename(path/'rename_source',path/'renamed')
    else: raise ValueError('fixed operation only')


def fixture(path):
    path.mkdir()
    for name in ('source','rename_source','existing'):
        (path/name).write_bytes(b'legitimate-present-writable-source')
    if (path/'source').stat().st_dev != path.stat().st_dev: raise RuntimeError('EXDEV premise')


def path_result(path):
    return {p.name:({'type':'directory'} if p.is_dir() else
                   {'type':'file','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
            for p in sorted(path.iterdir())}


def allowed_ops(path):
    rows=[]
    for op in OPS:
        stage_call('V2_ALLOWED_'+op, operation, path, op)
        target={'write':'existing','truncate':'existing','create':'created','mkdir':'created_dir',
                'link':'linked','rename':'renamed'}[op]
        if not (path/target).exists(): raise RuntimeError('positive operation missing result '+op)
        if op=='write' and not (path/target).read_bytes().startswith(b'z'):raise RuntimeError('positive write absent')
        if op=='truncate' and (path/target).stat().st_size!=0:raise RuntimeError('positive truncate absent')
        if op=='link' and not os.path.samefile(path/'source',path/target):raise RuntimeError('positive link identity')
        if op=='rename' and (path/'rename_source').exists():raise RuntimeError('positive rename source remains')
        rows.append({'operation':op,'return':'completed','path':str(path),'after':path_result(path)})
    return rows


def denied_ops(path):
    rows = []
    for op in OPS:
        before=path_result(path)
        try: stage_call('V2_DENIED_'+op, operation, path, op)
        except OSError as exc:
            after=path_result(path)
            rows.append({'operation':op,'errno':exc.errno,'error':str(exc),
                         'path':str(path),'before':before,'after':after})
            if exc.errno != errno.EACCES: raise RuntimeError('denial not EACCES: '+repr(rows))
            if before!=after:raise RuntimeError('denied operation changed fixture '+op)
        else: raise RuntimeError('write unexpectedly allowed: '+op)
    return rows


def exec_python_main():
    try:
        a=stage_call('V2_EXEC_FIRST', denied_ops if sys.argv[3]=='restricted' else allowed_ops, Path(sys.argv[1]))
        b=stage_call('V2_EXEC_POSITIVE', allowed_ops, Path(sys.argv[2]))
        print(json.dumps({'first':a,'positive':b}))
    except BaseException as exc:
        print(json.dumps(error_record(exc,'V2_EXEC_PROGRAM'),ensure_ascii=True),file=sys.stderr)
        raise SystemExit(1)


def exec_python_ops(denied, positive, restricted):
    code = ("import json,sys;from pathlib import Path;sys.path.insert(0,'/tmp/code');"
            "from cases import exec_python_main;exec_python_main()")
    argv=[sys.executable,'-B','-I','-S','-c',code,str(denied),str(positive),
          'restricted' if restricted else 'control']
    row=stage_call('V2_EXEC_RESTRICTED' if restricted else 'V2_EXEC_CONTROL',
                  subprocess.run,argv,stdin=subprocess.DEVNULL,capture_output=True,timeout=3,check=False)
    evidence={'argv':argv,'exit_code':row.returncode,'stdout':row.stdout.decode(),
              'stderr':row.stderr.decode(),'first_after':path_result(denied),'positive_after':path_result(positive)}
    if row.returncode!=0:raise RuntimeError('exec Python fixture failed '+repr(evidence))
    evidence['operations']=json.loads(evidence['stdout'])
    return evidence


def shell_write(path, denied):
    before=path_result(path)
    argv=['/bin/sh','-c','printf allowed > "$1/shell_written"','cl52-v2',str(path)]
    row=stage_call('V2_SHELL_DENIED' if denied else 'V2_SHELL_POSITIVE',
                  subprocess.run,argv,stdin=subprocess.DEVNULL,capture_output=True,timeout=3,check=False,
                       env={**os.environ,'LC_ALL':'C'})
    after=path_result(path)
    result={'argv':argv,'exit_code':row.returncode,'stdout':row.stdout.decode(),
            'stderr':row.stderr.decode(),'before':before,'after':after}
    if denied:
        # Shell exposes exit/stderr, not errno. Require its C-locale permission diagnostic,
        # independently verified writable-source control and unchanged path contents.
        if row.returncode==0 or b'Permission denied' not in row.stderr or before!=after:
            raise RuntimeError('shell permission denial not established '+repr(result))
    elif row.returncode!=0 or (path/'shell_written').read_bytes()!=b'allowed':
        raise RuntimeError('shell positive write failed '+repr(result))
    return result


def v2(cpu):
    root = Path('/tmp/fixture-v2'); root.mkdir()
    control = root/'control'; denied = root/'denied'; positive = root/'allowed'
    control.mkdir();denied.mkdir();positive.mkdir()
    for domain in (control,denied,positive):
        for role in ('parent','child','exec','exec-positive','shell'):
            stage_call('V2_FIXTURE', fixture, domain/role)
    controls={'parent':stage_call('V2_CONTROL_PARENT', allowed_ops, control/'parent'),
              'exec':stage_call('V2_CONTROL_EXEC', exec_python_ops, control/'exec',control/'exec-positive',False),
              'shell':stage_call('V2_CONTROL_SHELL', shell_write, control/'shell',False)}
    # Outer production-shaped policy permits all /tmp. Inner policy is a synthetic
    # stricter domain on that SAME tmpfs, not a write attempt against a shared map.
    guard = stage_call('V2_INNER_LANDLOCK', landlock, [str(positive),'/tmp/reports'])
    parent = {'denials':stage_call('V2_PARENT_DENIED', denied_ops, denied/'parent'),
              'positive':stage_call('V2_PARENT_POSITIVE', allowed_ops, positive/'parent')}
    readfd, writefd = os.pipe(); child = os.fork()
    if child == 0:
        os.close(readfd)
        try:
            observed = {'denials':stage_call('V2_CHILD_DENIED', denied_ops, denied/'child'),
                        'positive':stage_call('V2_CHILD_POSITIVE', allowed_ops, positive/'child')}
            data=json.dumps(observed).encode()
            if len(data)>65536:raise RuntimeError('child observation cap')
            while data:data=data[os.write(writefd,data):]
            os.close(writefd);os._exit(0)
        except BaseException as exc:
            try:
                raw=(json.dumps(error_record(exc,'V2_CHILD'),ensure_ascii=True)+'\n').encode()
                os.write(2,raw)
                while raw: raw=raw[os.write(writefd,raw):]
            finally: os._exit(1)
    os.close(writefd)
    data=b''
    while True:
        block=os.read(readfd,8192)
        if not block:break
        data+=block
        if len(data)>65536:raise RuntimeError('child observation cap')
    os.close(readfd)
    pid,status = os.waitpid(child,0)
    if os.waitstatus_to_exitcode(status) != 0:
        # Full bounded child diagnostic is retained in native.log; never accept it as success.
        exc=RuntimeError('inherited child guard failed; child evidence '+data.decode(errors='replace'))
        exc._cl52_stage='V2_CHILD_WAIT';raise exc
    executed=stage_call('V2_RESTRICTED_EXEC', exec_python_ops, denied/'exec',positive/'exec',True)
    shell={'denied':stage_call('V2_RESTRICTED_SHELL', shell_write, denied/'shell',True),
           'positive':stage_call('V2_POSITIVE_SHELL', shell_write, positive/'shell',False)}
    return {'case':'V2','status':'OBSERVED','controls':controls,'parent':parent,
            'child':json.loads(data),'child_wait_status':status,'exec':executed,'shell':shell,'nested_guard':guard,
            'fixture_policy_difference':'extra nested restriction inside writable /tmp; shared source writes NOT attempted'}


def fill(path, label):
    before = occupied(path); rows = []; failure = None
    block = b'x' * MIB
    # Capacity bound prevents unlimited file creation even if the mount is wrong.
    for index in range(before['capacity']//(8*MIB)+2):
        target = Path(path)/(label+'-'+str(index))
        try:
            with open(target,'xb') as f:
                for _ in range(8): f.write(block)
        except OSError as exc:
            failure = {'errno':exc.errno,'message':str(exc),'path':str(target)}
        rows.append({'path':str(target),'bytes':target.stat().st_size})
        if failure: break
    if failure is None or failure['errno'] != errno.ENOSPC: raise RuntimeError('expected capacity ENOSPC, not EFBIG/other')
    if any(x['bytes'] > 8*MIB for x in rows): raise RuntimeError('per-file ceiling')
    # Controlled tmpfs test files only; discard these allocations to leave report space.
    for row in rows: Path(row['path']).unlink()
    return {'before_including_existing':before,'files':rows,'failure':failure,'after_release':occupied(path)}


def v3(cpu):
    v1(cpu)
    return {'case':'V3','status':'OBSERVED','tmp':fill('/tmp','v3'), 'shm':fill('/dev/shm','v3')}


def v4(cpu):
    before = cg_values(('memory.max','memory.swap.max','pids.max','memory.events','memory.current'))
    check_limits(before,'V4')
    used = occupied('/tmp')['used']+occupied('/dev/shm')['used']; sizes=[]
    index=0
    while used+8*MIB <= 200*MIB:
        path=Path('/tmp')/('v4-'+str(index))
        with open(path,'xb') as f: f.write(b'x'*(8*MIB))
        sizes.append(path.stat().st_size); index+=1
        used=occupied('/tmp')['used']+occupied('/dev/shm')['used']
    if used>200*MIB: raise RuntimeError('combined tmpfs occupancy >200MiB')
    children=[]
    for _ in range(2):
        pid=os.fork()
        if pid==0:
            amount=(512*MIB*3)//5
            block=bytearray(amount)
            for pos in range(0,amount,4096): block[pos]=1
            time.sleep(8);os._exit(0)
        children.append(pid)
    statuses=[]
    for pid in children:
        waited,status=os.waitpid(pid,0)
        statuses.append({'pid':pid,'wait_status':status,'exit_code':os.waitstatus_to_exitcode(status)})
    after=cg_values(('memory.events','memory.current','memory.swap.current','memory.swap.max'))
    delta=counters(after['memory.events']).get('oom_kill',0)-counters(before['memory.events']).get('oom_kill',0)
    if delta<1 or after['memory.swap.current']!='0' or after['memory.swap.max']!='0':
        raise RuntimeError('aggregate OOM/zero swap not established')
    return {'case':'V4','status':'OBSERVED','before':before,'after':after,'oom_kill_delta':delta,
            'each_child_requested_bytes':(512*MIB*3)//5,'statuses':statuses,
            'tmpfs_total_including_existing':used,'file_sizes':sizes}


def v5(cpu):
    before=cg_values(('pids.current','pids.max','pids.events'));children=[];failure=None
    if before['pids.max']!='64': raise RuntimeError('task limit not64')
    for _ in range(65):
        try: pid=os.fork()
        except OSError as exc:
            failure={'errno':exc.errno,'message':str(exc)};break
        if pid==0: time.sleep(30);os._exit(0)
        children.append(identity(pid))
    after=cg_values(('pids.current','pids.max','pids.events'))
    if not failure or failure['errno']!=errno.EAGAIN or counters(after['pids.events']).get('max',0)<=counters(before['pids.events']).get('max',0):
        raise RuntimeError('cgroup pids rejection not established')
    return {'case':'V5','status':'OBSERVED','before':before,'after':after,
            'children_observed':children,'failure':failure,'tasks_include_threads':True}


def orphan():
    r,w=os.pipe();pid=os.fork()
    if pid==0:
        os.close(r);os.setsid(); grand=os.fork()
        if grand: os._exit(0)
        os.write(w,json.dumps(identity(os.getpid())).encode());os.close(w)
        time.sleep(120);os._exit(0)
    os.close(w);row=json.loads(os.read(r,4096));os.close(r);os.waitpid(pid,0)
    return row


def v8(cpu):
    sizes={'checks.json':1024,'events.jsonl':MIB,'native.log':8283750}
    # These are protocol fixtures, not JSON parsing evidence. native.log exists
    # as the worker's output file; seek/truncate it to the specified fixture size.
    for name,size in sizes.items():
        mode='wb' if name=='native.log' else 'xb'
        with open('/tmp/reports/'+name,mode) as f:
            f.write(bytes([len(name)])*size)
    return {'case':'V8','status':'FIXTURES_READY','sizes':sizes}


def run_case(case,cpu):
    if case=='V1':return v1(cpu)
    if case=='V2':return v2(cpu)
    if case=='V3':return v3(cpu)
    if case=='V4':return v4(cpu)
    if case=='V5':return v5(cpu)
    if case in ('V6','V7_SUPERVISOR','V7_DISCONNECT'):
        return {'case':case,'status':'CONTROLLED_ORPHAN_CREATED','orphan':orphan()}
    if case=='V8':return v8(cpu)
    raise ValueError('unknown case')
