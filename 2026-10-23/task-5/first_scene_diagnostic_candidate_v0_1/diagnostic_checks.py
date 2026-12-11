"""Local NumPy/read-only observer/report checks; no SDK/Linux experiment/SSH."""
import ast
import copy
import hashlib
import json
import locale
import os
from pathlib import Path
import sys
import time
import types
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'comparison'))
import numpy as np
import compare_worker as w
from exact_inputs import compare
from observer_fixture import FixtureBase
import linux_kernel as kernel
import protocol
import remote
import validation_entry as entry
from contract import UNITS

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,x):p.write_text(json.dumps(w.report_value(x),ensure_ascii=True,indent=2,allow_nan=False)+'\n',encoding='ascii')
def wire_receive(raw):
    r=protocol.Receiver()
    for i in range(0,len(raw),4093):r.feed(raw[i:i+4093])
    r.finish();return r

class Ready:
    def __enter__(self):return self
    def __exit__(self,*args):return False
    def register(self,*args):pass
    def select(self,*args):return [True]

def emitted(files,observation,**kw):
    """Actual emitter; only fd readiness/write destination is a memory substitute."""
    out=bytearray()
    def write(fd,raw):
        assert fd==1;out.extend(raw);return len(raw)
    with patch.object(kernel.os,'set_blocking',create=True),patch.object(kernel.os,'write',write), \
         patch.object(kernel.selectors,'DefaultSelector',Ready):
        kernel.emit_reports(files,observation,**kw)
    return bytes(out)

def observer_checks(out):
    h=np.zeros((22,21,10),dtype='<f4');h[:,:,0]=np.arange(22)[:,None];h[:,:,-1]=1;h[10,:,-1]=0
    ids=['id'+str(i) for i in range(22)];summary=ids[:];summary[0],summary[1]=summary[1],summary[0]
    scene={'tracks':dict.fromkeys(ids),'metadata':{'object_summary':dict.fromkeys(summary)},'history':h}
    original=copy.deepcopy(scene);base=FixtureBase()
    plain=base.process(base.preprocess(scene))
    obs=w.NativeObserver(FixtureBase,ROOT/'observer_fixture.py',sha(ROOT/'observer_fixture.py'))
    before=sys.gettrace()
    with obs:watched=base.process(base.preprocess(scene))
    assert sys.gettrace() is before and not compare(plain,watched) and not compare(original,scene)
    report=obs.report();put(out/'observer_actual.json',report)
    expected_filtered=list(range(10))+list(range(11,22))
    assert report['filtered_to_original_index']==expected_filtered
    assert report['actual_topk_idxs']==[list(range(21))]*7
    assert report['filter_position_identity'][0]['same_id'] is False
    assert report['process_target_mapping_matches'] is True
    row=report['targets']['id0']['slot_to_id']
    assert row[10]['object_id']=='id11' and row[18]['object_id']=='id19'
    assert row[21:]==[{'slot':i,'padding':True,'object_id':None,'filtered_index':None,'track_index':None} for i in range(21,32)]
    assert all(v['actual_center_matches_selected_history_last'] for v in report['selected_targets'])
    error_observer=w.NativeObserver(FixtureBase,ROOT/'observer_fixture.py',sha(ROOT/'observer_fixture.py'))
    broken=copy.deepcopy(scene);broken['metadata']['object_summary'][42]=None
    try:
        with error_observer:base.preprocess(broken)
    except RuntimeError as exc: failure=str(exc)
    else:raise AssertionError('invalid observer identity not rejected')
    assert sys.gettrace() is before
    try:
        with w.NativeObserver(FixtureBase,ROOT/'observer_fixture.py',sha(ROOT/'observer_fixture.py')):
            raise ValueError('synthetic native exception')
    except ValueError:pass
    else:raise AssertionError('native exception lost')
    assert sys.gettrace() is before
    history=w.history_by_id(obs,obs,compare)
    assert all(v['exact_equal'] for v in history['rows'])
    put(out/'history_identity_actual.json',history)
    return {'case':'actual_observer_on_synthetic_functions','fixture_source_sha256':sha(ROOT/'observer_fixture.py'),
        'expected_filtered_to_original':expected_filtered,'actual_filtered_to_original':report['filtered_to_original_index'],
        'input_and_return_exact_unchanged':True,'trace_restored_normal_and_native_and_observer_error':True,
        'observer_failure':failure,'calls':obs.calls,'native_UniTraj_executed':False}

