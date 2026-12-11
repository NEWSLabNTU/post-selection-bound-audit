"""Local NumPy/report contracts. No Linux actions, SDK, scenes or SSH."""
import ast
import copy
import hashlib
import json
import locale
from pathlib import Path
import struct
import sys
import time
import types
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'comparison'))
import numpy as np
import compare_worker as w
from exact_inputs import compare
import linux_kernel as kernel
import protocol


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,value): p.write_text(json.dumps(value,ensure_ascii=True,indent=2,allow_nan=False)+'\n',encoding='ascii')
def fingerprint(x):
    if isinstance(x,(np.ndarray,np.generic)): return (type(x).__name__,str(x.dtype),x.shape,x.tobytes())
    if type(x) is dict: return [(k,fingerprint(v)) for k,v in x.items()]
    if type(x) in (list,tuple): return (type(x).__name__,[fingerprint(v) for v in x])
    if type(x) is float: return ('float',struct.pack('>d',x))
    return (type(x).__name__,x)


def roundtrip(directory, result, counts, completed):
    """Actual science boundary -> shared writer -> shared wire -> receiver -> JSON."""
    final=w.scientific_report(result,counts,completed,0.125,4096)
    kernel.write_json(directory/'checks.json',final)
    code=0 if final['status']=='EXACT_MATCH_ALL' else 3 if final['status']=='DIFFERENCES_BRANCH_3' else 1
    kernel.write_json(directory/'result.json',{'fixture':'LOCAL_REPORT_ONLY',
        'worker':{'exit_code':code},'cleanup':{'after':[]}})
    (directory/'native.log').write_bytes(b'LOCAL_REPORT_FIXTURE_NO_SDK\n')
    files={n:(directory/n).read_bytes() for n in protocol.ALLOWED if (directory/n).exists()}
    observation={'fixture':'LOCAL_REPORT_ONLY_SYNTHETIC_SCOPE','status':final['status'],
                 'scope_after':{'exit_code':0,'stdout':'ControlGroup=\nLoadState=not-found\nActiveState=inactive\nSubState=dead\n'}}
    wire=b''.join(protocol.encode(r) for r in protocol.frames(files,observation))
    receiver=protocol.Receiver()
    for start in range(0,len(wire),4093): receiver.feed(wire[start:start+4093])
    received=receiver.finish()
    assert {n:r['bytes'] for n,r in received.items()}==files
    decoded=json.loads(received['checks.json']['bytes'])
    assert decoded==final
    from validation_entry import validate_result
    try:
        validate_result('REAL',receiver)
        accepted=True
    except RuntimeError:
        accepted=False
    assert accepted==(final['status'] in ('EXACT_MATCH_ALL','DIFFERENCES_BRANCH_3'))
    return decoded,{'files':{n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in files.items()},
                    'wire_bytes':len(wire),'wire_sha256':hashlib.sha256(wire).hexdigest(),
                    'final':receiver.final,'scientific_library':'local numpy only',
                    'shared_writer_and_protocol':'actual functions, no substitutes',
                    'actual_validate_result_accepted':accepted,'scope_fields':'synthetic; no Linux observation'}


