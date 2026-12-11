"""Small local scope/report checks. SDKs, Linux probes and SSH are forbidden."""
import ast
import copy
import hashlib
import json
import locale
from pathlib import Path
import sys
import time
import types
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'comparison'))
import numpy as np
import compare_worker as worker
from exact_inputs import compare
import contract
import linux_kernel
import protocol
import validation_entry as entry

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def put(path,value):path.write_text(json.dumps(value,ensure_ascii=True,allow_nan=False,indent=2)+'\n',encoding='ascii')

def receiver_for(checks,events=b'',code=None):
    code=(0 if checks['status']=='EXACT_MATCH_ALL' else 3) if code is None else code
    files={'checks.json':worker.report_bytes(checks),
        'result.json':worker.report_bytes({'worker':{'exit_code':code},'cleanup':{'after':[]},'fixture':'SYNTHETIC_SCOPE'}),
        'events.jsonl':events,'native.log':b'LOCAL_ONLY_NO_SDK\n'}
    observation={'status':checks['status'],'execution_binding':{k:checks[k] for k in ('model_scope','expected')},
        'scope_after':{'exit_code':0,'stdout':'ControlGroup=\nLoadState=not-found\nActiveState=inactive\nSubState=dead\n'}}
    wire=b''.join(protocol.encode(r) for r in protocol.frames(files,observation))
    receiver=protocol.Receiver()
    for start in range(0,len(wire),4093):receiver.feed(wire[start:start+4093])
    actual=receiver.finish()
    assert {n:v['bytes'] for n,v in actual.items()}==files
    return receiver,wire