def difference_checks(out):
    arrays={'obj_trajs':np.zeros((1,32,21,39),dtype='<f4'),
            'obj_trajs_pos':np.zeros((1,32,21,3),dtype='<f4'),
            'obj_trajs_last_pos':np.zeros((1,32,3),dtype='<f4'),
            'obj_trajs_mask':np.zeros((1,32,21),dtype=bool)}
    a={'input_dict':arrays};b=copy.deepcopy(a)
    for field in ('obj_trajs','obj_trajs_pos'):
        b['input_dict'][field][0,18,0:12,0]=1
        b['input_dict'][field][0,19,0:12,1]=-0.0
    b['input_dict']['obj_trajs_last_pos'][0,18,0]=np.inf
    b['input_dict']['obj_trajs_last_pos'][0,19,1]=np.nan
    b['input_dict']['obj_trajs_mask'][0,18,4:12]=True
    b['input_dict']['obj_trajs_mask'][0,19,4:12]=True
    original=(copy.deepcopy(a),copy.deepcopy(b));old=compare(a,b)
    actual=w.bounded_array_differences(a,b,compare)
    expected={'obj_trajs':24,'obj_trajs_pos':24,'obj_trajs_last_pos':2,'obj_trajs_mask':16}
    assert {k:v['difference_count'] for k,v in actual.items()}==expected
    maskcoords=[[0,s,t] for s in (18,19) for t in range(4,12)]
    assert [x['coordinate'] for x in actual['obj_trajs_mask']['examples']]==maskcoords
    assert actual['obj_trajs']['coordinates_saved']==16 and actual['obj_trajs']['coordinates_truncated']
    negative=next(x for x in actual['obj_trajs']['examples'] if x['coordinate'][1]==19)
    assert negative['old']['bits_hex']=='00000000' and negative['new']['bits_hex']=='00000080'
    assert [v['new']['value'] for v in actual['obj_trajs_last_pos']['examples']]==['+Inf','NaN']
    assert not compare(a,original[0]) and not compare(b,original[1]) and w.report_value(old)==w.report_value(compare(a,b))
    put(out/'array_differences_actual.json',actual)
    return {'case':'bounded_actual_comparator_coordinates','expected_counts':expected,
        'actual_counts':{k:v['difference_count'] for k,v in actual.items()},'expected_mask_coordinates':maskcoords,
        'actual_mask_coordinates':[v['coordinate'] for v in actual['obj_trajs_mask']['examples']],
        'negative_zero_example':negative,'input_and_comparator_verdict_unchanged':True},actual

TERMINAL={'exit_code':0,'stdout':'ControlGroup=\nLoadState=not-found\nActiveState=inactive\nSubState=dead\n','stderr':''}
SIGNALS=types.SimpleNamespace(SIGALRM=14,SIGHUP=1,SIGTERM=15,SIGINT=2,signal=lambda *a:None,alarm=lambda *a:None)

def child_row(raw,code):
    return {'stdout':raw,'stderr':b'LOCAL_SYNTHETIC_CHILD_NO_SERVER\n','exit_code':code,
            'pid':123,'identity':{'pid':123,'start_ticks':456},'seconds':0.125,
            'started_ns':1,'finished_ns':2}

