"""DRAFT native Windows driver. No launch until a separate exact approval is supplied."""
from pathlib import Path
from p14_retry import run_retry
from p14_prepare_client import run_detached
import argparse,base64,copy,hashlib,io,json,os,shlex,shutil,subprocess,sys,tarfile,time,traceback
C=Path(__file__).resolve().parent;B=C.parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=True,indent=2)
def gate(path,starting=False):
    import datetime
    a=load(path);payload=C/'n_payload';plan=load(payload/'PLAN.json')
    assert plan['cases']==['N'] and a['training_watch']==load(payload/'production_config.json')['training_watch']
    assert len(a.get('launch_ruling_sha256',''))==64 and all(c in '0123456789abcdef' for c in a['launch_ruling_sha256'])
    assert os.name=='nt' and a.get('approved') is True and a.get('cl308_window_released') is True
    assert a['payload_manifest_sha256']==sha(payload/'PAYLOAD_MANIFEST.json') and a['uploader_sha256']==sha(C/'p14_upload_n.py')
    assert a['driver_sha256']==sha(Path(__file__))
    assert a['lock_holder_sha256']==sha(C/'p14_lock_holder.py')
    for name in ('p14_retry.py','p14_prepare_client.py'):assert sha(C/name)==a['local_helpers'][name]
    for rel,value in load(payload/'PAYLOAD_MANIFEST.json').items():assert sha(payload/rel)==value,rel
    if starting:
        now=datetime.datetime.now(datetime.timezone.utc);assert datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc'])
    if (C/'STOP_AFTER_CURRENT').exists():raise RuntimeError('STOP_AFTER_CURRENT set')
    assert shutil.disk_usage(B).free>=80000000000
    return a,plan
def ssh_argv(plan):return [plan['desktop_ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',plan['target']]
def remote_command(plan,a,path,args=()):
    return shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+plan['remote_root'],'CL286_P14_APPROVAL_SHA='+a,plan['server_python'],'-B',path]+list(args))
