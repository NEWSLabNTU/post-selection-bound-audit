"""Withhold C1 once, then actual controller --continue against the same run ID."""
from pathlib import Path
import copy,hashlib,json,os,shlex,sys,time,traceback
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;ROOT=B/'p3c540_01';TASK=ROOT/'task';CODE=TASK/'amendment04'
FORMAL=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';LOG=ROOT/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
INFO=json.loads((R/'p3_build_metadata.json').read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        if os.path.normcase(os.fsdecode(args[0]))==os.path.normcase(os.devnull):return
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise AssertionError('HDF5 forbidden')
        if p.resolve()==FORMAL.resolve() and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise AssertionError('formal write forbidden')
sys.addaudithook(guard);sys.path.insert(0,str(CODE));import cl286_controller as CT
before=sha(FORMAL);scripts={str(Path(__file__)):sha(Path(__file__))};save('p3_native.before.json',dict(scripts=scripts,formal_sha256=before,at=time.time()))
calls=[];error=None;original_call=CT.ShortConnections.call
def real_call(self,argv,label):
    argv=list(argv)
    if label in ('launch','poll','reconcile','ack'):
        command=shlex.split(argv[-1]);assert command[2]==self.package+'/cl286_truth.py';command[2]=INFO['root']+'/p3_remote_entry.py'
        argv[-1]=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1']+command)
    calls.append(dict(label=label,at=time.time(),argv=argv));return original_call(self,argv,label)
CT.ShortConnections.call=real_call
original_ack=CT.acknowledge_snapshot
def withhold(snapshot,*a,**k):
    altered=copy.deepcopy(snapshot);altered['receipts']=[r for r in altered['receipts'] if r['receipt']['sequence']<5]
    return original_ack(altered,*a,**k)
args=['--freeze-sha',INFO['freeze_sha256'],'--bindings-sha',INFO['bindings_sha256'],'--remote-bindings',INFO['bindings_path']]
try:
    assert os.name=='nt' and sha(LOG)==before and CT.last_number(LOG.read_bytes())==46
    CT.acknowledge_snapshot=withhold
    first=CT.main(args);assert first==1,first
    status=json.loads((TASK/'truth_run_01/remote_final_status.json').read_bytes())
    assert status['terminal']['status']=='ack_timeout' and len(status['receipts'])==5,status
    assert [r['receipt']['role'] for r in status['receipts']]==['A1','A2','A3','B1','C1']
    assert all(r['receipt']['payload']['opens']==1 and r['receipt']['payload']['status']=='completed' for r in status['receipts'])
    assert status['receipts'][4]['ack'] is None
    save('P3_TIMEOUT.json',status)
    CT.acknowledge_snapshot=original_ack
    second=CT.main(args+['--continue','truth_run_01']);assert second==0,second
    sessions=sorted((TASK/'truth_run_01/controller_sessions').iterdir());assert len(sessions)==1
    final=json.loads((sessions[0]/'remote_final_status.json').read_bytes())
    assert final['terminal']['status']=='completed' and len(final['receipts'])==15
    assert [r['receipt']['payload'] for r in final['receipts'][:5]]==[r['receipt']['payload'] for r in status['receipts']]
    assert CT.last_number(LOG.read_bytes())==61
    assert [r['ack']['acknowledgement']['number'] for r in final['receipts']]==list(range(47,62))
    save('P3_RESULT.json',dict(passed=True,first_controller_rc=first,continue_rc=second,run_id='truth_run_01',first_generation=1,final_generation=final['launch']['generation'],first_five_payloads_unchanged=True,first_five_opens=[r['receipt']['payload']['opens'] for r in final['receipts'][:5]],formal_sha256=before))
except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
finally:
    after=sha(FORMAL);save('p3_native.after.json',dict(scripts={str(Path(__file__)):sha(Path(__file__))},formal_sha256=after,formal_unchanged=before==after,error=error,at=time.time()));save('p3_native_calls.json',calls);assert before==after