def retained_report(out,status,diagnostics):
    d=out/status;d.mkdir();events=w.Events(d/'events.jsonl')
    counts={'autobot':7,'wayformer':7} if status!='STOPPED' else {'autobot':0,'wayformer':0}
    for model in counts:
        for tid in w.FIRST_TARGETS[:counts[model]]:
            events.emit('target',fixture=True,model=model,target=tid,array_diagnostics=diagnostics)
    events.close()
    complete=status!='STOPPED'
    science=w.scientific_report({'status':status,'diagnostic_complete':complete,'scope':'first frozen scene only'},
        counts,1 if complete else 0,.125,1024)
    kernel.write_json(d/'checks.json',science)
    code=3 if status=='DIFFERENCES_BRANCH_3' else 1
    kernel.write_json(d/'result.json',{'worker':{'exit_code':code},'cleanup':{'after':[]},'fixture':'SYNTHETIC_PROCESS_AND_CLEANUP'})
    (d/'native.log').write_bytes(b'LOCAL_REPORT_NO_SDK\n')
    # Windows lacks these Linux open flags. Only the flags are fixture substitutes;
    # real local file open/fstat/read/stability checks and writer are exercised.
    with patch.object(kernel.os,'O_NOFOLLOW',0,create=True),patch.object(kernel.os,'O_CLOEXEC',0,create=True):
        files=kernel.stable_reports(d)
    original_wire=emitted(files,{'fixture':'namespace output only'})
    captured=[]
    def sink(f,o,**kw):captured.append(emitted(f,o,**kw))
    cg='/LOCAL_SYNTHETIC/'+UNITS['REAL']
    props='ControlGroup='+cg+'\nRuntimeMaxUSec=1h 15min 20s\nTimeoutStopUSec=5s\nKillMode=control-group\nSendSIGKILL=yes\n'
    def text(path):
        s=str(path).replace('\\','/')
        if s=='/proc/self/cgroup':return '0::'+cg+'\n'
        return {'memory.max':str(8*1024**3),'memory.swap.max':'0','pids.max':'64','memory.events':'oom 0\noom_kill 0\n'}[s.split('/')[-1]]
    with patch.object(remote,'signal',SIGNALS),patch.object(remote,'os',types.SimpleNamespace(sched_getaffinity=lambda x:{0})), \
         patch.object(remote,'required_text',text),patch.object(remote,'checked',return_value={'stdout':props}), \
         patch.object(remote,'read_text',return_value={'status':'SYNTHETIC'}),patch.object(remote,'emit_reports',sink), \
         patch.object(remote,'bounded_child',return_value=child_row(original_wire,code)):
        scope_code=remote.scope_stage({},'REAL',0)
    scope_wire=captured.pop();scope_receiver=wire_receive(scope_wire)
    assert {n:v['bytes'] for n,v in scope_receiver.files.items()}==files and scope_code==code
    with patch.object(remote,'signal',SIGNALS),patch.object(remote.sys,'platform','linux'), \
         patch.object(remote,'preflight',return_value=({'fixture':'NO_SYSTEM_ACTION'},0)), \
         patch.object(remote,'bounded_child',return_value=child_row(scope_wire,scope_code)), \
         patch.object(remote,'command',return_value=TERMINAL),patch.object(remote,'emit_reports',sink):
        parent_code=remote.remote_case({'execution_binding':{'fixture':True}},'REAL')
    parent_wire=captured.pop();received=wire_receive(parent_wire)
    assert {n:v['bytes'] for n,v in received.files.items()}==files
    assert parent_code==code and received.final['observation']['status']==('DIFFERENCES_BRANCH_3' if code==3 else 'STOPPED')
    (d/'parent_wire.bin').write_bytes(parent_wire)
    put(d/'parent_final.json',received.final)
    return {'exit_code':parent_code,'stdout':parent_wire,'stderr':b'','receiver':received,'seconds':0.125,'disconnect':None},files,{
        'case':'actual_retention_'+status,'science_status':science['status'],'diagnostic_complete':science['diagnostic_complete'],
        'full_comparison_pass':science['full_comparison_pass'],'target_pairs':counts,'scope_exit':scope_code,'remote_exit':parent_code,
        'remote_status':received.final['observation']['status'],'original_files_retained_exactly':True,
        'files':{n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in files.items()},
        'wire_bytes':len(parent_wire),'wire_sha256':hashlib.sha256(parent_wire).hexdigest(),
        'actual_functions':['scientific_report','Events','write_json','stable_reports','emit_reports','scope_stage','decode_child','remote_case','Receiver'],
        'substitutes':['Linux flags on Windows','fd1/readiness -> memory sink','child process outputs and metadata','signals and OS preflight'],'Linux_or_SDK_run':False}

