"""Bounded stdlib loading checks and actual REAL main stopped before SSH."""
import ast
import contextlib
import hashlib
import importlib
import io
import json
import locale
from pathlib import Path
import sys
import tempfile
import time
import types
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'real_candidate_v0_5'
sys.path.insert(0,str(ROOT/'comparison'))
import compare_worker as worker

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')
class Events:
    def __init__(self):self.rows=[]
    def emit(self,kind,**kw):self.rows.append(dict(kind=kind,**kw))

def fixture(root):
    files={
        'unitraj/datasets/__init__.py':"raise RuntimeError('registry must not execute')\n",
        'unitraj/models/__init__.py':"raise RuntimeError('registry must not execute')\n",
        'unitraj/models/autobot/__init__.py':'','unitraj/models/wayformer/__init__.py':'',
        'unitraj/models/base_model/__init__.py':'','unitraj/utils/__init__.py':'',
        'unitraj/datasets/base_dataset.py':'class BaseDataset: pass\n',
        'unitraj/models/autobot/autobot.py':'class AutoBotEgo: pass\n'}
    for n,s in files.items():
        p=root/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
    return {'files':[{'path':str(root/n),'sha256':sha(root/n)} for n in files]}

@contextlib.contextmanager
def isolated_modules():
    assert not any(n=='unitraj' or n.startswith('unitraj.') for n in sys.modules)
    try:yield
    finally:
        for n in list(sys.modules):
            if n=='unitraj' or n.startswith('unitraj.'):del sys.modules[n]

def fixture_case(kind):
    with tempfile.TemporaryDirectory(prefix='selected-package-stdlib-') as temp, isolated_modules():
        root=Path(temp).resolve();bindings=fixture(root);events=Events()
        if kind=='preloaded_conflict':sys.modules['unitraj']=types.ModuleType('unitraj')
        if kind=='new_root_initializer':(root/'unitraj/__init__.py').write_text('unexpected=1\n',encoding='ascii')
        if kind=='wrong_registry_hash':bindings['files'][0]['sha256']='0'*64
        if kind=='nonempty_target_initializer':
            path=root/'unitraj/models/autobot/__init__.py';path.write_text('unexpected=1\n',encoding='ascii')
            for row in bindings['files']:
                if row['path']==str(path):row['sha256']=sha(path)
        try:
            with patch.object(worker,'UNITRAJ_ROOT',str(root)):
                shells=worker.install_selected_packages(root,bindings,events)
                dataset=importlib.import_module('unitraj.datasets.base_dataset')
                model=importlib.import_module('unitraj.models.autobot.autobot')
                if kind=='wrong_native_origin':model.__file__=str(root/'outside.py')
                if kind=='wrong_class_module':model.AutoBotEgo.__module__='foreign.module'
                worker.audit_selected_imports(root,bindings,shells,events,[
                    (dataset.BaseDataset,'unitraj.datasets.base_dataset'),
                    (model.AutoBotEgo,'unitraj.models.autobot.autobot')])
            status='ACCEPTED'
            assert kind=='positive',kind
            return {'case':kind,'status':status,'observations':events.rows,
                    'native_sdk':False,'fixture':'stdlib classes; actual loader and native Python import'}
        except RuntimeError as exc:
            assert kind!='positive',str(exc)
            return {'case':kind,'status':'REJECTED','error':str(exc),'observations':events.rows,'native_sdk':False}

