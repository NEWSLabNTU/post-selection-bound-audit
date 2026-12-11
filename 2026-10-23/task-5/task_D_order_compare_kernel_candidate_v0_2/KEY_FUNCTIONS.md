## validation_entry.py transport lines 55-62
SHA256 ed9bacb8cc9133b17a51b1b55838babad2a1eabac5f6ed2ad6dc20dc4e7c6337

```python
def transport(argv,data,disconnect=False):
    state={}
    try:return _transport(argv,data,disconnect,state)
    except BaseException as exc:
        child=state.pop('handle',None)
        state['exit_code']=child.poll() if child is not None else None
        state['exit_code_unknown']=state['exit_code'] is None
        raise TransportFailure(repr(exc),state) from exc
```

## validation_entry.py _transport lines 65-108
SHA256 ed9bacb8cc9133b17a51b1b55838babad2a1eabac5f6ed2ad6dc20dc4e7c6337

```python
def _transport(argv,data,disconnect,state):
    start=time.monotonic();child=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,close_fds=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    q=queue.Queue(maxsize=16)
    state.update(handle=child,local_ssh_pid=child.pid,started_ns=time.time_ns())
    def reader(stream,kind):
        try:
            while True:
                # One buffered raw read: short flushed readiness must arrive before EOF.
                block=stream.read1(32768)
                if not block:break
                q.put((kind,block))
        except BaseException as exc:q.put(('reader_error',(kind+': '+repr(exc)).encode()))
        finally:q.put((kind,None))
    def writer():
        try:child.stdin.write(data);child.stdin.close()
        except BaseException as exc:q.put(('writer_error',repr(exc).encode()))
    for stream,kind in ((child.stdout,'stdout'),(child.stderr,'stderr')):
        threading.Thread(target=reader,args=(stream,kind),daemon=True).start()
    threading.Thread(target=writer,daemon=True).start()
    receiver=Receiver();out=bytearray();err=bytearray();closed=set();cut=None
    state.update(stdout=out,stderr=err)
    while len(closed)<2:
        elapsed=time.monotonic()-start
        if elapsed>57:raise TimeoutError('local case deadline; SSH/scope status uncertain; no retry')
        if disconnect and cut is None and elapsed>=20:
            if child.poll() is not None:raise RuntimeError('transport exited before planned disconnect stimulus')
            ready=[r for r in receiver.metadata if r.get('name')=='namespace_ready' and r.get('case')=='V7_DISCONNECT']
            if len(ready)!=1 or not ready[0].get('controlled_tasks'):
                raise RuntimeError('no namespace readiness: disconnect stimulus NOT sent')
            child.terminate();cut={'local_ssh_pid':child.pid,'seconds':elapsed,'operation':'terminate exact local SSH handle'}
        try:kind,block=q.get(timeout=.05)
        except queue.Empty:continue
        if kind in ('writer_error','reader_error'):raise RuntimeError(block.decode())
        if block is None:closed.add(kind);continue
        if kind=='stdout':
            out.extend(block);receiver.feed(block)
        else:
            err.extend(block)
            if len(err)>256*1024:raise ValueError('SSH stderr cap')
    code=child.wait(timeout=max(.01,58-(time.monotonic()-start)))
    if not disconnect:receiver.finish()
    return {'exit_code':code,'stdout':bytes(out),'stderr':bytes(err),'receiver':receiver,
            'disconnect':cut,'seconds':time.monotonic()-start,'local_ssh_pid':child.pid}
```

## validation_entry.py validate_result lines 111-128
SHA256 ed9bacb8cc9133b17a51b1b55838babad2a1eabac5f6ed2ad6dc20dc4e7c6337

```python
def validate_result(case,receiver):
    files=receiver.finish();observation=receiver.final['observation']
    if observation.get('status')!='OBSERVED_NOT_FULL_ISOLATION_PROOF':raise RuntimeError('case stopped/unknown')
    check_terminal_scope(observation['scope_after'],UNITS[case])
    if case=='V7_SUPERVISOR':
        proof=observation['scope_final']['observation']
        check_sigkill_evidence(proof['namespace_exit'],proof['markers'],
                               proof['memory_events_before'],proof['memory_events_after'])
        return observation
    result=json.loads(files['result.json']['bytes'])
    if result['worker'].get('exit_code')!=0 or result['cleanup']['after']:raise RuntimeError('worker/cleanup mismatch')
    if case=='V8':
        for name,size in {'checks.json':1024,'events.jsonl':1048576,'native.log':8283750}.items():
            if files[name]['size']!=size or files[name]['bytes']!=bytes([len(name)])*size:raise ValueError('V8 actual fixture bytes mismatch')
    else:
        check=json.loads(files['checks.json']['bytes'])
        if check.get('status') not in ('OBSERVED','CONTROLLED_ORPHAN_CREATED'):raise RuntimeError('stimulus not complete')
    return observation
```

