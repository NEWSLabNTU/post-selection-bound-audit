"""Pending one-case remote stdin entry. Import does not execute any probe."""
import ctypes
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import selectors
import signal
import subprocess
import sys
import time

from contract import CASES, UNITS, MEMORY, check_limits, check_scope, check_affinity, choose_cpu, properties, scope_argv, check_terminal_scope, check_abrupt_exit_evidence, profile, plan_scope, check_comparison_scope, check_comparison_result
from protocol import Receiver, WIRE_LIMIT, PREFIX, frames, encode, Capture, child_facts, failure_files, DIAGNOSTIC_SCHEMA
from linux_kernel import run_namespace, emit_reports, emit_observation, error_record, identity
from v0_basis import checked, command, read_text, required_text, cgroup_path, check_controllers

SOURCE_NAMES = ('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py')
BOOTSTRAP = r'''
import hashlib,json,sys,types
raw=sys.stdin.buffer.read(2097153)
if len(raw)>2097152: raise RuntimeError('stdin bundle cap')
b=json.loads(raw)
order=('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py')
if set(b['sources'])!=set(order): raise RuntimeError('fixed module set required')
for name in order:
 source=b['sources'][name]
 if hashlib.sha256(source.encode()).hexdigest()!=b['sha256'][name]: raise RuntimeError('source hash mismatch')
 module=types.ModuleType(name[:-3]);module.__file__='<bound-stdin>/'+name
 sys.modules[name[:-3]]=module
 exec(compile(source,module.__file__,'exec'),module.__dict__)
raise SystemExit(sys.modules['remote'].stage(b,sys.argv[1],sys.argv[2],int(sys.argv[3])))
'''


def deadline(signum,frame): raise TimeoutError('case signal/deadline '+str(signum))


def bounded_child(argv, payload, timeout):
    """Only the direct handle created here is waited; no global process lookup."""
    child=None; start=time.monotonic(); row={'pid':None,'exit_code':None,'started_ns':time.time_ns(),
        'argv_sha256':hashlib.sha256(json.dumps(argv,ensure_ascii=True).encode()).hexdigest()}
    captures={'output':Capture(WIRE_LIMIT),'error':Capture(256*1024)}
    pending=memoryview(payload);lines=bytearray()
    try:
        child=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,close_fds=True)
        row['pid']=child.pid
        try:row['identity']=identity(child.pid)
        except BaseException as exc:row['identity_error']=error_record(exc,'CHILD_IDENTITY_OBSERVATION')
        for fd in (child.stdin.fileno(),child.stdout.fileno(),child.stderr.fileno()):os.set_blocking(fd,False)
        with selectors.DefaultSelector() as sel:
            sel.register(child.stdin,selectors.EVENT_WRITE,'input')
            sel.register(child.stdout,selectors.EVENT_READ,'output');sel.register(child.stderr,selectors.EVENT_READ,'error')
            while sel.get_map():
                remaining=timeout-(time.monotonic()-start)
                if remaining<=0:raise TimeoutError('child I/O deadline; scope RuntimeMax remains authoritative')
                for key,event in sel.select(min(.2,remaining)):
                    if key.data=='input':
                        if pending:
                            try:pending=pending[os.write(key.fd,pending[:65536]):]
                            except BlockingIOError:continue
                        if not pending:sel.unregister(key.fileobj);key.fileobj.close()
                    else:
                        try:data=os.read(key.fd,65536)
                        except BlockingIOError:continue
                        if not data:
                            captures[key.data].eof=True
                            sel.unregister(key.fileobj);key.fileobj.close();continue
                        if not captures[key.data].add(data):raise RuntimeError('child transport cap')
                        if key.data=='output':
                            lines.extend(data)
                            while b'\n' in lines:
                                line,_,rest=lines.partition(b'\n');lines=bytearray(rest)
                                if line.startswith(PREFIX):
                                    obs=json.loads(line[len(PREFIX):])
                                    if obs.get('kind')=='observation':emit_observation({k:v for k,v in obs.items() if k!='kind'})
                            if len(lines)>96*1024:raise RuntimeError('child line cap')
            code=child.wait(timeout=max(.01,timeout-(time.monotonic()-start)))
            row['exit_code']=code
    except BaseException as exc:
        row['capture_error']=error_record(exc,'BOUNDED_CHILD_IO')
    finally:
        # Same direct handles, no additional signal, wait or reconnect on failure.
        if child is not None:
            try:
                if row['exit_code'] is None:row['exit_code']=child.poll()
            except BaseException as exc:row['exit_observation_error']=error_record(exc,'CHILD_POLL')
            for stream in (child.stdin,child.stdout,child.stderr):
                try:
                    if not stream.closed:stream.close()
                except BaseException as exc:
                    row.setdefault('handle_close_errors',[]).append(error_record(exc,'PIPE_CLOSE'))
        row.update(stdout=bytes(captures['output'].data),stderr=bytes(captures['error'].data),
            streams={n:captures[k].facts() for n,k in (('stdout','output'),('stderr','error'))},
            seconds=time.monotonic()-start,finished_ns=time.time_ns())
    return row