def main():
    out=ROOT/'local_basic_01'
    if out.exists():raise FileExistsError('preserve previous local evidence')
    out.mkdir();started=time.time_ns();calls=[]
    def audit(event,args):
        if event=='socket.connect':raise PermissionError('no network in local checks')
        if event=='subprocess.Popen':
            executable,argv=args[0],args[1]
            program=str(executable or (argv[0] if not isinstance(argv,str) else argv.split(' ',1)[0]))
            calls.append({'program':program,'argv':argv})
            if Path(program).name.lower() not in ('ssh-keygen','ssh-keygen.exe'):
                raise PermissionError('only registered public host-key lookup permitted')
        if event=='import' and args[0].split('.')[0] in ('torch','pytorch_lightning','h5py','numpy','omegaconf'):
            raise PermissionError('SDK imports prohibited in local check')
    sys.addaudithook(audit)
    manifest=json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'))
    before={n:sha(ROOT/n) for n in manifest['files']}
    assert before==manifest['files']
    compiled=[]
    for n in before:
        if n.endswith('.py'):compile((ROOT/n).read_bytes(),n,'exec');compiled.append(n)
    result={'started_ns':started,'python':sys.version,'executable':sys.executable,
            'encoding':locale.getpreferredencoding(False),'compiled':compiled,'cases':[]}
    for kind in ('positive','preloaded_conflict','new_root_initializer','wrong_registry_hash',
                 'nonempty_target_initializer','wrong_native_origin','wrong_class_module'):
        row=fixture_case(kind);result['cases'].append(row);print(json.dumps(row,ensure_ascii=True))
    plan=json.loads((ROOT/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    assert all(sha(ROOT/'comparison'/n)==h for n,h in plan['inputs'].items())
    old_manifest=json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    preserved=[n for n in before if n.startswith('comparison/') and n not in (
        'comparison/compare_worker.py','comparison/CONSUMER_BINDINGS.json','comparison/COMPARISON_PLAN.json')]
    assert all(before[n]==old_manifest['files'][n] for n in preserved)
    shell=json.loads((ROOT/'SHELL_UNCHANGED.json').read_text(encoding='utf-8'))
    assert all(sha(ROOT/n)==sha(OLD/n)==row['v06'] for n,row in shell.items())
    assert not list(ROOT.glob('USER_*APPROVAL*'))
    assert not list(ROOT.glob('execution_*'))
    for mode in ('REAL','VALIDATION'):
        pending=json.loads((ROOT/('APPROVAL_PENDING_'+mode+'.json')).read_text())
        assert not pending['approved'] and not pending['server_execution_approved'] and not pending['production_authorized']
        assert pending['manifest_sha256']==sha(ROOT/'FILES.json')
        assert pending['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
    # Only transport is replaced. The real entry parses Unicode evidence, hashes all
    # files, runs actual public ssh-keygen and builds the exact science payload.
    import validation_entry as entry
    import contract
    record=json.loads((ROOT/'APPROVAL_PENDING_REAL.json').read_text())
    record.update(approved=True,server_execution_approved=True,fixture_scope='LOCAL_TEST_FIXTURE',
                  approval_basis='\u4ec5\u672c\u673a\u5408\u6210\u6279\u51c6\uff0c\u7981\u6b62SSH')
    approve_path=out/'\u5408\u6210\u6279\u51c6.json';put(approve_path,record)
    transport_path=out/'\u8fde\u63a5\u53c2\u6570.json'
    put(transport_path,json.loads((ROOT/'TRANSPORT_ASCII.json').read_text()))
    send=[]
    class StopBeforeSSH(RuntimeError):pass
    def stopped(argv,data,disconnect=False,case='V1'):
        tree=ast.parse(data)
        bundle=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                    and any(isinstance(t,ast.Name) and t.id=='B' for t in n.targets))
        assert bundle['science']['compare_worker.py']==(ROOT/'comparison/compare_worker.py').read_text(encoding='utf-8')
        assert all(hashlib.sha256(s.encode()).hexdigest()==bundle['science_sha256'][n]
                   for n,s in bundle['science'].items())
        send.append({'case':case,'argv':argv,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
                     'execution_binding':bundle['execution_binding'],'profile':contract.profile(case),
                     'science_files':bundle['science_sha256'],'stop':'STOP_BEFORE_SSH'})
        raise StopBeforeSSH('STOP_BEFORE_SSH')
    stopped.local_fixture_boundary=True
    argv=['validation_entry.py','--approval',str(approve_path),'--transport',str(transport_path),
          '--output',str(out/'send_boundary'),'--mode','real']
    with patch.object(entry,'transport',stopped),patch.object(sys,'argv',argv):
        try:entry.main()
        except StopBeforeSSH as exc:result['entry_stop']=str(exc)
        else:raise AssertionError('actual main did not reach the stopped boundary')
    assert len(send)==1 and send[0]['case']=='REAL'
    result.update(entry_argv=argv,send_boundary=send,external_calls=calls,
                  scientific_files_unchanged=preserved,shared_runtime_unchanged=shell,
                  SDK_or_Linux_executed=False,SSH_started=False,
                  manifest_sha256=sha(ROOT/'FILES.json'),plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'))
    result['before']=before;result['after']={n:sha(ROOT/n) for n in before}
    assert result['before']==result['after']
    assert all(sha(OLD/n)==h for n,h in old_manifest['files'].items())
    result.update(finished_ns=time.time_ns(),old_package_unchanged=True,exit_code=0)
    put(out/'RESULT.json',result)
    print(json.dumps({'exit_code':0,'fixture_cases':len(result['cases']),
                      'real_boundary_calls':len(send),'manifest_sha256':result['manifest_sha256'],
                      'plan_sha256':result['plan_sha256']},ensure_ascii=True))
    return 0
if __name__=='__main__':raise SystemExit(main())