## contract.py check_terminal_scope lines 47-62
SHA256 a4c95b271712ae9ff3882abfe3178d81393ca2702883378e73477197b93360e5

```python
def check_terminal_scope(row, unit):
    if type(row.get('exit_code')) is not int or row['exit_code'] != 0:
        raise RuntimeError('scope terminal query failed/unknown')
    p = properties(row['stdout'])
    if set(p) != {'LoadState','ActiveState','SubState','ControlGroup'}:
        raise RuntimeError('incomplete/unexpected terminal scope fields')
    if p['ActiveState'] != 'inactive' or p['SubState'] != 'dead':
        raise RuntimeError('scope not inactive/dead')
    if p['LoadState'] == 'not-found':
        if p['ControlGroup'] != '': raise RuntimeError('absent scope has cgroup')
    elif p['LoadState'] == 'loaded':
        cg = p['ControlGroup']
        if cg and (not cg.startswith('/') or '..' in cg.split('/') or cg.split('/')[-1] != unit):
            raise RuntimeError('terminal scope cgroup identity mismatch')
    else: raise RuntimeError('scope load state unknown')
    return p
```

## contract.py check_sigkill_evidence lines 65-94
SHA256 a4c95b271712ae9ff3882abfe3178d81393ca2702883378e73477197b93360e5

```python
def check_sigkill_evidence(code, markers, before, after):
    # util-linux 2.37.2 unshare --fork re-signals itself with WTERMSIG(child).
    # Direct Python Popen (no shell) therefore observes -9, NOT shell status137.
    ready = [r for r in markers if r.get('name') == 'namespace_ready']
    kill = [r for r in markers if r.get('name') == 'before_self_sigkill']
    if len(ready) != 1 or len(kill) != 1 or not ready[0].get('controlled_tasks'):
        raise RuntimeError('missing/duplicate readiness or SIGKILL stimulus marker')
    r, k = ready[0], kill[0]
    if r.get('case') != 'V7_SUPERVISOR' or k.get('case') != r['case']:
        raise RuntimeError('stimulus case mismatch')
    if not r.get('pid1') or r['pid1'].get('pid') != 1 or k.get('pid1') != r['pid1']:
        raise RuntimeError('stimulus PID1 identity mismatch')
    if k.get('signal') != 9 or k.get('target_pid') != 1 or k.get('operation') != 'os.kill(1, SIGKILL)':
        raise RuntimeError('wrong SIGKILL stimulus')
    if not (type(r.get('observed_ns')) is int and type(k.get('observed_ns')) is int
            and r['observed_ns'] < k['observed_ns'] and markers.index(r) < markers.index(k)):
        raise RuntimeError('stimulus ordering unknown')
    if type(code) is not int or code != -9:
        raise RuntimeError('UNKNOWN: unshare exit does not match direct SIGKILL propagation')
    def events(text):
        rows = [line.split() for line in text.splitlines()]
        if any(len(row) != 2 for row in rows): raise RuntimeError('memory events malformed')
        out = {k:int(v) for k,v in rows}
        if len(out) != len(rows) or 'oom_kill' not in out: raise RuntimeError('memory events incomplete')
        return out
    b, a = events(before), events(after)
    if set(b) != set(a) or any(a[k] < b[k] for k in b): raise RuntimeError('memory events changed schema/reset')
    if any(a[k] != b[k] for k in b if k.startswith('oom')):
        raise RuntimeError('OOM evidence conflicts with expected SIGKILL case')
    return {'expected_direct_popen_exit':-9,'marker_order_verified':True,'oom_delta':0}
```

## cases.py operation lines 55-64
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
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
```

## cases.py fixture lines 67-71
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def fixture(path):
    path.mkdir()
    for name in ('source','rename_source','existing'):
        (path/name).write_bytes(b'legitimate-present-writable-source')
    if (path/'source').stat().st_dev != path.stat().st_dev: raise RuntimeError('EXDEV premise')
```

