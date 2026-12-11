"""Native Windows production truth branch; real SSH, external entry substitution."""
from pathlib import Path
import base64,copy,hashlib,json,os,shlex,subprocess,sys,time,traceback
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
ROOT=B/'p2c540_02';TASK=ROOT/'task';CODE=TASK/'amendment04'
FORMAL=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
LOG=ROOT/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
INFO=json.loads((R/'p2_r1_build_metadata.json').read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        if os.path.normcase(os.fsdecode(args[0]))==os.path.normcase(os.devnull):return
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise AssertionError('HDF5 forbidden')
        if p.resolve()==FORMAL.resolve() and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise AssertionError('formal journal write forbidden')
sys.addaudithook(guard)
sys.path.insert(0,str(CODE));import cl286_controller as CT
if len(sys.argv)>1 and sys.argv[1]=='hold-lock':
    with CT.exclusive_writer(Path(sys.argv[2])):
        save(Path(sys.argv[3]),dict(pid=os.getpid(),at=time.time(),locked=True))
        time.sleep(4)
    raise SystemExit(0)
before=sha(FORMAL);save(R/'p2_r1_native.before.json',dict(script_sha256=sha(Path(__file__)),formal_sha256=before,at=time.time()))
calls=[];snapshots=[];error=None;rc=None
original_call=CT.ShortConnections.call
def real_call(self,argv,label):
    argv=list(argv)
    if label in ('launch','poll','reconcile','ack'):
        command=shlex.split(argv[-1]);assert command[2]==self.package+'/cl286_truth.py'
        command[2]=INFO['root']+'/p2_remote_entry.py'
        command=['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1']+command
        argv[-1]=shlex.join(command)
    calls.append(dict(label=label,at=time.time(),argv=argv))
    return original_call(self,argv,label)
CT.ShortConnections.call=real_call
original_ack=CT.acknowledge_snapshot
def observed_ack(snapshot,*a,**k):
    snapshots.append(copy.deepcopy(snapshot));i=len(snapshots)
    save(R/('p2_r1_snapshot_%04d.json'%i),snapshot)
    result=original_ack(snapshot,*a,**k)
    if LOG.exists() and CT.last_number(LOG.read_bytes())==47 and not (R/'p2_r1_log_through47.bin').exists():
        with (R/'p2_r1_log_through47.bin').open('xb') as f:f.write(LOG.read_bytes())
    return result
CT.acknowledge_snapshot=observed_ack
try:
    assert before==sha(LOG),'formal source/copy differs'
    assert CT.last_number(LOG.read_bytes())==46
    rc=CT.main(['--freeze-sha',INFO['freeze_sha256'],'--bindings-sha',INFO['bindings_sha256'],'--remote-bindings',INFO['bindings_path']])
    assert rc==0,rc
    assert CT.last_number(LOG.read_bytes())==61
    publication=json.loads((TASK/'truth_run_01/publication.json').read_bytes());assert publication['appended'] is True
    body=(TASK/'REPORT_CL286.md').read_bytes();assert body.count(b'<!-- CL286 amendment04 report ')==1
    final=json.loads((TASK/'truth_run_01/remote_final_status.json').read_bytes())
    assert final['terminal']['status']=='completed' and len(final['receipts'])==15
    nums=[item['ack']['acknowledgement']['number'] for item in final['receipts']];assert nums==list(range(47,62)),nums
    assert all(item['receipt']['payload']['opens']==item['receipt']['payload']['closes']==1 and item['receipt']['payload']['status']=='completed' for item in final['receipts'])
    conn=CT.ShortConnections(CT.desktop_environment(json.loads((CODE/'config.json').read_bytes())),json.loads((CODE/'config.json').read_bytes())['launch']['python'],INFO['root']+'/amendment04',(INFO['root']+'/CODE_FREEZE_CL286_AMENDMENT_04.md',INFO['freeze_sha256'],INFO['bindings_path'],INFO['bindings_sha256']),ROOT/'negative_connections',json.loads((CODE/'config.json').read_bytes())['transport'])
    identity={k:final[k] for k in ('run_id','freeze_sha256','bindings_sha256','mode')}
    one=copy.deepcopy(final);one['receipts']=one['receipts'][:1]
    neg1=ROOT/'negative1';neg1.mkdir();log1=neg1/'log.md'
    with log1.open('xb') as f:f.write((R/'p2_r1_log_through47.bin').read_bytes()+b'\nCL540 foreign bytes\n')
    first_calls=len(calls);caught=None
    try:original_ack(one,conn,identity,log1,before,TASK/'truth_run_01/desktop.json',neg1)
    except ValueError as e:caught=str(e)
    assert caught=='same receipt key has different authoritative content',caught
    assert len(calls)==first_calls
    neg2=ROOT/'negative2';neg2.mkdir();log2=neg2/'log.md'
    with log2.open('xb') as f:f.write(FORMAL.read_bytes())
    one2=copy.deepcopy(one);one2['receipts'][0]['ack']=None
    ready=neg2/'locked.json'
    with (neg2/'lock.stdout.txt').open('xb') as out,(neg2/'lock.stderr.txt').open('xb') as err:
        child=subprocess.Popen([sys.executable,'-B',str(Path(__file__)), 'hold-lock',str(log2),str(ready)],stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
        deadline=time.monotonic()+15
        while not ready.exists() and child.poll() is None and time.monotonic()<deadline:time.sleep(.05)
        assert ready.exists(),'lock holder did not become ready'
        start=time.monotonic();caught2=None;first_calls2=len(calls)
        try:original_ack(one2,conn,identity,log2,before,TASK/'truth_run_01/desktop.json',neg2)
        except OSError as e:caught2=dict(type=type(e).__name__,winerror=e.winerror,message=str(e))
        elapsed=time.monotonic()-start
        lockrc=child.wait(timeout=10)
    assert caught2 is not None and caught2['winerror']==32,caught2
    assert len(calls)==first_calls2 and lockrc==0
    assert log2.read_bytes()==FORMAL.read_bytes()
    save(R/'P2_R1_RESULT.json',dict(passed=True,native_windows=os.name=='nt',controller_rc=rc,roles=15,numbers=nums,polls_verified=len(snapshots),negative_foreign=dict(error=caught,ack_rpcs=0),negative_lock=dict(error=caught2,wait_seconds=elapsed,holder_seconds=4,ack_rpcs=0),publication=publication,production_source_unchanged=True,formal_log_sha256=before))
except BaseException as e:
    error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
finally:
    after=sha(FORMAL);save(R/'p2_r1_native.after.json',dict(script_sha256=sha(Path(__file__)),formal_sha256=after,formal_unchanged=before==after,at=time.time(),rc=rc,error=error))
    save(R/'p2_r1_native_calls.json',calls)
    assert before==after