def decode_child(row, layer, complete=True):
    facts=child_facts(row)  # Exit/buffers are fixed before feed or finish can fail.
    receiver=Receiver();protocol_error=None
    try:
        receiver.feed(row['stdout'])
        if complete:receiver.finish()
    except BaseException as exc:protocol_error=error_record(exc,layer+'_PROTOCOL')
    return facts,receiver,protocol_error


def scope_stage(bundle,case,cpu):
    limits=profile(case)
    signal.signal(signal.SIGALRM,deadline);signal.alarm(limits['scope_alarm'])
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
    memory_before=required_text(root/'memory.events') if case in ('V7_SUPERVISOR','REAL') else None
    row=bounded_child(argv,json.dumps(bundle).encode(),limits['namespace_wait'])
    facts,receiver,parse_error=decode_child(row,'SCOPE',complete=case!='V7_SUPERVISOR')
    execution_error=row.get('capture_error')
    try:
        if execution_error or parse_error:raise RuntimeError('namespace transport/protocol incomplete')
        # Expected abrupt PID1 exit requires exact readiness/stimulus/exit proof.
        if case=='V7_SUPERVISOR':
            memory_after=required_text(root/'memory.events')
            proof=check_abrupt_exit_evidence(row['exit_code'],receiver.metadata,memory_before,memory_after,receiver.final)
            emit_reports({}, {'case':case,'scope':bundle['scope_observation'],'child_facts':facts,
                'namespace_exit':row['exit_code'],'stderr':row['stderr'].decode(errors='replace'),
                'markers':receiver.metadata,'abrupt_exit_evidence':proof,'namespace_final':receiver.final,
                'memory_events_before':memory_before,'memory_events_after':memory_after,
                'namespace_cleanup_observation':'kernel PID namespace teardown; exact scope checked by parent'})
            return 0
        emit_reports({n:v['bytes'] for n,v in receiver.files.items()},
                     {'namespace_final':receiver.final,'namespace_exit':row['exit_code'],'child_facts':facts,
                      'stderr':row['stderr'].decode(errors='replace'),'scope':bundle['scope_observation'],
                      'memory_events_before':memory_before,
                      'memory_events_after':read_text(root/'memory.events') if case=='REAL' else None,
                      'memory_peak_observation':read_text(root/'memory.peak') if case=='REAL' else None})
        return row['exit_code'] if row['exit_code'] is not None else 1
    except BaseException as exc:
        if getattr(exc,'report_emission_started',False):raise
        files=failure_files('SCOPE',row,receiver,execution_error or (None if parse_error else error_record(exc,'SCOPE_RELAY')),
                            parse_error,{'case':case,'scope':bundle['scope_observation']})
        emit_reports(files,{'case':case,'status':'STOPPED','report_origin':'outer_failure_diagnostic',
                            'schema':DIAGNOSTIC_SCHEMA,'layer':'SCOPE','child_facts':facts})
        return 1