def fixtures():
    def element(kind,indices,old,new,path="$['x']"):
        return [{'path':path,'kind':kind,'count':len(indices),'indices':indices,'old_hex':old,'new_hex':new}]
    def array(value,dtype): return {'x':np.array(value,dtype=dtype)}
    qnan1=np.array([0x7ff8000000000001],dtype='<u8').view('<f8')
    qnan2=np.array([0xfff8000000000002],dtype='<u8').view('<f8')
    return [
      ('array_indices',array([[1,2],[3,4]],'<i8'),array([[1,9],[8,4]],'<i8'),
       element('element_value',[[0,1],[1,0]],struct.pack('<4q',1,2,3,4).hex(),struct.pack('<4q',1,9,8,4).hex())),
      ('numpy_scalar',{'x':np.int64(1)},{'x':np.int64(2)},
       element('element_value',[[]],struct.pack('<q',1).hex(),struct.pack('<q',2).hex())),
      ('dtype',array([1],'<i4'),array([1],'<i8'),
       [{'path':"$['x']",'kind':'array_descriptor','old':"(dtype('int32'), (1,))",'new':"(dtype('int64'), (1,))"}]),
      ('shape',array([[1]],'<i8'),array([1],'<i8'),
       [{'path':"$['x']",'kind':'array_descriptor','old':"(dtype('int64'), (1, 1))",'new':"(dtype('int64'), (1,))"}]),
      ('missing_key',{'a':1},{},[{'path':'$','kind':'keys','missing':['a'],'unexpected':[]}]),
      ('signed_zero',array([0.],'<f8'),array([-0.],'<f8'),
       element('element_bits',[[0]],struct.pack('<d',0.).hex(),struct.pack('<d',-0.).hex())),
      ('both_nan',{'x':qnan1},{'x':qnan2},[]),
      ('one_nan',{'x':qnan1},array([1.],'<f8'),
       element('element_bits',[[0]],struct.pack('<Q',0x7ff8000000000001).hex(),struct.pack('<d',1.).hex())),
      ('inf',array([float('inf')],'<f8'),array([float('-inf')],'<f8'),
       element('element_bits',[[0]],struct.pack('<d',float('inf')).hex(),struct.pack('<d',float('-inf')).hex())),
      ('python_float_signed_zero',{'x':0.},{'x':-0.},
       [{'path':"$['x']",'kind':'float_bits','old':'0000000000000000','new':'8000000000000000'}]),
      ('metadata',{'id':'a','flag':True},{'id':'b','flag':False},
       [{'path':"$['id']",'kind':'exact_value','old':"'a'",'new':"'b'"},
        {'path':"$['flag']",'kind':'exact_value','old':'True','new':'False'}])]


