"""One compatibility phase, then one finite comparison. Test ledger only."""
import hashlib,json,os,signal,subprocess,sys,time,traceback
from pathlib import Path
PKG=Path(__file__).resolve().parent;ROOT=PKG.parent
sys.path.insert(0,str(PKG/'C'))
from ledger_client import LedgerClient
from runtime_contract import proc_identity,no_writers,tree_snapshot
from native_h5_ledger_adapter import LedgerBackedWriterSession,tree_allocated_bytes

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with Path(p).open('x') as f:json.dump(v,f,indent=2)

def run_phase(phase,client,plan):
    cfg=json.loads((ROOT/'config.json').read_text());limits=plan['per_phase']
    base=ROOT/phase;base.mkdir();pubroot=base/'reports';runroot=base/'runtime'
    tokens={}
    for name,path,amount in [('publish',pubroot,limits['publish_reservation']),('runtime',runroot,limits['runtime_reservation'])]:
        tokens[name]=client.reserve(task_id='cl50-'+phase+'-'+name,stage='autobot_h5',component='isolated_memory_comparison_'+name,
            output_root=str(path),bytes_requested=amount)
        tokens[name]['output_root']=str(path)
    save(base/'tokens.json',tokens)
    env=dict(os.environ)
    for k,n in [('TMPDIR','tmp'),('TMP','tmp'),('TEMP','tmp'),('MPLCONFIGDIR','mpl'),('XDG_CACHE_HOME','cache'),('NUMBA_CACHE_DIR','numba')]:env[k]=str(runroot/n)
    child=subprocess.Popen([sys.executable,'-B',str(PKG/'compare_worker.py')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
        start_new_session=True,env=env,cwd=ROOT)
    who=proc_identity(child.pid);save(base/'launch.json',{'worker':who,'started_ns':time.time_ns()})
    req={'phase':phase,'worker':who,'worker_monotonic_origin':time.monotonic(),'plan_sha256':sha(PKG/'plan.json'),
         'endpoint':cfg['endpoint'],**tokens}
    try:
        out,err=child.communicate(json.dumps(req).encode()+b'\n',timeout=3600 if phase=='comparison' else 600)
    except subprocess.TimeoutExpired:
        save(base/'TIMEOUT.json',{'status':'TIMEOUT_NO_SIGNAL_NO_RETRY','worker':who,'poll':child.poll(),'observed_ns':time.time_ns()})
        raise RuntimeError('TIMEOUT_WRITER_STATUS_REQUIRES_READONLY_CHECK')
    # Controller pipes contain only receipt/safety errors; bounded fixed overhead, no tensor dump.
    if len(out)+len(err)>8*1024**2:raise RuntimeError('control stdout cap exceeded')
    (base/'worker.stdout').write_bytes(out);(base/'worker.stderr').write_bytes(err)
    wait={'worker':who,'mechanism':'Popen.communicate_wait_returned','returncode':child.returncode,'wait_return_unix_ns':time.time_ns()}
    save(base/'wait.json',wait)
    if child.returncode!=0:raise RuntimeError('worker failed; no close, retry, or next phase')
    lines=[l[len('D49_RESULT '):] for l in out.decode().splitlines() if l.startswith('D49_RESULT ')]
    if len(lines)!=1:raise RuntimeError('unique worker receipt missing')
    receipt=json.loads(lines[0]);assert receipt['status']=='PREPARED_RUNTIME_HELD' and receipt['worker']==who
    boundary=receipt['process_boundary']
    assert boundary['policy']=='comparison-sync-child-v2'
    assert boundary['font_policy_binding']==plan['font_policy'] and boundary['platform_policy_binding']==plan['platform_policy']
    assert all(c['status']=='SYNCHRONOUS_WAIT_RETURNED' and c['returncode']==0 for c in boundary['child_calls'])
    assert all(r.get('probe') is True for r in boundary['rejected_calls'])
    probe_rejections=sum(1 for r in boundary['rejected_calls'] if r.get('probe') is True)
    if phase=='compatibility':
        probes=json.loads((pubroot/'checks.json').read_text())['child_policy_probes']
        assert probe_rejections==4 and [(p['name'],p['passed']) for p in probes]==[('P1',True),('P2',True),('P3',True),('P4',True)]
    else:
        assert probe_rejections==0
    fence=no_writers(who,[str(pubroot),str(runroot)],wait)
    before=tree_snapshot(pubroot);assert before==receipt['publish_snapshot']
    status={r['token']:r for r in client.status()['reservations']}
    assert status[tokens['runtime']['token']]['state']=='HELD'
    assert status[tokens['runtime']['token']]['actual_written_bytes']==receipt['runtime_hold']['measured_actual_bytes']
    # Exactly the validated runtime close sequence, never a production token.
    close=client.close_held(token=tokens['runtime']['token'],expected_task_id=tokens['runtime']['task_id'],
        expected_output_root=str(runroot),worker_pid=who['pid'],worker_start_ticks=who['start_ticks'])
    assert close['state']=='CLOSED_RESIDUAL'
    fence2=no_writers(who,[str(pubroot),str(runroot)],wait)
    assert tree_snapshot(pubroot)==before
    committed=LedgerBackedWriterSession(client,tokens['publish']['token'],pubroot).commit()
    assert tree_snapshot(pubroot)==before
    final={'status':'PHASE_TERMINAL','worker_result':receipt['result'],'runtime_hold':receipt['runtime_hold'],
        'runtime_close':close,'publish_commit':committed,'fences':[fence,fence2],'wait':wait,
        'published_snapshot':before,'all_phase_tokens_terminal':True}
    save(base/'PHASE_RESULT.json',final)
    return final

def main():
    plan=json.loads((PKG/'plan.json').read_text());cfg=json.loads((ROOT/'config.json').read_text())
    assert cfg['project_root']==str(ROOT) and cfg['endpoint']['path']==str(ROOT/'s')
    for name,h in json.loads((PKG/'FILES.json').read_text()).items():assert sha(PKG/name)==h
    client=LedgerClient(cfg['endpoint']);result={};live=False
    try:
        compat=run_phase('compatibility',client,plan)
        assert compat['worker_result']['status']=='COMPATIBILITY_PASS'
        save(ROOT/'COMPATIBILITY_PASS.json',compat)
        comparison=run_phase('comparison',client,plan)
        result={'status':comparison['worker_result']['status'],'compatibility':'PASS','comparison':comparison,'production_mutations':False}
    except BaseException as exc:
        result={'status':'STOPPED','error':str(exc),'traceback':traceback.format_exc(),'retry':False,'production_mutations':False}
        live='TIMEOUT_WRITER' in str(exc)
    result['ledger_final']=client.status();result['finished_ns']=time.time_ns()
    result['test_root_allocated_bytes']=tree_allocated_bytes(ROOT)
    save(ROOT/'FINAL.json',result)
    if not live:
        # Immutable identity only; reparenting after the deploy parent exits is expected.
        stop={'status':None,'signal_sent':False,'time_ns':time.time_ns()}
        try:
            service=json.loads((ROOT/'service.json').read_text());stop['expected']=service
            keys=('pid','start_ticks','session_id','process_group_id')
            try:actual=proc_identity(service['pid'])
            except FileNotFoundError:actual=None
            stop['observed']=actual
            if actual is None:stop['status']='SERVICE_ALREADY_ABSENT'
            elif any(actual[k]!=service[k] for k in keys):
                stop['status']='IDENTITY_MISMATCH_NO_SIGNAL';stop['mismatched']=[k for k in keys if actual[k]!=service[k]]
            else:
                stop['current_parent_pid']=actual['parent_pid']
                os.kill(service['pid'],signal.SIGTERM)  # only exact new test-owned scheduler; never production/writer.
                stop.update(signal_sent=True,signal='SIGTERM',signal_ns=time.time_ns());exited=False;deadline=time.monotonic()+10
                while time.monotonic()<deadline:
                    try:now=proc_identity(service['pid'])
                    except FileNotFoundError:now=None
                    if now is None or now['start_ticks']!=service['start_ticks']:exited=True;break
                    time.sleep(.25)
                stop.update(status='SIGTERM_SENT',exited_within_10s=exited,observed_ns=time.time_ns())
        except BaseException as exc:
            stop.update(error=str(exc),traceback=traceback.format_exc())
        try:save(ROOT/'SERVICE_STOP.json',stop)
        except BaseException:traceback.print_exc()
    return 0 if result['status'] in ('EXACT_MATCH_ALL','DIFFERENCES_BRANCH_3') else 1
if __name__=='__main__':raise SystemExit(main())