def preflight(case):
    result={'nvidia_smi':checked(['nvidia-smi'],3),'kernel':os.uname().release}
    if os.uname().machine!='x86_64':raise RuntimeError('architecture mismatch')
    libc=ctypes.CDLL(None,use_errno=True);libc.syscall.restype=ctypes.c_long
    abi=libc.syscall(444,ctypes.c_void_p(0),0,1);result['landlock_abi']=abi
    if abi<3:raise RuntimeError('Landlock ABI<3')
    lsm=required_text('/sys/kernel/security/lsm')
    if 'landlock' not in lsm.split(','):raise RuntimeError('Landlock not in readable LSM list')
    result['namespace_policy']={p:read_text(p) for p in (
        '/proc/sys/kernel/unprivileged_userns_clone','/proc/sys/kernel/apparmor_restrict_unprivileged_userns',
        '/proc/sys/user/max_user_namespaces')}
    for p,want in (('/proc/sys/kernel/unprivileged_userns_clone','1'),
                   ('/proc/sys/kernel/apparmor_restrict_unprivileged_userns','0')):
        row=result['namespace_policy'][p]
        if row['status']=='UNKNOWN' or (row['status']=='READ' and row['text']!=want):raise RuntimeError('namespace policy restrictive/unknown')
    ns=result['namespace_policy']['/proc/sys/user/max_user_namespaces']
    if ns['status']!='READ' or int(ns['text'])<=0:raise RuntimeError('user namespaces unavailable')
    mem=required_text('/proc/meminfo');a=[x for x in mem.splitlines() if x.startswith('MemAvailable:')]
    if len(a)!=1 or int(a[0].split()[1])*1024<2*MEMORY:raise RuntimeError('available memory below16GiB/unknown')
    result['mem_available_line']=a[0]
    manager='user@'+str(os.getuid())+'.service'
    props=properties(checked(['systemctl','show',manager,'--no-pager','--property=ControlGroup'],2)['stdout'])
    cg=props.get('ControlGroup','')
    if not cg.startswith('/') or '..' in PurePosixPath(cg).parts:raise RuntimeError('user cgroup path')
    ctr=required_text(Path('/sys/fs/cgroup')/cg.lstrip('/')/'cgroup.controllers');check_controllers(ctr)
    result['user_controllers']=ctr
    before=command(['systemctl','--user','show',UNITS[case],'--no-pager','--property=LoadState,ActiveState'],2)
    result['scope_before']=before
    if properties(before['stdout']).get('LoadState')!='not-found':raise RuntimeError('scope already exists/unknown')
    if len(list(Path('/proc/self/task').iterdir()))!=1:raise RuntimeError('parent not single threaded')
    allowed=sorted(os.sched_getaffinity(0));cpu=choose_cpu(allowed);os.sched_setaffinity(0,{cpu})
    check_affinity(sorted(os.sched_getaffinity(0)),cpu)
    result['parent_affinity']={'allowed_before':allowed,'selected_cpu':cpu,'after':sorted(os.sched_getaffinity(0))}
    return result,cpu