def report_fixtures(out):
    rows=[]
    for name,a,b,expected in fixtures():
        d=out/name;d.mkdir();before=(fingerprint(a),fingerprint(b))
        differences=compare(a,b);original=fingerprint(differences)
        normalized=w.report_value(differences)
        assert normalized==expected,(name,normalized,expected)
        events=w.Events(d/'events.jsonl')
        events.emit('target',forward_input_differences=differences,equal=not differences,
                    native_target_indices=[np.int64(2),np.uint64(2)])
        events.close()
        status='DIFFERENCES_BRANCH_3' if expected else 'EXACT_MATCH_ALL'
        counts={'autobot':1,'wayformer':1} if expected else {'autobot':1463,'wayformer':1463}
        complete=1 if expected else 151
        # Aggregate fixture intentionally retains full differences as well as the event.
        decoded,wire=roundtrip(d,{'status':status,'fixture_differences':differences},counts,complete)
        event=json.loads((d/'events.jsonl').read_bytes())
        assert decoded['fixture_differences']==event['forward_input_differences']==expected
        assert type(event['native_target_indices'][0]) is int
        assert fingerprint(differences)==original and before==(fingerprint(a),fingerprint(b))
        assert bool(compare(a,b))==bool(expected)
        rows.append({'case':name,'expected':expected,'actual':normalized,'status':decoded['status'],
                     'verdict_unchanged':True,'input_and_difference_objects_unchanged':True,'wire':wire})
    d=out/'scalar_types';d.mkdir()
    raw={'int':np.int64(-9223372036854775808),'uint':np.uint64(18446744073709551615),
         'bool':np.bool_(True),'float':-0.0,'tuple':(1,2)}
    normalized=w.report_value(raw)
    expected={'int':-9223372036854775808,'uint':18446744073709551615,'bool':True,'float':-0.0,'tuple':[1,2]}
    assert normalized==expected and type(normalized['bool']) is bool and type(normalized['uint']) is int
    reread=json.loads(w.report_bytes(raw));assert reread==expected and struct.pack('>d',reread['float'])==struct.pack('>d',-0.)
    rows.append({'case':'scalar_types','actual':reread,'expected':expected,'float_negative_zero_bits':struct.pack('>d',reread['float']).hex()})
    for name,value in [('unknown',object()),('array',np.array([1])),('numpy_float',np.float32(1)),
                       ('nonfinite',float('inf')),('bytes',b'x')]:
        try:w.report_value({'bad':value})
        except (TypeError,ValueError) as exc:
            assert "$['bad']" in str(exc)
            rows.append({'case':'reject_'+name,'error':str(exc),'expected':'reject at $[bad]'})
        else:raise AssertionError('accepted unsupported report '+name)
    for name,a,b in [('unknown_comparator',object(),object()),
                     ('object_dtype',np.array([object()],dtype=object),np.array([object()],dtype=object))]:
        d=out/name;d.mkdir()
        try:compare(a,b)
        except TypeError as exc:
            result=dict(kernel.error_record(exc,'EXACT_COMPARATOR'),status='STOPPED')
        else:raise AssertionError('comparator must reject')
        decoded,wire=roundtrip(d,result,{'autobot':0,'wayformer':0},0)
        assert decoded['status']=='STOPPED' and decoded['error_type']=='TypeError'
        rows.append({'case':name,'actual':decoded,'wire':wire})
    for name,bad in [('unknown_summary',object()),('oversized_summary','x'*(w.FILE_LIMIT+1))]:
        d=out/name;d.mkdir()
        decoded,wire=roundtrip(d,{'status':'EXACT_MATCH_ALL','bad':bad},{'autobot':0,'wayformer':0},0)
        assert decoded['status']=='STOPPED' and decoded['stage']=='SCIENTIFIC_REPORT_BOUNDARY'
        rows.append({'case':name,'actual':decoded,'wire':wire})
    d=out/'event_capacity';d.mkdir();events=w.Events(d/'events.jsonl')
    try:events.emit('target',bad='x'*(w.FILE_LIMIT+1))
    except RuntimeError as exc: rows.append({'case':'event_capacity','error':str(exc),'persisted_bytes':events.size})
    else:raise AssertionError('event cap must reject')
    finally:events.close()
    assert (d/'events.jsonl').stat().st_size==0
    return rows


