"""One recording, stdin barrier, no publication commit/close operations."""
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from h5_contract import Rejected, binding, bound, dependency_boundary, encoded, load, sha, verify_files
from h5_bounded import Quota, WorkerLedger
from ledger_client import LedgerClient
from native_h5_ledger_adapter import LedgerBackedWriterSession
from runtime_contract import RuntimeGuard, proc_identity, install_no_detach_boundary, tree_snapshot

MARKER='H5_WORKER_RESULT='

class LimitedText:
    """Bound Python SDK logs, not a native syscall/FD sandbox."""
    def __init__(self, stream, cap): self.stream,self.cap,self.count=stream,cap,0
    def write(self, text):
        n=len(text.encode('utf-8'))
        if self.count+n>self.cap: raise Rejected('worker Python log capacity exhausted')
        self.count+=n; return self.stream.write(text)
    def flush(self): self.stream.flush()
    def __getattr__(self,n): return getattr(self.stream,n)

def run(req):
    root=Path(__file__).parent
    verify_files(root,req['input_binding']['manifest_sha256'])
    plan=load(req['plan_binding']);registry=load(plan['registry'])
    if plan!=req['plan'] or registry['recordings'][req['recording_index']]!=req['recording']:
        raise Rejected('worker plan/registry request mismatch')
    if load(plan['native_bindings'])!=req['native']: raise Rejected('native bindings differ')
    dependency_boundary()  # currently blocks before any RPC: documented exact incompatibility
    me=proc_identity(os.getpid())
    if me!=req['worker_identity']: raise Rejected('worker identity mismatch')
    raw=load(plan['scheduler_config'])
    if raw['endpoint']!=req['endpoint']: raise Rejected('worker endpoint config binding')
    client=WorkerLedger(LedgerClient(req['endpoint']),[req['publish']['token'],req['runtime']['token']])
    for item in (req['publish'],req['runtime']):
        rows=[r for r in client.status()['reservations'] if r['token']==item['token']]
        if len(rows)!=1 or rows[0]['state']!='ACTIVE' or any(rows[0][k]!=item[k] for k in
                   ('token','task_id','output_root','reserved_bytes')): raise Rejected('worker reservation state/binding')
    guard=RuntimeGuard(client,req['runtime'],req['runtime']['output_root'],req['publish']['output_root'])
    publication=Path(req['publish']['output_root']); runtime=guard.task_root
    pub_session=LedgerBackedWriterSession(client,req['publish']['token'],publication,
                plan['limits']['allocation_quantum'],plan['limits']['artifact_margin'])
    limits=plan['limits']; before=time.time_ns(); boundary=None
    try:
        guard.authorize_remaining();pub_session.before_chunk(0)
        sys.addaudithook(guard.audit)
        boundary=install_no_detach_boundary(plan['sync_font_discovery'],guard)
        # These directories are siblings, never inside the committed H5 tree.
        runtime.mkdir(exist_ok=False);publication.mkdir(exist_ok=False)
        for name in ('tmp','cache','mpl','numba'):(runtime/name).mkdir()
        for key,name in (('TMPDIR','tmp'),('TMP','tmp'),('TEMP','tmp'),('XDG_CACHE_HOME','cache'),
                         ('MPLCONFIGDIR','mpl'),('NUMBA_CACHE_DIR','numba')):os.environ[key]=str(runtime/name)
        tempfile.tempdir=None
        caps={}
        for i in range(len(req['recording']['scenes'])):
            caps.update({('%d.h5'%i):limits['h5_bytes'],('%d.identity.json'%i):limits['identity_bytes'],
                         ('%d.checker.json'%i):limits['checker_bytes']})
        caps['recording.json']=limits['record_manifest_bytes']
        quota=Quota(publication,caps,limits['publication_bytes'],req['publish']['reserved_bytes'],pub_session)
        from h5_native import build_recording
        prepared=build_recording(req,guard,quota)
        quota.check()
        # Native H5 fileobjs and all JSON files were flushed, fsynced and closed.
        # fsync publication directory before snapshot; no publication write follows.
        fd=os.open(publication,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
        prepared['publish_snapshot']=tree_snapshot(publication)
        hold=guard.hold_actual()  # actual PREEXIT amount; never substitute high water
        return {'status':'PREPARED_RUNTIME_HELD','worker':me,'prepared':prepared,
                'runtime_hold':hold,'process_boundary':boundary,'input_binding':req['input_binding'],
                'timing':{'started_unix_ns':before,'prepared_unix_ns':time.time_ns()}}
    except BaseException as exc:
        failure={'status':'FAILED_PRESERVE_NO_RETRY','error_type':type(exc).__name__,
                 'error':str(exc)[:2048],'errno':getattr(exc,'errno',None),
                 'traceback':traceback.format_exc()[-16384:],'worker':me,'process_boundary':boundary}
        try:failure['publication_hold']=pub_session.hold('H5 worker failure; no automatic close/retry')
        except BaseException as e:failure['publication_hold_error']=str(e)[:2048]
        if not guard.held:
            try:failure['runtime_hold']=guard.hold_actual()
            except BaseException as e:failure['runtime_hold_error']=str(e)[:2048]
        exc.h5_failure=failure;raise

def main():
    original_out=sys.stdout;original_err=sys.stderr
    req=None
    try:
        req=json.load(sys.stdin)  # parent sends only after exact identity acquired
        limit=req['plan']['limits']['parent_log_bytes']
        sys.stdout=LimitedText(original_out,limit);sys.stderr=LimitedText(original_err,limit)
        result=run(req);code=0
    except BaseException as exc:
        result=getattr(exc,'h5_failure',{'status':'FAILED_BEFORE_PREPARED','error_type':type(exc).__name__,
                    'error':str(exc)[:2048],'traceback':traceback.format_exc()[-16384:]});code=1
    finally:sys.stdout=original_out;sys.stderr=original_err
    data=encoded(result)
    result_cap=req['plan']['limits']['worker_result_bytes'] if req is not None else 32768
    if len(data)>result_cap:
        data=encoded({'status':'FAILED_RESULT_CAP','original_result_bytes':len(data)});code=1
    original_out.write(MARKER+data.decode('ascii'));original_out.flush()
    return code

if __name__=='__main__': raise SystemExit(main())
