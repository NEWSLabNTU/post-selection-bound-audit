"""H5-specific prepared receipt; C exit/close/commit semantics unchanged."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from h5_contract import Rejected, binding, encoded, load, sha
from h5_worker import MARKER
from native_h5_ledger_adapter import LedgerBackedWriterSession
from runtime_contract import proc_identity, no_writers, tree_snapshot

def reservation_row(client, given, state):
    rows=[r for r in client.status()['reservations'] if r['token']==given['token']]
    if len(rows)!=1 or rows[0]['state']!=state or any(rows[0][k]!=given[k] for k in
           ('token','task_id','output_root','reserved_bytes')):raise Rejected('parent reservation state/binding')
    return rows[0]

def check_prepared(req, result, who, code):
    if code!=0 or result.get('status')!='PREPARED_RUNTIME_HELD' or result.get('worker')!=who:
        raise Rejected('worker failed/not prepared; no runtime close or publication commit')
    if result['input_binding']!=req['input_binding']:raise Rejected('PREPARED input binding')
    prepared=result['prepared'];record=load(prepared['manifest'])
    expected_targets=sum(len(s['target_ids']) for s in req['recording']['scenes'])
    if (prepared['source_code_config']!=req['input_binding'] or record['input_binding']!=req['input_binding']
        or prepared['scenes']!=len(req['recording']['scenes']) or prepared['targets']!=expected_targets
        or record['scenes']!=prepared['scenes'] or record['targets']!=prepared['targets']
        or prepared['checker_status']!='PASS' or prepared['native_readback_status']!='PASS'):
        raise Rejected('complete recording PREPARED/checker/count contract')
    from h5_identity import verify_target
    actual=[]
    for artifact in record['artifacts']:
        side=load(artifact['sidecar']);check=load(artifact['checker'])
        if (check['invoke_mode']!='in_process' or check['checker_source_sha']!=sha(Path(__file__).with_name('corrected_target_gate.py'))
            or check['input_binding']!=req['input_binding'] or check['result']['status']!='PASS'
            or check['native_readback']['status']!='PASS'):raise Rejected('actual checker invocation binding')
        for row in side['targets']:
            verify_target(row)
            if row['h5']!=artifact['h5'] or row['input_binding']!=req['input_binding']:raise Rejected('sidecar/H5 binding')
            actual.append((row['recording_id'],row['actual_anchor_timestamp_us'],row['target_id']))
    wanted=[(s['recording_id'],s['actual_anchor_timestamp_us'],tid) for s in req['recording']['scenes'] for tid in s['target_ids']]
    if sorted(actual)!=sorted(wanted) or len(actual)!=len(set(actual)):raise Rejected('parent full target multiset')
    digest=hashlib.sha256(encoded(sorted(wanted))).hexdigest()
    if record['identity_sha256']!=digest or prepared['identity_sha256']!=digest:raise Rejected('target closure hash')
    boundary=result['process_boundary']
    if boundary.get('policy')=='controlled-sync-font-child-v1':
        if boundary.get('policy_binding')!=req['plan']['sync_font_discovery']:raise Rejected('font policy binding')
        if any(r.get('status')!='SYNCHRONOUS_WAIT_RETURNED' or r.get('returncode')!=0 for r in boundary['child_calls']):
            raise Rejected('synchronous helper exit unconfirmed')
    elif boundary.get('policy')!='no-python-child-or-detach-v1':raise Rejected('worker boundary evidence')
    return prepared

def run_recording(client, req, store):
    """store writes bounded, ledger-accounted parent control outside publication."""
    plan=req['plan'];limits=plan['limits'];runtime=Path(req['runtime']['output_root'])
    env=dict(os.environ)
    env.update({'CUDA_VISIBLE_DEVICES':'','PYTHONDONTWRITEBYTECODE':'1','OMP_NUM_THREADS':'1',
                'MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1'})
    for key,name in (('TMPDIR','tmp'),('TMP','tmp'),('TEMP','tmp'),('XDG_CACHE_HOME','cache'),
                     ('MPLCONFIGDIR','mpl'),('NUMBA_CACHE_DIR','numba')):env[key]=str(runtime/name)
    argv=[plan['python'],'-B','-S',str(Path(__file__).with_name('h5_worker.py'))]
    p=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                       start_new_session=True,env=env)
    try:
        who=proc_identity(p.pid)
        if who['session_id']!=p.pid or who['process_group_id']!=p.pid or who['parent_pid']!=os.getpid():
            raise Rejected('H5 worker not exact independent child session')
        req=dict(req,worker_identity=who)
        store('launch',{'argv':argv,'worker':who,'input_binding':req['input_binding'],'started_unix_ns':time.time_ns()})
        out,err=p.communicate(encoded(req),timeout=limits['worker_timeout_seconds'])
    except BaseException as exc:
        if p.stdin and not p.stdin.closed:p.stdin.close()  # do not start an unsent request
        store('launch_failure',{'type':type(exc).__name__,'error':str(exc)[:2048],'pid':p.pid,
             'observed_returncode':p.poll(),'outcome':'UNKNOWN_UNLESS_WAIT_RETURNED','signal_sent':False,
             'partial_stdout':getattr(exc,'output',b'').decode('utf-8','replace')[:4096] if getattr(exc,'output',None) else None})
        raise  # no terminate/kill/retry/close
    wait={'worker':who,'mechanism':'Popen.communicate_wait_returned','returncode':p.returncode,
          'wait_return_unix_ns':time.time_ns()}
    store('process',{'wait':wait,'stdout_bytes':len(out),'stdout_sha256':hashlib.sha256(out).hexdigest(),
                    'stderr_bytes':len(err),'stderr_sha256':hashlib.sha256(err).hexdigest()})
    store('stdout',out);store('stderr',err)
    if len(out)>limits['parent_log_bytes']+limits['worker_result_bytes'] or len(err)>limits['parent_log_bytes']:
        raise Rejected('parent pipe log bound exceeded; no acceptance')
    rows=[json.loads(line[len(MARKER):]) for line in out.decode('utf-8').splitlines() if line.startswith(MARKER)]
    if len(rows)!=1:raise Rejected('missing/ambiguous H5 PREPARED marker')
    result=rows[0];store('prepared',result)
    prepared=check_prepared(req,result,who,p.returncode)
    pub=req['publish'];run=req['runtime'];roots=[pub['output_root'],run['output_root']]
    fence=no_writers(who,roots,wait)
    if tree_snapshot(pub['output_root'])!=prepared['publish_snapshot']:raise Rejected('publication changed after worker exit')
    reservation_row(client,pub,'ACTIVE');r=reservation_row(client,run,'HELD')
    if r['actual_written_bytes']!=result['runtime_hold']['measured_actual_bytes']:raise Rejected('PREEXIT runtime amount changed')
    closed=client.close_held(token=run['token'],expected_task_id=run['task_id'],expected_output_root=run['output_root'],
                             worker_pid=who['pid'],worker_start_ticks=who['start_ticks'])
    if closed['state']!='CLOSED_RESIDUAL':raise Rejected('runtime close not terminal')
    second=no_writers(who,roots,wait)
    if tree_snapshot(pub['output_root'])!=prepared['publish_snapshot']:raise Rejected('publication changed before commit')
    session=LedgerBackedWriterSession(client,pub['token'],Path(pub['output_root']),
              limits['allocation_quantum'],limits['artifact_margin'])
    committed=session.commit()
    if tree_snapshot(pub['output_root'])!=prepared['publish_snapshot']:raise Rejected('publication changed on commit')
    reservation_row(client,pub,'COMMITTED');reservation_row(client,run,'CLOSED_RESIDUAL')
    accepted={'status':'ACCEPTED_H5_RECORDING','manifest':prepared['manifest'],'input_binding':req['input_binding'],
              'publish_token':pub['token'],'runtime_token':run['token'],'worker':who,'wait':wait,
              'exit_fence':fence,'second_exit_fence':second,'runtime_close':closed,'publication_commit':committed,
              'publish_snapshot':prepared['publish_snapshot'],'scenes':prepared['scenes'],'targets':prepared['targets']}
    store('accepted',accepted)
    return accepted