def loop_fixture(out, mode):
    """Reuse 151/1463 synthetic-loop fixture; only SDK/source/resource interfaces substituted."""
    d=out/('loop_'+mode);d.mkdir();pkg=d/'pkg';pkg.mkdir();reports=d/'reports';reports.mkdir()
    pairs=[];calls=[]
    for i in range(151):
        count=10 if i<104 else 9
        pairs.append({'identity':['SYNTHETIC',i],'scenario_id':'s'+str(i),'targets':['t'+str(j) for j in range(count)],
                      'old':{'path':'OLD','sha256':'fixture'},'new':{'path':'NEW','sha256':'fixture'}})
    put(pkg/'pairs.json',pairs)
    for m in ('autobot','wayformer'):
        put(pkg/(m+'_read_config.json'),{});put(pkg/(m+'_model_config.json'),{})
    lookup={p['scenario_id']:p['targets'] for p in pairs}
    class Dataset:
        def __init__(self,sid,side):self.sid=sid;self.side=side
        def __getitem__(self,i):return {'batch_size':1,'input_dict':{'scenario_id':[self.sid],'center_objects_id':[lookup[self.sid][i]]},
            'x':np.array([1 if mode=='difference' and self.side=='NEW' else 0],dtype='<i8')}
        def collate_fn(self,rows):return rows[0]
    class View:
        def __init__(self,model,config,path,sid):
            calls.append(['view',model,path,sid]);self.model=model;self.sid=sid
            self.index={t:i for i,t in enumerate(lookup[sid])};self.native_order=list(self.index)
            self.key_orders={t:([object()] if mode=='event_error' and model=='wayformer' else ['x']) for t in self.index}
            self.buffer=types.SimpleNamespace(peak=100);self.filter_calls=[];self.warnings=[];self.seconds=0.
            self.dataset=Dataset(sid,path)
        def close(self):calls.append(['close',self.model,self.sid])
    class Loader:
        def __init__(self,dataset,**kw):self.dataset=dataset;self.kw=kw
        def __iter__(self):
            for i in self.kw['sampler']:yield self.kw['collate_fn']([self.dataset[i]])
    class Route:
        def __init__(self,m,c):self.model=types.SimpleNamespace();self.name=m;self.constructor_evidence={'synthetic':True}
        def capture(self,b):calls.append(['capture',self.name]);return b,['SYNTHETIC_NO_SDK']
    deps=({'sys_path_roots':['SYNTHETIC_SOURCE_ROOT']},compare,lambda:{'fixture':True},lambda:{'fixture':True},View,Route,Loader,{}, {})
    substituted={'resource':types.SimpleNamespace(RUSAGE_SELF=0,getrusage=lambda x:types.SimpleNamespace(ru_maxrss=1)),
      'unitraj.models.base_model.base_model':types.SimpleNamespace(BaseModel=object),
      'unitraj.models.wayformer.wayformer_utils':types.SimpleNamespace(PerceiverEncoder=object)}
    with patch.object(w,'load_dependencies',return_value=deps),patch.object(w,'audit_selected_imports'), \
         patch.object(w,'sha',return_value='fixture'),patch.dict(sys.modules,substituted):
        result=w.run(pkg,reports,{'comparison_plan_sha256':'fixture'})
    put(d/'returned_before_assert.json',result)
    persisted=[json.loads(line) for line in (reports/'events.jsonl').read_text().splitlines()]
    targets=[r for r in persisted if r['kind']=='target']
    actual_counts={m:sum(r['model']==m for r in targets) for m in ('autobot','wayformer')}
    expected={'match':('EXACT_MATCH_ALL',{'autobot':1463,'wayformer':1463},151),
              'difference':('DIFFERENCES_BRANCH_3',{'autobot':10,'wayformer':10},1),
              'event_error':('STOPPED',{'autobot':10,'wayformer':0},0)}[mode]
    assert (result['status'],result['target_pairs'],result['scene_pairs_completed'])==expected
    assert result['target_pairs']==actual_counts
    if mode!='match':assert all(row[-1]=='s0' for row in calls if row[0]=='view')
    decoded,wire=roundtrip(reports,result,result['target_pairs'],result['scene_pairs_completed'])
    if mode=='event_error':assert decoded['stage']=='EVENT_REPORT_BOUNDARY' and "$['hdf5_keys'][0][0]" in decoded['error']
    put(d/'calls.json',calls)
    return {'case':'actual_loop_'+mode,'expected':expected,'actual_status':decoded['status'],
            'actual_counts':actual_counts,'scenes':decoded['scene_pairs_completed'],
            'report':decoded,'wire':wire,'substitutes':['SDK/SceneView/Route/DataLoader','source SHA','import source audit','Windows resource observation'],
            'actual':['comparison loop','exact_inputs.compare','Events','scientific_report','write_json','protocol','Receiver']}


