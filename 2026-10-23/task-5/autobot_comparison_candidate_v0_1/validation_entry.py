"""Future once-only local SSH entry, gated by a separate exact approval.

Not executed during local preparation. stdout reports have a bounded streaming receiver.
V7 transport termination targets ONLY the SSH process this program just created.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import queue
import subprocess
import threading
import time

from contract import CASES, UNITS, approval, properties, check_terminal_scope, check_abrupt_exit_evidence, profile, plan_scope, check_comparison_scope, check_comparison_result
from prepare_stdin import payload
from protocol import Receiver, Capture, WIRE_LIMIT, failure_files, child_facts
from linux_kernel import error_record

HOST='thsxw@10.4.42.243'
HOST_KEY='SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
PYTHON='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def verify_files(root,manifest):
    for name,digest in manifest['files'].items():
        p=Path(name)
        if p.is_absolute() or '..' in p.parts:raise ValueError('manifest traversal')
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=digest:raise ValueError('manifest mismatch '+name)


def pinned_ed25519_keys(found):
    selected=[];ignored=[]
    for line_number,line in enumerate(found.splitlines(),1):
        line=line.strip()
        if not line or line.startswith('#'):continue
        fields=line.split()
        if fields[0].startswith('@'):
            raise ValueError('unsupported/revoked host key marker at line '+str(line_number))
        if len(fields)<3:
            raise ValueError('malformed host key record at line '+str(line_number))
        keytype=fields[1]
        try:blob=base64.b64decode(fields[2],validate=True)
        except ValueError as exc:
            raise ValueError('malformed host key base64 at line '+str(line_number)) from exc
        if not blob:raise ValueError('empty host key at line '+str(line_number))
        if keytype!='ssh-ed25519':
            ignored.append({'line':line_number,'key_type':keytype})
            continue
        fingerprint='SHA256:'+base64.b64encode(hashlib.sha256(blob).digest()).decode('ascii').rstrip('=')
        selected.append({'line':line_number,'fingerprint':fingerprint})
    if not selected or {row['fingerprint'] for row in selected}!={HOST_KEY}:
        raise ValueError('pinned public ed25519 fingerprint missing/mismatch')
    return {'selected':selected,'ignored_non_ed25519':ignored}


def ssh_argv(config,command):
    if config.get('host')!=HOST or config.get('host_fingerprint')!=HOST_KEY:
        raise ValueError('registered connection only')
    # Public known_hosts evidence only; never read the private identity contents.
    found=subprocess.run(['ssh-keygen','-F','10.4.42.243','-f',config['known_hosts']],
        capture_output=True,timeout=2,check=True).stdout.decode()
    pinned_ed25519_keys(found)
    return ['ssh','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
            '-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=5',
            '-o','UserKnownHostsFile='+config['known_hosts'],'-i',config['identity_file'],HOST,command]


class TransportFailure(RuntimeError):
    def __init__(self,message,state):
        super().__init__(message);self.state=state


def transport(argv,data,disconnect=False,case='V1'):
    state={}
    try:return _transport(argv,data,disconnect,state,case)
    except BaseException as exc:
        child=state.pop('handle',None)
        snapshot=state.pop('snapshot',None)
        if snapshot is not None:state.update(snapshot())
        try:state['exit_code']=child.poll() if child is not None else state.get('exit_code')
        except BaseException as poll_error:
            state['exit_observation_error']=error_record(poll_error,'LOCAL_CHILD_POLL')
            state.setdefault('exit_code',None)
        state['exit_code_unknown']=state['exit_code'] is None
        state['error_record']=error_record(exc,'LOCAL_TRANSPORT')
        state['finished_ns']=time.time_ns()
        state['seconds']=time.monotonic()-state.pop('started_monotonic',time.monotonic())
        raise TransportFailure(repr(exc),state) from exc


def _transport(argv,data,disconnect,state,case='V1'):
    limits=profile(case)
    start=time.monotonic()
    state.update(started_ns=time.time_ns(),started_monotonic=start,
        argv_sha256=hashlib.sha256(json.dumps(argv,ensure_ascii=True).encode()).hexdigest())
    child=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,close_fds=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    q=queue.Queue(maxsize=16)
    captures={n:Capture(limit) for n,limit in (('stdout',WIRE_LIMIT),('stderr',256*1024))}
    lock=threading.Lock();stop=threading.Event();reader_errors=[]
    state.update(handle=child,local_ssh_pid=child.pid,pid=child.pid,
        identity={'pid':child.pid,'start_ticks':None,'binding':'direct local Popen handle; start ticks not observed'})
    def snapshot():
        stop.set()
        with lock:
            return {**{n:bytes(c.data) for n,c in captures.items()},
                    'streams':{n:c.facts() for n,c in captures.items()},
                    'reader_errors':list(reader_errors),'snapshot_ns':time.time_ns(),
                    'reader_completion_unknown':not all(c.eof for c in captures.values())}
    state['snapshot']=snapshot
    def enqueue(value):
        while not stop.is_set():
            try:q.put(value,timeout=.05);return
            except queue.Full:pass
    def reader(stream,kind):
        try:
            while not stop.is_set():
                # One buffered raw read: short flushed readiness must arrive before EOF.
                block=stream.read1(32768)
                with lock:
                    if not block:captures[kind].eof=True;break
                    within=captures[kind].add(block)
                enqueue((kind,block))
                if not within:raise ValueError(kind+' actual received cap')
        except BaseException as exc:
            with lock:reader_errors.append(error_record(exc,'LOCAL_'+kind.upper()+'_READ'))
            enqueue(('reader_error',(kind+': '+repr(exc)).encode()))
        finally:enqueue((kind,None))
    def writer():
        try:child.stdin.write(data);child.stdin.close()
        except BaseException as exc:enqueue(('writer_error',repr(exc).encode()))
    for stream,kind in ((child.stdout,'stdout'),(child.stderr,'stderr')):
        threading.Thread(target=reader,args=(stream,kind),daemon=True).start()
    threading.Thread(target=writer,daemon=True).start()
    receiver=Receiver();out=bytearray();err=bytearray();closed=set();cut=None
    state.update(stdout=out,stderr=err,receiver=receiver)
    while len(closed)<2:
        elapsed=time.monotonic()-start
        if elapsed>limits['transport_seconds']:raise TimeoutError('local case deadline; SSH/scope status uncertain; no retry')
        if disconnect and cut is None and elapsed>=20:
            if child.poll() is not None:raise RuntimeError('transport exited before planned disconnect stimulus')
            ready=[r for r in receiver.metadata if r.get('name')=='namespace_ready' and r.get('case')=='V7_DISCONNECT']
            if len(ready)!=1 or not ready[0].get('controlled_tasks'):
                raise RuntimeError('no namespace readiness: disconnect stimulus NOT sent')
            child.terminate();cut={'local_ssh_pid':child.pid,'seconds':elapsed,'operation':'terminate exact local SSH handle'}
            state['disconnect']=cut
        try:kind,block=q.get(timeout=.05)
        except queue.Empty:continue
        if kind in ('writer_error','reader_error'):raise RuntimeError(block.decode())
        if block is None:closed.add(kind);continue
        if kind=='stdout':
            out.extend(block)
            try:receiver.feed(block)
            except BaseException as exc:
                state['protocol_error']=error_record(exc,'LOCAL_PROTOCOL_FEED');raise
        else:
            err.extend(block)
            if len(err)>256*1024:raise ValueError('SSH stderr cap')
    code=child.wait(timeout=max(.01,limits['wait_seconds']-(time.monotonic()-start)))
    state['exit_code']=code
    if not disconnect:
        try:receiver.finish()
        except BaseException as exc:
            state['protocol_error']=error_record(exc,'LOCAL_PROTOCOL_FINISH');raise
    observed=snapshot()
    return {'exit_code':code,'stdout':bytes(out),'stderr':bytes(err),'receiver':receiver,
            'disconnect':cut,'seconds':time.monotonic()-start,'local_ssh_pid':child.pid,
            'child_facts':child_facts(dict(state,**observed,finished_ns=time.time_ns()))}


def validate_result(case,receiver,scope=None):
    files=receiver.finish();observation=receiver.final['observation']
    if case=='REAL':
        check_terminal_scope(observation['scope_after'],UNITS[case])
        result=json.loads(files['result.json']['bytes']);checks=json.loads(files['checks.json']['bytes'])
        if result['cleanup']['after']: raise RuntimeError('cleanup not empty')
        if scope is None:raise RuntimeError('expected real scope required')
        check_comparison_scope(observation['execution_binding'],scope)
        expected=check_comparison_result(checks,scope)
        if result['worker'].get('exit_code')!=expected or observation.get('status')!=checks['status']:
            raise RuntimeError('real result/worker/remote mismatch')
        return observation
    if observation.get('status')!='OBSERVED_NOT_FULL_ISOLATION_PROOF':raise RuntimeError('case stopped/unknown')
    check_terminal_scope(observation['scope_after'],UNITS[case])
    if case=='V7_SUPERVISOR':
        proof=observation['scope_final']['observation']
        check_abrupt_exit_evidence(proof['namespace_exit'],proof['markers'],
                               proof['memory_events_before'],proof['memory_events_after'],proof['namespace_final'])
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


def archive_transport_failure(local, exc, case):
    """Archive first facts before diagnostic construction can itself fail."""
    state=dict(exc.state);receiver=state.pop('receiver',None)
    metadata={k:v for k,v in state.items() if k not in ('stdout','stderr')}
    metadata.update(error=str(exc),finished_ns=time.time_ns(),no_retry=True)
    try:
        for name in ('stdout','stderr'):(local/(name+'.bin')).write_bytes(state.get(name,b''))
        (local/'TRANSPORT_FAILURE.json').write_text(json.dumps(metadata,ensure_ascii=True,indent=2),encoding='ascii')
        try:
            diagnostic=failure_files('LOCAL_ARCHIVE',state,receiver,state.get('error_record'),state.get('protocol_error'),
                {'case':case,'reader_errors':state.get('reader_errors'),'reader_completion_unknown':state.get('reader_completion_unknown')})
            for name,raw in diagnostic.items():(local/name).write_bytes(raw)
        except BaseException as diagnostic_error:
            metadata['diagnostic_archive_error']=error_record(diagnostic_error,'LOCAL_DIAGNOSTIC_ARCHIVE')
            (local/'TRANSPORT_FAILURE.json').write_text(json.dumps(metadata,ensure_ascii=True,indent=2),encoding='ascii')
    except BaseException as archive_error:
        exc.state['archive_error']=error_record(archive_error,'LOCAL_RAW_ARCHIVE')
        raise exc from archive_error


def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--transport',required=True)
    p.add_argument('--output',required=True);p.add_argument('--mode',choices=('validation','real'),required=True);args=p.parse_args()
    root=Path(__file__).parent;raw=(root/'FILES.json').read_bytes();sha=hashlib.sha256(raw).hexdigest()
    mode='real_comparison' if args.mode=='real' else 'validation_v1_v8'
    plan_sha=hashlib.sha256((root/'comparison/COMPARISON_PLAN.json').read_bytes()).hexdigest()
    scope=plan_scope(json.loads((root/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8')))
    approved=json.loads(Path(args.approval).read_text(encoding='utf-8'));approval(approved,sha,mode,plan_sha,scope)
    if (approved.get('fixture_scope') or approved.get('test_only')) and not getattr(transport,'local_fixture_boundary',False):
        raise PermissionError('LOCAL_TEST_FIXTURE must stop at a local substituted send boundary')
    verify_files(root,json.loads(raw));config=json.loads(Path(args.transport).read_text(encoding='utf-8'))
    output=Path(args.output)
    if output.exists():raise FileExistsError('one-shot new local evidence directory required')
    output.mkdir(parents=False);started=time.monotonic()
    for case in (('REAL',) if args.mode=='real' else CASES):
        if args.mode=='validation' and time.monotonic()-started>540:raise TimeoutError('whole round cannot fit within600s')
        local=output/case;local.mkdir();t0=time.monotonic()
        request=payload(root,case,approved,sha);(local/'stdin.py').write_bytes(request)
        try:
            row=transport(ssh_argv(config,PYTHON+' -B -I -S -'),request,case=='V7_DISCONNECT',case=case)
        except TransportFailure as exc:
            archive_transport_failure(local,exc,case)
            raise
        (local/'stdout.bin').write_bytes(row['stdout']);(local/'stderr.bin').write_bytes(row['stderr'])
        result={k:v for k,v in row.items() if k not in ('stdout','stderr','receiver')}
        result.update(started_round_seconds=t0-started,finished_round_seconds=time.monotonic()-started,
                      next_phase=None,mode=args.mode,real_comparison_started=(case=='REAL'))
        (local/'transport.json').write_text(json.dumps(result,indent=2))
        if case=='V7_DISCONNECT':
            if row['disconnect'] is None:raise RuntimeError('disconnect not actually performed')
            # Wait locally, disconnected. One exact-unit read after its finite lifetime;
            # never systemctl stop/kill/reset-failed and never a second experiment.
            remaining=50-(time.monotonic()-t0)
            if remaining>0:time.sleep(remaining)
            command='systemctl --user show '+UNITS[case]+' --no-pager --property=LoadState,ActiveState,SubState,ControlGroup'
            query=subprocess.run(ssh_argv(config,command),capture_output=True,timeout=7)
            observed={'argv':command,'exit_code':query.returncode,'stdout':query.stdout.decode(),'stderr':query.stderr.decode()}
            (local/'scope_after.json').write_text(json.dumps(observed,indent=2))
            check_terminal_scope(observed,UNITS[case])
        else:
            for name,value in row['receiver'].files.items():(local/name).write_bytes(value['bytes'])
            if case=='REAL' and row['exit_code']==3:
                validate_result(case,row['receiver'],scope);return 3
            if row['exit_code']!=0:raise RuntimeError('SSH/case failure; no next case')
            validate_result(case,row['receiver'],scope)
    if args.mode=='validation' and time.monotonic()-started>600:raise TimeoutError('whole round deadline')
    return 0


if __name__=='__main__':raise SystemExit(main())