def loop_fixture(out,models,mode):
    name=('autobot' if len(models)==1 else 'dual')+'_'+mode
    d=out/name;d.mkdir();pkg=d/'pkg';pkg.mkdir();reports=d/'reports';reports.mkdir()
    scope=contract.comparison_scope(models);calls=[];pairs=[]
    for i in range(151):
        count=10 if i<104 else 9
        pairs.append({'identity':['SYNTHETIC',i],'scenario_id':'s'+str(i),
            'targets':['t'+str(j) for j in range(count)],
            'old':{'path':'OLD','sha256':'fixture'},'new':{'path':'NEW','sha256':'fixture'}})
    put(pkg/'pairs.json',pairs)
    put(pkg/'COMPARISON_PLAN.json',dict(scope,sys_path_roots=['SYNTHETIC_SOURCE_ROOT']))
    for m in models:
        put(pkg/(m+'_read_config.json'),{});put(pkg/(m+'_model_config.json'),{})
    lookup={p['scenario_id']:p['targets'] for p in pairs}
    class Dataset:
        def __init__(self,sid,side):self.sid=sid;self.side=side
        def __getitem__(self,i):return {'batch_size':1,
            'input_dict':{'scenario_id':[self.sid],'center_objects_id':[lookup[self.sid][i]]},
            'x':np.array([1 if mode=='difference' and self.side=='NEW' else 0],dtype='<i8')}
        def collate_fn(self,rows):return rows[0]
    class View:
        def __init__(self,model,config,path,sid):
            calls.append(['view',model,path,sid]);self.model=model;self.sid=sid
            self.index={t:i for i,t in enumerate(lookup[sid])};self.native_order=list(self.index)
            self.key_orders={t:([object()] if mode=='event_error' else ['x']) for t in self.index}
            self.buffer=types.SimpleNamespace(peak=100);self.filter_calls=[];self.warnings=[];self.seconds=0.
            self.dataset=Dataset(sid,path)
        def close(self):calls.append(['close',self.model,self.sid])
    class Loader:
        def __init__(self,dataset,**kw):self.dataset=dataset;self.kw=kw
        def __iter__(self):
            for i in self.kw['sampler']:yield self.kw['collate_fn']([self.dataset[i]])
    class Route:
        def __init__(self,m,c):
            calls.append(['route',m]);self.model=types.SimpleNamespace();self.name=m
            self.constructor_evidence={'synthetic':True}
        def capture(self,b):calls.append(['capture',self.name]);return b,['SYNTHETIC_NO_SDK']
    deps=(dict(scope,sys_path_roots=['SYNTHETIC_SOURCE_ROOT']),compare,lambda:{'fixture':True},
        lambda:{'fixture':True},View,Route,Loader,{}, {})
    substituted={'resource':types.SimpleNamespace(RUSAGE_SELF=0,getrusage=lambda x:types.SimpleNamespace(ru_maxrss=1)),
      'unitraj.models.base_model.base_model':types.SimpleNamespace(BaseModel=object)}
    if len(models)==2:substituted['unitraj.models.wayformer.wayformer_utils']=types.SimpleNamespace(PerceiverEncoder=object)
    with patch.object(worker,'load_dependencies',return_value=deps),patch.object(worker,'audit_selected_imports'), \
         patch.object(worker,'sha',return_value='fixture'),patch.dict(sys.modules,substituted):
        result=worker.run(pkg,reports,dict(scope,comparison_plan_sha256='fixture'))
    # Actual production report writer, protocol and local result consumer; only scope observations synthetic.
    linux_kernel.write_json(reports/'checks.json',result)
    expected_status={'equal':'EXACT_MATCH_ALL','difference':'DIFFERENCES_BRANCH_3','event_error':'STOPPED'}[mode]
    expected_counts={m:(1463 if mode=='equal' else 10 if mode=='difference' else 0) for m in models}
    expected_scenes={'equal':151,'difference':1,'event_error':0}[mode]
    targets=[r for r in map(json.loads,(reports/'events.jsonl').read_text().splitlines()) if r['kind']=='target']
    actual_counts={m:sum(r['model']==m for r in targets) for m in models}
    assert result['status']==expected_status and result['target_pairs']==expected_counts==actual_counts
    assert result['scene_pairs_completed']==expected_scenes and result['model_scope']==models
    assert [r[1] for r in calls if r[0]=='route']==models
    assert {r[1] for r in calls if r[0] in ('view','capture')}<=set(models)
    if mode!='equal':assert {r[-1] for r in calls if r[0]=='view'}=={'s0'}
    if mode=='difference':
        expected_diff=[{'path':"$['x']",'kind':'element_value','count':1,'indices':[[0]],
                        'old_hex':'0000000000000000','new_hex':'0100000000000000'}]
        assert all(r['forward_input_differences']==expected_diff for r in targets)
    receiver,wire=receiver_for(result,(reports/'events.jsonl').read_bytes(),
        code={'equal':0,'difference':3,'event_error':1}[mode])
    accepted=False
    try:entry.validate_result('REAL',receiver,scope);accepted=True
    except RuntimeError:
        if mode!='event_error':raise
    assert accepted==(mode!='event_error')
    assert result['full_dual_model_comparison_pass']==(mode=='equal' and len(models)==2)
    put(d/'calls.json',calls);put(d/'expected.json',{'status':expected_status,'counts':expected_counts,'scenes':expected_scenes})
    put(d/'received_checks.json',json.loads(receiver.files['checks.json']['bytes']))
    return {'case':name,'status':result['status'],'counts':actual_counts,'scenes':expected_scenes,
        'model_scope':models,'full_dual_model_comparison_pass':result['full_dual_model_comparison_pass'],
        'entry_accepted':accepted,'files':{n:{'bytes':v['size'],'sha256':v['sha256']} for n,v in receiver.files.items()},
        'wire_bytes':len(wire),'wire_sha256':hashlib.sha256(wire).hexdigest(),
        'actual':['run loop','exact_inputs.compare','Events','scientific_report','write_json','protocol/Receiver','validate_result'],
        'substitutes':['SDK/SceneView/Route/DataLoader','source SHA','import audit','Windows resource','scope terminal observation']},result