def main():
    out=ROOT/'local_report_03'
    if out.exists():raise FileExistsError('preserve prior local evidence')
    out.mkdir();started=time.time_ns();calls=[]
    def audit(event,args):
        if event=='socket.connect':raise PermissionError('no network')
        if event=='subprocess.Popen':
            executable,argv=args[0],args[1]
            program=str(executable or (argv[0] if not isinstance(argv,str) else argv.split(' ',1)[0]))
            calls.append({'program':program,'argv':argv})
            if Path(program).name.lower() not in ('ssh-keygen','ssh-keygen.exe'):raise PermissionError('only public keygen allowed')
        if event=='import' and args[0].split('.')[0] in ('torch','pytorch_lightning','h5py','omegaconf','unitraj'):
            raise PermissionError('no scientific SDK imports')
    sys.addaudithook(audit)
    manifest=json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'));before={n:sha(ROOT/n) for n in manifest['files']}
    assert before==manifest['files']
    compiled=[]
    for n in before:
        if n.endswith('.py'):compile((ROOT/n).read_bytes(),n,'exec');compiled.append(n)
    result={'started_ns':started,'python':sys.version,'numpy':np.__version__,'numpy_file':np.__file__,
            'encoding':locale.getpreferredencoding(False),'compiled':compiled,'report_cases':report_fixtures(out)}
    result['loop_cases']=[loop_fixture(out,m) for m in ('match','difference','event_error')]
    put(out/'REPORT_RESULTS_BEFORE_ENTRY.json',result)
    import validation_entry as entry
    record=json.loads((ROOT/'APPROVAL_PENDING_REAL.json').read_text())
    record.update(approved=True,server_execution_approved=True,fixture_scope='LOCAL_TEST_FIXTURE',
                  approval_basis='\u4ec5\u672c\u673a\u5408\u6210\u6279\u51c6\uff0c\u7981\u6b62SSH')
    ap=out/'\u5408\u6210\u6279\u51c6.json';put(ap,record)
    tp=out/'\u8fde\u63a5\u53c2\u6570.json';put(tp,json.loads((ROOT/'TRANSPORT_ASCII.json').read_text()))
    assert json.loads(ap.read_text())==record
    sent=[]
    class StopBeforeSSH(RuntimeError):pass
    def boundary(argv,data,disconnect=False,case='V1'):
        tree=ast.parse(data);bundle=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(isinstance(t,ast.Name) and t.id=='B' for t in n.targets))
        assert bundle['science']['compare_worker.py']==(ROOT/'comparison/compare_worker.py').read_text(encoding='utf-8')
        assert bundle['execution_binding']['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
        sent.append({'argv':argv,'case':case,'payload_bytes':len(data),'payload_sha256':hashlib.sha256(data).hexdigest(),
                     'binding':bundle['execution_binding'],'science_hashes':bundle['science_sha256'],'stop':'STOP_BEFORE_SSH'})
        raise StopBeforeSSH('STOP_BEFORE_SSH')
    boundary.local_fixture_boundary=True
    argv=['validation_entry.py','--mode','real','--approval',str(ap),'--transport',str(tp),'--output',str(out/'send_boundary')]
    with patch.object(entry,'transport',boundary),patch.object(sys,'argv',argv):
        try:entry.main()
        except StopBeforeSSH:pass
        else:raise AssertionError('entry did not stop at boundary')
    assert len(sent)==1 and sent[0]['case']=='REAL'
    assert not list(ROOT.glob('USER_*APPROVAL*')) and not list(ROOT.glob('execution_*'))
    result.update(send_boundary=sent,entry_argv=argv,external_calls=calls,SSH_started=False,SDK_executed=False,
                  native_linux_executed=False,before=before,after={n:sha(ROOT/n) for n in before})
    assert result['before']==result['after']
    for mode in ('REAL','VALIDATION'):
        p=json.loads((ROOT/('APPROVAL_PENDING_'+mode+'.json')).read_text())
        assert not p['approved'] and not p['server_execution_approved'] and not p['production_authorized']
        assert p['manifest_sha256']==sha(ROOT/'FILES.json') and p['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
    result.update(finished_ns=time.time_ns(),exit_code=0,manifest_sha256=sha(ROOT/'FILES.json'),
                  plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'))
    put(out/'RESULT.json',result)
    print(json.dumps(result,ensure_ascii=True,allow_nan=False))
    return 0
if __name__=='__main__':raise SystemExit(main())