def run_saved(argv,label,records,input_bytes=None):
    records.mkdir(parents=True,exist_ok=True);save(records/(label+'.before.json'),dict(argv=argv,at=time.time(),driver_sha256=sha(__file__)))
    with (records/(label+'.stdout.txt')).open('xb') as out,(records/(label+'.stderr.txt')).open('xb') as err:
        p=subprocess.run(argv,input=input_bytes,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    save(records/(label+'.after.json'),dict(rc=p.returncode,at=time.time(),driver_sha256=sha(__file__)))
    if p.returncode:raise RuntimeError(label+' rc='+str(p.returncode)+'; stop, no retry')
    return (records/(label+'.stdout.txt')).read_text(encoding='utf-8')
def resilient(argv,label,records):
    cfg=load(C/'n_payload/production_config.json');return run_retry(argv,label,records,cfg['transport']['reconnect_seconds'],10)

def parsed(text,prefix):
    rows=[json.loads(x[len(prefix):]) for x in text.splitlines() if x.startswith(prefix)];assert len(rows)==1;return rows[0]
def local_case(info,plan,approval):
    root=Path(plan['local_roots'][info['case']]);assert not root.exists();root.mkdir();task=root/'task';task.mkdir()
    data=base64.b64decode(info['archive_base64']);assert hashlib.sha256(data).hexdigest()==info['archive_sha256']
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tar:
        assert {m.name for m in tar.getmembers()}==set(info['members'])
        for m in tar.getmembers():
            dest=task/m.name;assert m.isfile() and dest.resolve().is_relative_to(task.resolve());raw=tar.extractfile(m).read();assert hashlib.sha256(raw).hexdigest()==info['members'][m.name]
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:f.write(raw)
    formal=Path(plan['formal_log']);assert sha(formal)==approval['formal_log_sha256'];log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write(formal.read_bytes())
    save(root/'PREPARED.json',info)
    return root
def case_main(name,approval_path):
    a,plan=gate(approval_path,starting=True);root=Path(plan['local_roots'][name]);task=root/'task';code=task/'amendment04';rec=root/'records';rec.mkdir()
    info=load(root/'PREPARED.json');formal=Path(plan['formal_log']);log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';before=sha(formal)
    def guard(event,args):
        if event=='open' and args and isinstance(args[0],(str,bytes)):
            if os.path.normcase(os.fsdecode(args[0]))==os.path.normcase(os.devnull):return
            p=Path(os.fsdecode(args[0]))
            if p.suffix.lower() in ('.h5','.hdf5'):raise AssertionError('HDF5 forbidden')
            if p.resolve()==formal.resolve() and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise AssertionError('formal log write forbidden')
    sys.addaudithook(guard);sys.path.insert(0,str(code));import cl286_controller as CT
    calls=[];snapshots=[];original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot;cfg=load(code/'config.json')
    def call(self,argv,label):
        argv=list(argv)
        if label in ('launch','poll','reconcile','ack'):
            command=shlex.split(argv[-1]);assert command[2]==self.package+'/cl286_truth.py';command[2]=info['root']+'/p14_entry.py'
            argv[-1]=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+plan['remote_root'],'CL286_P14_APPROVAL_SHA='+sha(approval_path)]+command)
        calls.append(dict(label=label,argv=argv,at=time.time()));return original(self,argv,label)
    CT.ShortConnections.call=call
    withholding=name=='N'
    def observed(snapshot,*args,**kwargs):
        snapshots.append(copy.deepcopy(snapshot));save(rec/('snapshot_%04d.json'%len(snapshots)),snapshot)
        value=copy.deepcopy(snapshot)
        if withholding:value['receipts']=[r for r in value['receipts'] if r['receipt']['sequence']<5]
        result=ack(value,*args,**kwargs)
        if log.exists() and CT.last_number(log.read_bytes())==47 and not (rec/'through47.bin').exists():
            with (rec/'through47.bin').open('xb') as f:f.write(log.read_bytes())
        return result
    CT.acknowledge_snapshot=observed
    args=['--freeze-sha',info['freeze_sha256'],'--bindings-sha',info['bindings_sha256'],'--remote-bindings',info['bindings_path']];error=None
    save(rec/'native.before.json',dict(formal_sha256=before,script_sha256=sha(__file__)))
    try:
        assert before==a['formal_log_sha256']==sha(log) and CT.last_number(log.read_bytes())==a['formal_last_number']==46
        first=CT.main(args)
        if name=='N':
            assert first==1;initial=load(task/'truth_run_01/remote_final_status.json');save(rec/'TIMEOUT.json',initial)
            assert initial['terminal']['status']=='ack_timeout' and [r['receipt']['role'] for r in initial['receipts']]==['A1','A2','A3','B1','C1'] and initial['receipts'][-1]['ack'] is None
            capture=ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/p14_capture.py')]
            raw_before=parsed(resilient(capture,'raw_before_continue',rec),'P14_RAW_IDENTITY ')
            withholding=False;second=CT.main(args+['--continue','truth_run_01']);assert second==0
            sessions=list((task/'truth_run_01/controller_sessions').iterdir());assert len(sessions)==1;final=load(sessions[0]/'remote_final_status.json')
            assert final['run_id']==initial['run_id'] and final['launch']['generation']==2
            assert [r['receipt']['payload'] for r in final['receipts'][:5]]==[r['receipt']['payload'] for r in initial['receipts']]
            raw_after=parsed(resilient(capture,'raw_after_continue',rec),'P14_RAW_IDENTITY ');assert raw_before==raw_after
        else:
            assert first==0;final=load(task/'truth_run_01/remote_final_status.json')
        assert final['terminal']['status']=='completed' and len(final['receipts'])==15
        assert CT.last_number(log.read_bytes())==61 and [r['ack']['acknowledgement']['number'] for r in final['receipts']]==list(range(47,62))
        assert load(sessions[0]/'publication.json')['appended'] is True
        assert (task/'REPORT_CL286.md').read_bytes().count(b'<!-- CL286 amendment04 report ')==1
        if name=='N':
            conn=CT.ShortConnections(CT.desktop_environment(cfg),cfg['launch']['python'],info['root']+'/amendment04',(info['root']+'/CODE_FREEZE_CL286_AMENDMENT_04.md',info['freeze_sha256'],info['bindings_path'],info['bindings_sha256']),root/'negative_connections',cfg['transport'])
            identity={k:final[k] for k in ('run_id','freeze_sha256','bindings_sha256','mode')};one=copy.deepcopy(final);one['receipts']=one['receipts'][:1]
            neg1=root/'negative1';neg1.mkdir();log1=neg1/'log.md'
            with log1.open('xb') as f:f.write((rec/'through47.bin').read_bytes()+b'\nP14 foreign bytes\n')
            initial_calls=len(calls);caught=None
            try:ack(one,conn,identity,log1,before,task/'truth_run_01/desktop.json',neg1)
            except ValueError as e:caught=str(e)
            assert caught=='same receipt key has different authoritative content' and len(calls)==initial_calls
            neg2=root/'negative2';neg2.mkdir();log2=neg2/'log.md';ready=neg2/'locked.json'
            with log2.open('xb') as f:f.write(formal.read_bytes())
            one['receipts'][0]['ack']=None
            with (neg2/'lock.stdout.txt').open('xb') as out,(neg2/'lock.stderr.txt').open('xb') as err:
                child=subprocess.Popen([sys.executable,'-B',str(C/'p14_lock_holder.py'),str(root),str(log2),str(ready)],stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
                deadline=time.monotonic()+15
                while not ready.exists() and child.poll() is None and time.monotonic()<deadline:time.sleep(.05)
                assert ready.exists();initial_calls=len(calls);lock_error=None;start=time.monotonic()
                try:ack(one,conn,identity,log2,before,task/'truth_run_01/desktop.json',neg2)
                except OSError as e:lock_error=dict(winerror=e.winerror,message=str(e))
                elapsed=time.monotonic()-start;lockrc=child.wait(timeout=10)
            assert lock_error and lock_error['winerror']==32 and len(calls)==initial_calls and lockrc==0 and log2.read_bytes()==formal.read_bytes()
            save(rec/'NEGATIVE_RESULT.json',dict(foreign_error=caught,lock_error=lock_error,wait_seconds=elapsed,holder_seconds=4,ack_rpcs=0))
        result=parsed(resilient(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/p14_compare.py')],'compare',rec),'P14_COMPARISON ')
        assert result['passed'];save(rec/'NATIVE_RESULT.json',dict(passed=True,case=name,result=result,formal_unchanged=sha(formal)==before))
    except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
    finally:
        save(rec/'native.after.json',dict(formal_sha256=sha(formal),error=error,script_sha256=sha(__file__)));save(rec/'native_calls.json',calls);assert sha(formal)==before
def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--case',choices=('N',));args=p.parse_args();a,plan=gate(args.approval,starting=True)
    if args.case:return case_main(args.case,args.approval)
    rec=C/'n_future_records';assert not rec.exists();rec.mkdir()
    # First SSH command is the required status query; no upload/launch precedes it.
    run_saved(ssh_argv(plan)+['nvidia-smi'],'00_nvidia_smi',rec)
    gate(args.approval,starting=True)
    upload_command=remote_command(plan,sha(args.approval),'-',[base64.b64encode(Path(args.approval).read_bytes()).decode()])
    run_saved(ssh_argv(plan)+[upload_command],'01_upload',rec,(C/'p14_upload_n.py').read_bytes())
    gate(args.approval,starting=True)
    def command(*parts):return ssh_argv(plan)+[remote_command(plan,sha(args.approval),plan['remote_root']+'/p14_prepare_control.py',parts)]
    transport=load(C/'n_payload/production_config.json')['transport']
    infos=run_detached(command,'N','N',rec/'02_prepare',transport['reconnect_seconds'],10,transport['poll_seconds']);assert [i['case'] for i in infos]==['N']
    for info in infos:
        gate(args.approval,starting=True);local_case(info,plan,a)
        run_saved([sys.executable,'-B',str(Path(__file__)),'--approval',str(Path(args.approval).resolve()),'--case',info['case']],info['case'],rec)
    save(rec/'P14_ALL_RESULT.json',dict(passed=True,cases=['N'],production_release=False,formal_truth=False))
if __name__=='__main__':main()