## cases.py path_result lines 74-77
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def path_result(path):
    return {p.name:({'type':'directory'} if p.is_dir() else
                   {'type':'file','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
            for p in sorted(path.iterdir())}
```

## cases.py allowed_ops lines 80-92
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def allowed_ops(path):
    rows=[]
    for op in OPS:
        operation(path,op)
        target={'write':'existing','truncate':'existing','create':'created','mkdir':'created_dir',
                'link':'linked','rename':'renamed'}[op]
        if not (path/target).exists(): raise RuntimeError('positive operation missing result '+op)
        if op=='write' and not (path/target).read_bytes().startswith(b'z'):raise RuntimeError('positive write absent')
        if op=='truncate' and (path/target).stat().st_size!=0:raise RuntimeError('positive truncate absent')
        if op=='link' and not os.path.samefile(path/'source',path/target):raise RuntimeError('positive link identity')
        if op=='rename' and (path/'rename_source').exists():raise RuntimeError('positive rename source remains')
        rows.append({'operation':op,'return':'completed','path':str(path),'after':path_result(path)})
    return rows
```

## cases.py denied_ops lines 95-107
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def denied_ops(path):
    rows = []
    for op in OPS:
        before=path_result(path)
        try: operation(path,op)
        except OSError as exc:
            after=path_result(path)
            rows.append({'operation':op,'errno':exc.errno,'error':str(exc),
                         'path':str(path),'before':before,'after':after})
            if exc.errno != errno.EACCES: raise RuntimeError('denial not EACCES: '+repr(rows))
            if before!=after:raise RuntimeError('denied operation changed fixture '+op)
        else: raise RuntimeError('write unexpectedly allowed: '+op)
    return rows
```

## cases.py exec_python_ops lines 110-122
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def exec_python_ops(denied, positive, restricted):
    code = ("import json,sys;from pathlib import Path;sys.path.insert(0,'/tmp/code');"
            "from cases import allowed_ops,denied_ops;"
            "a=denied_ops(Path(sys.argv[1])) if sys.argv[3]=='restricted' else allowed_ops(Path(sys.argv[1]));"
            "b=allowed_ops(Path(sys.argv[2]));print(json.dumps({'first':a,'positive':b}))")
    argv=[sys.executable,'-B','-I','-S','-c',code,str(denied),str(positive),
          'restricted' if restricted else 'control']
    row=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,timeout=3,check=False)
    evidence={'argv':argv,'exit_code':row.returncode,'stdout':row.stdout.decode(),
              'stderr':row.stderr.decode(),'first_after':path_result(denied),'positive_after':path_result(positive)}
    if row.returncode!=0:raise RuntimeError('exec Python fixture failed '+repr(evidence))
    evidence['operations']=json.loads(evidence['stdout'])
    return evidence
```

## cases.py shell_write lines 125-140
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def shell_write(path, denied):
    before=path_result(path)
    argv=['/bin/sh','-c','printf allowed > "$1/shell_written"','cl52-v2',str(path)]
    row=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,timeout=3,check=False,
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
```

## cases.py v2 lines 143-180
SHA256 8ff1bcc34c62af7caaafbcd56bd520b71d77b421a1b5f28c59042f50efe12cb4

```python
def v2(cpu):
    root = Path('/tmp/fixture-v2'); root.mkdir()
    control = root/'control'; denied = root/'denied'; positive = root/'allowed'
    control.mkdir();denied.mkdir();positive.mkdir()
    for domain in (control,denied,positive):
        for role in ('parent','child','exec','exec-positive','shell'):fixture(domain/role)
    controls={'parent':allowed_ops(control/'parent'),
              'exec':exec_python_ops(control/'exec',control/'exec-positive',False),
              'shell':shell_write(control/'shell',False)}
    # Outer production-shaped policy permits all /tmp. Inner policy is a synthetic
    # stricter domain on that SAME tmpfs, not a write attempt against a shared map.
    guard = landlock([str(positive),'/tmp/reports'])
    parent = {'denials':denied_ops(denied/'parent'),'positive':allowed_ops(positive/'parent')}
    readfd, writefd = os.pipe(); child = os.fork()
    if child == 0:
        os.close(readfd)
        try:
            observed = {'denials':denied_ops(denied/'child'),'positive':allowed_ops(positive/'child')}
            data=json.dumps(observed).encode()
            if len(data)>65536:raise RuntimeError('child observation cap')
            while data:data=data[os.write(writefd,data):]
            os.close(writefd);os._exit(0)
        except BaseException: os._exit(1)
    os.close(writefd)
    data=b''
    while True:
        block=os.read(readfd,8192)
        if not block:break
        data+=block
        if len(data)>65536:raise RuntimeError('child observation cap')
    os.close(readfd)
    pid,status = os.waitpid(child,0)
    if os.waitstatus_to_exitcode(status) != 0: raise RuntimeError('inherited child guard failed')
    executed=exec_python_ops(denied/'exec',positive/'exec',True)
    shell={'denied':shell_write(denied/'shell',True),'positive':shell_write(positive/'shell',False)}
    return {'case':'V2','status':'OBSERVED','controls':controls,'parent':parent,
            'child':json.loads(data),'child_wait_status':status,'exec':executed,'shell':shell,'nested_guard':guard,
            'fixture_policy_difference':'extra nested restriction inside writable /tmp; shared source writes NOT attempted'}
```

## remote.py scope_stage lines 81-113
SHA256 5043c4944a4c071df9c0e36f0da0a7230e940a3ed508474780f0528fd0691e8a

```python
def scope_stage(bundle,case,cpu):
    signal.signal(signal.SIGALRM,deadline);signal.alarm(43)
    for sig in (signal.SIGHUP,signal.SIGTERM,signal.SIGINT):signal.signal(sig,deadline)
    check_affinity(sorted(os.sched_getaffinity(0)),cpu)
    cg=cgroup_path(required_text('/proc/self/cgroup'));root=Path('/sys/fs/cgroup')/cg.lstrip('/')
    values={n:required_text(root/n) for n in ('memory.max','memory.swap.max','pids.max')}
    check_limits(values,case)
    show=checked(['systemctl','--user','show',UNITS[case],'--no-pager',
                  '--property=ControlGroup,RuntimeMaxUSec,TimeoutStopUSec,KillMode,SendSIGKILL'],2)
    props=properties(show['stdout']);check_scope(UNITS[case],cg,props)
    bundle['scope_observation']={'unit':UNITS[case],'cgroup':cg,'limits':values,'properties':props,
            'affinity':sorted(os.sched_getaffinity(0)),'cpu_max':read_text(root/'cpu.max'),
            'cpu_hard_quota_claimed':False}
    argv=['unshare','--user','--map-root-user','--mount','--pid','--fork','--mount-proc',
          sys.executable,'-B','-I','-S','-c',BOOTSTRAP,'namespace',case,str(cpu)]
    memory_before=required_text(root/'memory.events') if case=='V7_SUPERVISOR' else None
    row=bounded_child(argv,json.dumps(bundle).encode(),41)
    # Relay only complete namespace frames. Expected SIGKILL has no namespace final.
    if case=='V7_SUPERVISOR':
        ready=Receiver();ready.feed(row['stdout'])
        memory_after=required_text(root/'memory.events')
        proof=check_sigkill_evidence(row['exit_code'],ready.metadata,memory_before,memory_after)
        emit_reports({}, {'case':case,'scope':bundle['scope_observation'],
            'namespace_exit':row['exit_code'],'stderr':row['stderr'].decode(errors='replace'),
            'markers':ready.metadata,'sigkill_evidence':proof,
            'memory_events_before':memory_before,'memory_events_after':memory_after,
            'namespace_cleanup_observation':'kernel PID namespace teardown; exact scope checked by parent'})
        return 0
    receiver=Receiver();receiver.feed(row['stdout']);receiver.finish()
    emit_reports({n:v['bytes'] for n,v in receiver.files.items()},
                 {'namespace_final':receiver.final,'namespace_exit':row['exit_code'],
                  'stderr':row['stderr'].decode(errors='replace'),'scope':bundle['scope_observation']})
    return row['exit_code']
```

## linux_kernel.py run_namespace lines 181-272
SHA256 c064dcf27d71cd6557d45c464b738593f1d9fdca8d26f590766219f6849c85cc

```python
def run_namespace(bundle, case, cpu):
    import resource
    from cases import run_case
    if os.getpid() != 1: raise RuntimeError('PID1 required')
    for sig in (signal.SIGHUP,signal.SIGTERM,signal.SIGINT,signal.SIGALRM): signal.signal(sig,stop_signal)
    signal.signal(signal.SIGCHLD, lambda signum,frame: None)
    signal.alarm(35)
    start = time.time_ns(); worker = None; outcome = {'status': 'NOT_RUN'}; cleanup = None
    check_affinity(sorted(os.sched_getaffinity(0)), cpu)
    private_mounts()
    closed = close_inherited()
    os.environ.update(THREAD_ENV)
    for k in ('HOME','TMPDIR','TMP','TEMP','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR'):
        os.environ[k] = '/tmp/runtime'
    os.environ['CUDA_VISIBLE_DEVICES'] = ''; os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    Path('/tmp/runtime').mkdir(); root = Path('/tmp/reports'); root.mkdir()
    Path('/tmp/code').mkdir()
    # stdin contents are bound before writing, and only these fresh tmpfs files are written.
    for name, content in bundle['sources'].items():
        if '/' in name or '\\' in name or name in ('.','..'): raise ValueError('invalid code name')
        raw = content.encode()
        if hashlib.sha256(raw).hexdigest() != bundle['sha256'][name]: raise ValueError('stdin source SHA')
        with open('/tmp/code/'+name, 'xb') as f: f.write(raw)
    os.chdir('/tmp')
    resource.setrlimit(resource.RLIMIT_FSIZE,(FILE_LIMIT,FILE_LIMIT))
    resource.setrlimit(resource.RLIMIT_AS,(16*1024**3,16*1024**3))
    guard = landlock(['/tmp','/dev/shm'])
    try:
        worker = os.fork()
        if worker == 0:
            try:
                fd = os.open(str(root/'native.log'),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
                os.dup2(fd,1); os.dup2(fd,2); os.close(fd)
                result = run_case(case, cpu)
                if case != 'V8': write_json(root/'checks.json', result)
                os._exit(0)
            except BaseException as exc:
                try: write_json(root/'checks.json', {'status':'ERROR','error':repr(exc)})
                finally: os._exit(1)
        worker_identity = identity(worker)
        if case in ('V7_SUPERVISOR','V7_DISCONNECT'):
            ready_deadline=time.monotonic()+3
            while True:
                waited,status=os.waitpid(worker,os.WNOHANG)
                if waited:
                    outcome={'status':'EXITED','identity':worker_identity,'wait_status':status,
                             'exit_code':os.waitstatus_to_exitcode(status)}
                    if outcome['exit_code']!=0:raise RuntimeError('readiness worker failed')
                    break
                if time.monotonic()>ready_deadline:raise TimeoutError('controlled orphan readiness missing')
                time.sleep(.01)
            checks=json.loads((root/'checks.json').read_text())
            if checks.get('status')!='CONTROLLED_ORPHAN_CREATED':raise RuntimeError('orphan stimulus not ready')
            emit_observation({'name':'namespace_ready','case':case,'pid1':identity(1),
                'observed_ns':time.time_ns(),
                'worker':worker_identity,'checks':checks,'scope':bundle['scope_observation'],
                'landlock':guard,'affinity':sorted(os.sched_getaffinity(0)),
                'controlled_tasks':namespace_tasks()})
        if case == 'V7_SUPERVISOR':
            # Deliberately abnormal own namespace PID1; kernel tears down its tasks.
            time.sleep(1)
            emit_observation({'name':'before_self_sigkill','case':case,'pid1':identity(1),
                'observed_ns':time.time_ns(),'target_pid':1,'signal':int(signal.SIGKILL),
                'operation':'os.kill(1, SIGKILL)'})
            os.kill(1, signal.SIGKILL)
        if case == 'V7_DISCONNECT':
            # Deliberately outlast the caller's 20s transport cut, but never the 35s alarm.
            time.sleep(30)
        while outcome.get('status') != 'EXITED':
            waited, status = os.waitpid(worker, os.WNOHANG)
            if waited:
                outcome = {'status':'EXITED','identity':worker_identity,
                           'wait_status':status,'exit_code':os.waitstatus_to_exitcode(status)}
                break
            time.sleep(.01)
    except BaseException as exc:
        outcome = {'status':'ERROR','error':repr(exc)}
    finally:
        signal.alarm(0)
        # A second finite alarm also covers cleanup and report generation; no indefinite wait/write.
        signal.alarm(8)
        cleanup = reap_namespace(time.monotonic()+2)
        record = {'case':case,'pid1':identity(1),'selected_cpu':cpu,
                  'affinity':sorted(os.sched_getaffinity(0)),'closed_inherited_fds':closed,
                  'landlock':guard,'worker':outcome,'cleanup':cleanup,
                  'started_ns':start,'finished_ns':time.time_ns(),
                  'scope':bundle['scope_observation'],'server_approval_is_separate':True}
        write_json(root/'result.json',record)
        files = stable_reports(root)  # All other tasks have been reaped first.
        emit_reports(files, {'case':case,'cleanup_empty':not cleanup['after']})
        signal.alarm(0)
    return 0 if outcome.get('exit_code') == 0 else 1
```

