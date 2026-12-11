"""Only local stdlib and synthetic interfaces; no SDK, Linux operation or SSH."""
import ast
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
import contract
import prepare_stdin
import protocol
import validation_entry
from comparison.forward_capture import capture_forward
from comparison.compare_worker import verdict,check_pairs,check_batch_identity
from comparison import compare_worker

ROOT=Path(__file__).parent


def fixture(mode):
    return {'approved':True,'server_execution_approved':True,'production_authorized':False,
        'fixture_scope':'LOCAL_TEST_FIXTURE_NO_SERVER_PERMISSION','test_only':True,
        'entry':'real_comparison' if mode=='real' else 'validation_v1_v8',
        'cases':['REAL'] if mode=='real' else list(contract.CASES),
        'manifest_sha256':hashlib.sha256((ROOT/'FILES.json').read_bytes()).hexdigest(),
        'comparison_plan_sha256':hashlib.sha256((ROOT/'comparison/COMPARISON_PLAN.json').read_bytes()).hexdigest(),
        'approval_basis':{'text':'本机合成批准，仅到发送边界；禁止服务器执行','is_actual_user_execution_approval':False}}


class LocalSendBoundary(RuntimeError):pass


class UnifiedEntryTests(unittest.TestCase):
    def exercise(self,mode,mutation=None):
        calls=[]
        with tempfile.TemporaryDirectory(prefix='真实中文-比较-') as tmp:
            tmp=Path(tmp);record=fixture(mode)
            if mutation:mutation(record)
            ap=tmp/'中文批准.json';ap.write_text(json.dumps(record,ensure_ascii=True),encoding='ascii')
            tp=tmp/'中文连接配置.json';tp.write_bytes((ROOT/'TRANSPORT_ASCII.json').read_bytes())
            self.assertEqual(json.loads(ap.read_text()),record) # actual cp936 default decoding
            def boundary(argv,data,disconnect=False,case='V1'):
                tree=ast.parse(data);assign=next(n for n in tree.body if isinstance(n,ast.Assign) and n.targets[0].id=='B')
                b=ast.literal_eval(assign.value)
                self.assertEqual(set(b['science']),set(prepare_stdin.SCIENCE))
                p=contract.profile(case)
                self.assertEqual(b['execution_binding']['comparison_plan_sha256'],record['comparison_plan_sha256'])
                source=b['sources']['linux_kernel.py']
                self.assertLess(source.index("guard = landlock(['/tmp','/dev/shm'])"),source.index('from compare_worker import run'))
                self.assertIn('from exact_inputs import compare,selftest',b['science']['compare_worker.py'])
                self.assertIn('model.predict(batch)',b['science']['forward_capture.py'])
                calls.append({'mode':mode,'case':case,'argv':argv,'payload_bytes':len(data),
                    'payload_sha256':hashlib.sha256(data).hexdigest(),'profile':p,
                    'science':b['science_sha256'],'execution_binding':b['execution_binding'],
                    'stop':'STOP_BEFORE_SSH','actual_sdk_called':False})
                raise LocalSendBoundary('STOP_BEFORE_SSH')
            boundary.local_fixture_boundary=True
            argv=['entry','--mode',mode,'--approval',str(ap),'--transport',str(tp),'--output',str(tmp/'输出')]
            with patch.object(sys,'argv',argv),patch.object(validation_entry,'transport',boundary):
                try:validation_entry.main()
                except (PermissionError,LocalSendBoundary) as exc:result={'type':type(exc).__name__,'text':str(exc)}
                else:raise AssertionError('must stop or reject, never complete server work')
            print(json.dumps({'test':'ACTUAL_FINAL_MAIN_REAL_PUBLIC_KEYGEN_ONLY','mode':mode,
                'python':sys.version,'default_encoding':__import__('locale').getpreferredencoding(False),
                'argv':argv,'approval':record,'calls':calls,'result':result},ensure_ascii=True))
        return calls,result
    def test_actual_validation_boundary(self):self.assertEqual(len(self.exercise('validation')[0]),1)
    def test_actual_real_boundary(self):self.assertEqual(len(self.exercise('real')[0]),1)
    def test_false_approval_rejects_before_send(self):self.assertEqual(self.exercise('real',lambda r:r.update(approved=False))[0],[])
    def test_wrong_mode_rejects_before_send(self):self.assertEqual(self.exercise('real',lambda r:r.update(entry='validation_v1_v8'))[0],[])
    def test_wrong_manifest_rejects_before_send(self):self.assertEqual(self.exercise('real',lambda r:r.update(manifest_sha256='0'*64))[0],[])
    def test_wrong_plan_rejects_before_send(self):self.assertEqual(self.exercise('real',lambda r:r.update(comparison_plan_sha256='0'*64))[0],[])
    def test_missing_file_rejects_before_send(self):
        with tempfile.TemporaryDirectory() as t:
            argv=['entry','--mode','real','--approval',str(Path(t)/'absent'),'--transport','unused','--output','unused']
            with patch.object(sys,'argv',argv),patch.object(validation_entry,'transport') as transport:
                with self.assertRaises(FileNotFoundError):validation_entry.main()
                transport.assert_not_called()
    def test_local_fixture_cannot_use_real_transport(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'a.json';p.write_text(json.dumps(fixture('real')),encoding='ascii')
            argv=['entry','--mode','real','--approval',str(p),'--transport','unused','--output','unused']
            with patch.object(sys,'argv',argv):
                with self.assertRaises(PermissionError):validation_entry.main()


class ForwardTests(unittest.TestCase):
    def test_capture_actual_adapter_over_explicit_synthetic_methods(self):
        operations=[]
        class Model:
            def _on_before_batch_transfer(self,b,i):operations.append('before');return dict(b,before=True)
            def predict(self,b):operations.append('predict');return self.forward(b)
            def forward(self,b):raise AssertionError('FORWARD_BODY_MUST_NEVER_RUN')
        class Precision:
            def convert_input(self,b):operations.append('convert_input');return b
        class Strategy:
            def batch_to_device(self,b,dataloader_idx):operations.extend(['transfer','after']);return dict(b,after=True)
        m=Model();trace=[];b={'id':'固定目标','slots':[2,1]}
        out=capture_forward(m,Precision(),Strategy(),b,trace)
        self.assertEqual(out,{'id':'固定目标','slots':[2,1],'before':True,'after':True})
        self.assertEqual(operations,['convert_input','before','transfer','after','predict']);self.assertNotIn('forward',m.__dict__)
        print(json.dumps({'test':'capture_adapter_synthetic_native_objects','operations':operations,'trace':trace,
                          'output':out,'native_scientific_library_executed':False},ensure_ascii=True))
    def test_missing_forward_call_is_error(self):
        m=types.SimpleNamespace(_on_before_batch_transfer=lambda b,i:b,predict=lambda b:None)
        with self.assertRaises(RuntimeError):capture_forward(m,types.SimpleNamespace(convert_input=lambda b:b),
            types.SimpleNamespace(batch_to_device=lambda b,**kw:b),{},[])
    def test_batch_identity_missing_or_wrong_rejects(self):
        good={'batch_size':1,'input_dict':{'scenario_id':['s'],'center_objects_id':['t']}}
        check_batch_identity(good,'s','t')
        for path,val in [('scenario_id',['wrong']),('center_objects_id',['wrong']),('center_objects_id',['t','t'])]:
            b=copy.deepcopy(good);b['input_dict'][path]=val
            with self.assertRaises(RuntimeError):check_batch_identity(b,'s','t')
    def test_exact_counts_required(self):
        self.assertEqual(verdict({'autobot':1463,'wayformer':1463},151,False),'EXACT_MATCH_ALL')
        for count,scene in [({'autobot':1462,'wayformer':1463},151),({'autobot':1463,'wayformer':1463},150)]:
            with self.assertRaises(RuntimeError):verdict(count,scene,False)
    def test_difference_never_match(self):self.assertEqual(verdict({'autobot':1,'wayformer':1},1,True),'DIFFERENCES_BRANCH_3')
    def test_pairs_all_and_duplicate_reject(self):
        pairs=json.loads((ROOT/'comparison/pairs.json').read_text(encoding='utf-8'));check_pairs(pairs)
        pairs[1]=pairs[0]
        with self.assertRaises(RuntimeError):check_pairs(pairs)
    def test_scientific_modules_not_imported(self):
        for n in ('torch','numpy','h5py','pytorch_lightning','unitraj'):self.assertNotIn(n,sys.modules)
    def test_real_profile_not_validation_lifetime(self):
        p=contract.profile('REAL')
        self.assertEqual(p['worker_seconds'],3600);self.assertEqual(p['namespace_seconds'],4500)
        self.assertGreater(p['scope_seconds'],p['namespace_seconds']+8)
        self.assertGreater(p['parent_seconds'],p['scope_seconds']+5)
        self.assertGreater(p['local_wrapper_seconds'],p['transport_seconds'])
        self.assertIn('RuntimeMaxSec=4520s',contract.scope_argv('REAL','python','B',1))
        self.assertEqual(contract.profile('V1')['scope_seconds'],45)
    def test_actual_namespace_return_expression_preserves_branch3(self):
        tree=ast.parse((ROOT/'linux_kernel.py').read_text(encoding='utf-8'))
        fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_namespace')
        final=fn.body[-1]
        self.assertIsInstance(final,ast.Return)
        expression=compile(ast.Expression(final.value),'actual_namespace_final_return','eval')
        for case,code,expected in [('REAL',3,3),('REAL',0,0),('REAL',1,1),('REAL',-9,1),('V1',3,1),('V1',0,0)]:
            self.assertEqual(eval(expression,{},dict(case=case,outcome={'exit_code':code})),expected)
    def test_payload_within_existing_bootstrap_limit(self):
        raw=json.dumps(prepare_stdin.bundle(ROOT)).encode();self.assertLessEqual(len(raw),2097152)
    def test_all_native_sources_bound_no_upstream_replacement(self):
        bindings=json.loads((ROOT/'comparison/CONSUMER_BINDINGS.json').read_text(encoding='utf-8'))
        paths=[x['path'] for x in bindings['files']]
        for suffix in ('torch/utils/data/dataloader.py','pytorch_lightning/core/module.py',
            'pytorch_lightning/trainer/connectors/data_connector.py','lightning_fabric/plugins/precision/precision.py',
            'unitraj/models/autobot/autobot.py','unitraj/models/wayformer/wayformer.py'):
            self.assertTrue(any(p.endswith(suffix) for p in paths),suffix)


class ScientificLoopSyntheticTests(unittest.TestCase):
    """Exercise actual loop/state/counters; ONLY scientific interfaces are explicit fakes."""
    def loop(self,difference=False,fail=False):
        calls=[]
        with tempfile.TemporaryDirectory(prefix='synthetic-loop-no-data-') as t:
            root=Path(t);pkg=root/'pkg';pkg.mkdir();reports=root/'reports';reports.mkdir()
            pairs=[]
            for i in range(151):
                count=10 if i<104 else 9
                targets=['target-'+str(j) for j in range(count)]
                pairs.append({'identity':['synthetic-record',i],'scenario_id':'s'+str(i),'targets':targets,
                              'old':{'path':'SYNTHETIC_OLD','sha256':'fixture'},
                              'new':{'path':'SYNTHETIC_NEW','sha256':'fixture'}})
            (pkg/'pairs.json').write_text(json.dumps(pairs),encoding='ascii')
            for m in ('autobot','wayformer'):
                (pkg/(m+'_read_config.json')).write_text('{}',encoding='ascii')
                (pkg/(m+'_model_config.json')).write_text('{}',encoding='ascii')
            lookup={p['scenario_id']:p['targets'] for p in pairs}
            class Dataset:
                def __init__(self,sid,side):self.sid=sid;self.side=side
                def __getitem__(self,i):return {'scenario_id':self.sid,'center_objects_id':lookup[self.sid][i],'side':self.side}
                def collate_fn(self,rows):
                    r=rows[0];return {'batch_size':1,'input_dict':{'scenario_id':[r['scenario_id']],
                        'center_objects_id':[r['center_objects_id']]},'value':1 if difference and r['side']=='SYNTHETIC_NEW' else 0}
            class View:
                def __init__(self,model,config,path,sid):
                    calls.append(['SceneView',model,path,sid]);self.model=model;self.sid=sid
                    if fail and model=='autobot':raise RuntimeError('SYNTHETIC_IMPORT_OR_FIRST_SCENE_ERROR')
                    self.index={tid:i for i,tid in enumerate(lookup[sid])};self.native_order=list(self.index)
                    self.key_orders={tid:['scenario_id','center_objects_id'] for tid in self.index}
                    self.buffer=types.SimpleNamespace(peak=100);self.filter_calls=[];self.warnings=[];self.seconds=0
                    self.dataset=Dataset(sid,path)
                def close(self):calls.append(['close',self.model,self.sid])
            class Loader:
                def __init__(self,dataset,**kw):
                    self.dataset=dataset;self.kw=kw
                    if (kw['batch_size'],kw['num_workers'],kw['pin_memory'],kw['drop_last'])!=(1,0,False,False):
                        raise AssertionError('actual loader options changed')
                def __iter__(self):
                    for i in self.kw['sampler']:yield self.kw['collate_fn']([self.dataset[i]])
            class Route:
                def __init__(self,m,c):self.model=m;self.constructor_evidence={'synthetic':True}
                def capture(self,b):calls.append(['capture',self.model]);return b,['SYNTHETIC_ONLY']
            deps=({},lambda a,b:[] if a==b else [{'path':'value','kind':'synthetic_difference'}],
                  lambda:{'synthetic':True},lambda:{'synthetic':True},View,Route,Loader)
            fake_resource=types.SimpleNamespace(RUSAGE_SELF=0,getrusage=lambda x:types.SimpleNamespace(ru_maxrss=1))
            with patch.object(compare_worker,'load_dependencies',return_value=deps), \
                 patch.object(compare_worker,'sha',return_value='fixture'),patch.dict(sys.modules,{'resource':fake_resource}):
                result=compare_worker.run(pkg,reports,{'comparison_plan_sha256':'fixture'})
            events=[json.loads(x) for x in (reports/'events.jsonl').read_text().splitlines()]
            print(json.dumps({'test':'ACTUAL_LOOP_SYNTHETIC_INTERFACES','difference':difference,'fail':fail,
                'status':result['status'],'counts':result['target_pairs'],'scenes':result['scene_pairs_completed'],
                'call_counts':{k:sum(row[0]==k for row in calls) for k in ('SceneView','capture','close')},
                'first_calls':calls[:5],'last_calls':calls[-5:],'event_count':len(events),
                'native_sdk_or_scene_access':False}))
            return result,calls
    def test_complete_actual_loop_closes_all_counts(self):
        result,calls=self.loop();self.assertEqual(result['status'],'EXACT_MATCH_ALL')
        self.assertEqual(sum(x[0]=='capture' for x in calls),5852)
    def test_difference_finishes_current_both_models_only(self):
        result,calls=self.loop(difference=True);self.assertEqual(result['status'],'DIFFERENCES_BRANCH_3')
        self.assertEqual(result['target_pairs'],{'autobot':10,'wayformer':10})
        self.assertEqual(sum(x[0]=='SceneView' for x in calls),4)
    def test_first_scene_error_stops_no_next_model(self):
        result,calls=self.loop(fail=True);self.assertEqual(result['status'],'STOPPED')
        self.assertEqual(result['target_pairs'],{'autobot':0,'wayformer':0})
        self.assertEqual(len(calls),1)


if __name__=='__main__':unittest.main(verbosity=2)