def remote_case(bundle,case):
    if sys.platform!='linux' or case not in CASES+('REAL',):raise RuntimeError('fixed Linux modes only')
    limits=profile(case)
    for sig in (signal.SIGHUP,signal.SIGTERM,signal.SIGINT,signal.SIGALRM):signal.signal(sig,deadline)
    signal.alarm(limits['parent_seconds']);start=time.monotonic();record={'case':case,'started_ns':time.time_ns(),'status':'NOT_RUN',
        'profile':limits,'execution_binding':bundle.get('execution_binding')}
    attempted=False;files={};row=None;receiver=None;parse_error=None
    try:
        record['preflight'],cpu=preflight(case)
        if time.monotonic()-start>limits['preflight_seconds']:raise RuntimeError('preflight leaves insufficient budget')
        attempted=True
        row=bounded_child(scope_argv(case,sys.executable,BOOTSTRAP,cpu),json.dumps(bundle).encode(),limits['scope_wait'])
        facts,receiver,parse_error=decode_child(row,'REMOTE_PARENT')
        record.update({'scope_run_exit':row['exit_code'],'scope_run_seconds':row['seconds'],'child_facts':facts})
        if row.get('capture_error') or parse_error:raise RuntimeError('scope transport/protocol incomplete')
        files={n:v['bytes'] for n,v in receiver.files.items()};record['scope_final']=receiver.final
        record['scope_stderr']=row['stderr'].decode(errors='replace')
        if case=='REAL':
            checks=json.loads(files['checks.json'])
            scope=plan_scope(json.loads(bundle['science']['COMPARISON_PLAN.json']))
            check_comparison_scope(bundle['execution_binding'],scope)
            expected_exit=check_comparison_result(checks,scope)
            record['comparison_status']=checks['status']
            if row['exit_code']==expected_exit:record['status']=checks['status']
            else:raise RuntimeError('real worker failed; see retained reports')
        else:
            if row['exit_code']!=0:raise RuntimeError('scope/namespace/case failed')
            record['status']='OBSERVED_NOT_FULL_ISOLATION_PROOF'
    except BaseException as exc:
        failure=error_record(exc,'REMOTE_CASE');record['status']='STOPPED'
        # A complete native failure report remains native; incomplete protocol gets
        # explicitly separate diagnostic files. Neither can become scientific success.
        if not files:
            files=failure_files('REMOTE_PARENT',row,receiver,
                (row or {}).get('capture_error') or (None if parse_error else failure),parse_error,{'case':case})
            record['report_origin']='outer_failure_diagnostic'
        record['error_summary']={'stage':failure['stage'],'error_type':failure['error_type']}
    finally:
        if attempted:
            try:
                after=command(['systemctl','--user','show',UNITS[case],'--no-pager',
                               '--property=LoadState,ActiveState,SubState,ControlGroup'],2)
                record['scope_after']=after
                check_terminal_scope(after,UNITS[case])
            except BaseException as exc:
                record['scope_after_error']=error_record(exc,'SCOPE_TERMINAL_QUERY');record['status']='STOPPED_CLEANUP_UNKNOWN'
        record['finished_ns']=time.time_ns()
        try:emit_reports(files,record,seconds=2)
        except BaseException as exc:
            if getattr(exc,'report_emission_started',False):raise
            files=failure_files('REMOTE_PARENT_REPORT',row,receiver,error_record(exc,'REMOTE_EMIT'),parse_error,
                {'case':case,'scope_after':record.get('scope_after'),
                 'scope_after_error':record.get('scope_after_error')})
            record={'case':case,'status':'STOPPED','report_origin':'outer_failure_diagnostic',
                    'scope_after':record.get('scope_after'),'finished_ns':time.time_ns()}
            emit_reports(files,record,seconds=2)
        signal.alarm(0)
    return 0 if record['status'] in ('OBSERVED_NOT_FULL_ISOLATION_PROOF','EXACT_MATCH_ALL') else (
        3 if record['status']=='DIFFERENCES_BRANCH_3' else 1)


def stage(bundle,stage_name,case,cpu):
    try:
        if stage_name=='scope':return scope_stage(bundle,case,cpu)
        if stage_name=='namespace':return run_namespace(bundle,case,cpu)
        raise ValueError('fixed stage required')
    except BaseException as exc:
        os.write(2,(json.dumps(error_record(exc,stage_name.upper()),ensure_ascii=True)+'\n').encode())
        raise