def main():
    out=ROOT/'local_checks'
    if out.exists():raise FileExistsError('preserve local evidence')
    out.mkdir();external=[];started=time.time_ns()
    def audit(event,args):
        if event=='socket.connect':raise PermissionError('NO NETWORK')
        if event=='subprocess.Popen':
            argv=args[1]
            program=str(args[0] or (argv[0] if not isinstance(argv,str) else argv.split(' ',1)[0].strip('"')))
            external.append({'program':program,'argv':argv,'audit_executable':args[0]})
            if Path(program).name.lower() not in ('ssh-keygen','ssh-keygen.exe'):raise PermissionError('NO SSH or subprocess probes')
        if event=='import' and args[0].split('.')[0] in ('torch','pytorch_lightning','h5py','omegaconf','unitraj'):
            raise PermissionError('NO SDK imports')
    sys.addaudithook(audit)
    manifest=json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'));before={n:sha(ROOT/n) for n in manifest['files']}
    assert before==manifest['files']
    compiled=[]
    for n in before:
        if n.endswith('.py'):compile((ROOT/n).read_bytes(),n,'exec');compiled.append(n)
    actual_pairs=json.loads((ROOT/'comparison/pairs.json').read_text(encoding='utf-8'));worker.check_pairs(actual_pairs)
    loops=[];ab=None
    for models,mode in [(['autobot'],'equal'),(['autobot'],'difference'),(['autobot'],'event_error'),
                        (['autobot','wayformer'],'equal'),(['autobot','wayformer'],'difference')]:
        row,result=loop_fixture(out,models,mode);loops.append(row)
        if models==['autobot'] and mode=='equal':ab=result
    scope=contract.comparison_scope(['autobot']);rejections=[]
    def rejected(name,call):
        try:call()
        except (RuntimeError,ValueError,PermissionError,KeyError,TypeError) as exc:
            rejections.append({'case':name,'error_type':type(exc).__name__,'error':str(exc)});return
        raise AssertionError('not rejected '+name)
    variants={
        'missing_target':dict(ab,target_pairs={'autobot':1462}),
        'missing_scene':dict(ab,scene_pairs_completed=150),
        'wrong_model_scope':dict(ab,model_scope=['autobot','wayformer']),
        'extra_model_count':dict(ab,target_pairs={'autobot':1463,'wayformer':1463}),
        'wrong_expected':dict(ab,expected={'scene_pairs':1,'target_pairs':{'autobot':7},'total_target_pairs':7}),
        'identity_not_closed':dict(ab,identity_closure_complete=False),
        'dual_claim_on_AB':dict(ab,full_dual_model_comparison_pass=True)}
    for name,value in variants.items():
        rejected(name,lambda v=value:entry.validate_result('REAL',receiver_for(v)[0],scope))
    rejected('arbitrary_model',lambda:contract.comparison_scope(['wayformer']))
    rejected('duplicated_model',lambda:contract.comparison_scope(['autobot','autobot']))
    rejected('151_source_missing_scene',lambda:worker.check_pairs(actual_pairs[:-1]))
    missing=copy.deepcopy(actual_pairs);missing[-1]['targets']=missing[-1]['targets'][:-1]
    rejected('1463_source_missing_target',lambda:worker.check_pairs(missing))
    rejected('dual_missing_WF',lambda:worker.verdict({'autobot':1463},151,False))
    pending=json.loads((ROOT/'APPROVAL_PENDING_REAL.json').read_text(encoding='utf-8'))
    fixture=dict(pending,approved=True,server_execution_approved=True,fixture_scope='LOCAL_TEST_FIXTURE',
                 approval_basis='仅本机合成批准；禁止实际SSH，不是服务器批准')
    transport=json.loads((ROOT/'TRANSPORT_ASCII.json').read_text(encoding='utf-8'))
    tp=out/'连接参数.json';put(tp,transport);sent=[]
    class StopBeforeSSH(RuntimeError):pass
    def boundary(argv,data,disconnect=False,case='V1'):
        bundle=next(ast.literal_eval(n.value) for n in ast.parse(data).body if isinstance(n,ast.Assign)
                    and any(isinstance(t,ast.Name) and t.id=='B' for t in n.targets))
        assert bundle['execution_binding']['model_scope']==['autobot']
        assert bundle['execution_binding']['expected']==scope['expected']
        assert bundle['execution_binding']['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
        for name,text in bundle['science'].items():assert text==(ROOT/'comparison'/name).read_bytes().decode('utf-8')
        sent.append({'argv':argv,'case':case,'payload_bytes':len(data),'payload_sha256':hashlib.sha256(data).hexdigest(),
            'execution_binding':bundle['execution_binding'],'stop':'STOP_BEFORE_SSH'})
        raise StopBeforeSSH('STOP_BEFORE_SSH')
    boundary.local_fixture_boundary=True
    def invoke(record,label,expect_send=False):
        ap=out/(label+'_合成批准.json');put(ap,record)
        assert json.loads(ap.read_text())==record # ASCII-escaped content in actual cp936 default environment.
        argv=['validation_entry.py','--mode','real','--approval',str(ap),'--transport',str(tp),'--output',str(out/(label+'_output'))]
        with patch.object(entry,'transport',boundary),patch.object(sys,'argv',argv):
            if expect_send:
                try:entry.main()
                except StopBeforeSSH:return argv
                raise AssertionError('no transport boundary')
            return entry.main()
    rejected('pending_approval_before_send',lambda:invoke(pending,'pending'))
    rejected('wrong_scope_approval_before_send',lambda:invoke(dict(fixture,**contract.comparison_scope(['autobot','wayformer'])),'wrong_scope'))
    rejected('wrong_manifest_before_send',lambda:invoke(dict(fixture,manifest_sha256='0'*64),'wrong_manifest'))
    rejected('wrong_mode_before_send',lambda:invoke(dict(fixture,entry='validation_v1_v8'),'wrong_mode'))
    assert not sent
    entry_argv=invoke(fixture,'真实参数',True);assert len(sent)==1
    assert len(external)==1 and 'ssh-keygen' in external[0]['program'].lower()
    # Parse the existing matched public records; do not open the identity/private key.
    public=entry.pinned_ed25519_keys((ROOT/'fixtures/registered_host_matches.stdout').read_text(encoding='utf-8'))
    after={n:sha(ROOT/n) for n in before};assert after==before
    assert not list(ROOT.glob('USER_*APPROVAL*')) and not list(ROOT.glob('execution_*'))
    for mode in ('REAL','VALIDATION'):
        p=json.loads((ROOT/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        assert not p['approved'] and not p['server_execution_approved'] and not p['production_authorized']
        assert p['manifest_sha256']==sha(ROOT/'FILES.json') and p['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
    result={'started_ns':started,'finished_ns':time.time_ns(),'python':sys.version,
        'encoding':locale.getpreferredencoding(False),'numpy':np.__version__,'numpy_file':np.__file__,
        'compiled':compiled,'frozen_pairs':{'sha256':sha(ROOT/'comparison/pairs.json'),'scenes':151,'targets':1463},
        'loop_cases':loops,'rejections':rejections,'entry_argv':entry_argv,'send_boundary':sent,
        'public_host_key_fixture':public,'external_calls':external,'before':before,'after':after,
        'SSH_started':False,'SDK_executed':False,'native_linux_executed':False,'exit_code':0,
        'manifest_sha256':sha(ROOT/'FILES.json'),'plan_sha256':sha(ROOT/'comparison/COMPARISON_PLAN.json')}
    put(out/'RESULT.json',result)
    print(json.dumps(result,ensure_ascii=True,allow_nan=False))
    return 0

if __name__=='__main__':raise SystemExit(main())