def main():
    out=ROOT/'local_checks_03'
    if out.exists():raise FileExistsError('preserve previous evidence')
    out.mkdir();external=[]
    def audit(event,args):
        if event=='socket.connect':raise PermissionError('LOCAL_ONLY_NO_NETWORK')
        if event=='subprocess.Popen':
            argv=args[1]
            program=str(args[0] or (argv[0] if not isinstance(argv,str) else argv.split(' ',1)[0]))
            external.append({'program':program,'argv':argv})
            if Path(program).name.lower() not in ('ssh-keygen','ssh-keygen.exe'):raise PermissionError('only public ssh-keygen allowed')
        if event=='import' and args[0].split('.')[0] in ('torch','pytorch_lightning','h5py','omegaconf','unitraj'):
            raise PermissionError('SDK imports forbidden locally')
    sys.addaudithook(audit)
    manifest=json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'));before={n:sha(ROOT/n) for n in manifest['files']}
    assert before==manifest['files']
    for n in before:
        if n.endswith('.py'):compile((ROOT/n).read_bytes(),str(ROOT/n),'exec')
    result={'started_ns':time.time_ns(),'python':sys.version,'encoding':locale.getpreferredencoding(False),
        'numpy':np.__version__,'numpy_file':np.__file__,'observer':observer_checks(out)}
    result['array_case'],diagnostics=difference_checks(out)
    assert w.verdict({'autobot':7,'wayformer':7},1,False)==w.DIAGNOSTIC_STATUS
    assert w.verdict({'autobot':7,'wayformer':7},1,True)=='DIFFERENCES_BRANCH_3'
    try:w.verdict({'autobot':7,'wayformer':6},1,False)
    except RuntimeError:pass
    else:raise AssertionError('incomplete accepted')
    w.check_pairs(json.loads((ROOT/'comparison/pairs.json').read_text()))
    retained=[retained_report(out,s,diagnostics) for s in (w.DIAGNOSTIC_STATUS,'DIFFERENCES_BRANCH_3','STOPPED')]
    result['retention']=[x[2] for x in retained];put(out/'BEFORE_ENTRY.json',result)
    record=json.loads((ROOT/'APPROVAL_PENDING_REAL.json').read_text())
    record.update(approved=True,server_execution_approved=True,fixture_scope='LOCAL_TEST_FIXTURE',
                  approval_basis='\u4ec5\u672c\u673a\u5408\u6210\u5939\u5177\uff0c\u4e0d\u6388\u6743SSH')
    ap=out/'\u5408\u6210\u6279\u51c6.json';put(ap,record)
    tp=out/'\u8fde\u63a5\u53c2\u6570.json';put(tp,json.loads((ROOT/'TRANSPORT_ASCII.json').read_text()))
    sent=[]
    class StopBeforeSSH(RuntimeError):pass
    def boundary(argv,data,disconnect=False,case='REAL'):
        tree=ast.parse(data);bundle=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(isinstance(t,ast.Name) and t.id=='B' for t in n.targets))
        assert bundle['science']['compare_worker.py']==(ROOT/'comparison/compare_worker.py').read_text(encoding='utf-8')
        assert len(json.loads(bundle['science']['pairs.json']))==1
        assert json.loads(bundle['science']['COMPARISON_PLAN.json'])['expected']['total_target_pairs']==14
        sent.append({'argv':argv,'payload_bytes':len(data),'payload_sha256':hashlib.sha256(data).hexdigest(),
            'binding':bundle['execution_binding'],'case':case,'STOP_BEFORE_SSH':True})
        raise StopBeforeSSH('STOP_BEFORE_SSH')
    boundary.local_fixture_boundary=True
    argv=['validation_entry.py','--mode','real','--approval',str(ap),'--transport',str(tp),'--output',str(out/'boundary')]
    with patch.object(entry,'transport',boundary),patch.object(sys,'argv',argv):
        try:entry.main()
        except StopBeforeSSH:pass
        else:raise AssertionError('actual entry did not reach local boundary')
    assert len(sent)==1
    # The same actual entry archives the no-difference original files before its
    # intentional exit rejection. Only the outer SSH transport is substituted.
    row,files,receipt=retained[0]
    def returning_boundary(*a,**kw):return row
    returning_boundary.local_fixture_boundary=True
    argv[-1]=str(out/'retained_by_actual_entry')
    with patch.object(entry,'transport',returning_boundary),patch.object(sys,'argv',argv):
        try:entry.main()
        except RuntimeError as exc:
            assert str(exc)=='SSH/case failure; no next case';entry_error=str(exc)
        else:raise AssertionError('diagnostic was accepted as full pass')
    actual={n:(out/'retained_by_actual_entry/REAL'/n).read_bytes() for n in files}
    assert actual==files
    recovered=json.loads(actual['checks.json'])
    assert recovered['diagnostic_complete'] is True and recovered['full_comparison_pass'] is False
    target_events=[json.loads(line) for line in actual['events.jsonl'].splitlines()]
    assert len(target_events)==14 and {m:sum(e['model']==m for e in target_events) for m in ('autobot','wayformer')}=={'autobot':7,'wayformer':7}
    # Capacity refusal is an actual report boundary result, not a truncated pass.
    bad=w.scientific_report({'status':w.DIAGNOSTIC_STATUS,'diagnostic_complete':True,'oversized':'x'*(w.FILE_LIMIT+1)},
        {'autobot':7,'wayformer':7},1,0.,1)
    assert bad['status']=='STOPPED' and bad['diagnostic_complete'] is False
    after={n:sha(ROOT/n) for n in before};assert before==after
    assert not list(ROOT.glob('USER_*APPROVAL*')) and not list(ROOT.glob('execution_*'))
    result.update(actual_entry_argv=argv,send_boundary=sent,local_archive_error=entry_error,
        actual_entry_original_files_equal=True,actual_entry_target_events=14,capacity_failure=bad,
        external_calls=external,SSH_started=False,SDK_executed=False,server_execution=False,
        before=before,after=after,FILES=sha(ROOT/'FILES.json'),PLAN=sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        finished_ns=time.time_ns(),exit_code=0)
    put(out/'RESULT.json',result);print(json.dumps(w.report_value(result),ensure_ascii=True,allow_nan=False))
    return 0
if __name__=='__main__':raise SystemExit(main())
