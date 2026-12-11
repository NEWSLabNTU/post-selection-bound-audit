"""Controls of actual S8 generated authority, mapping and saved transport bytes; no SSH."""
import ast,copy,datetime,hashlib,json,os
from pathlib import Path
import native_driver as d
rows=[]
def ok(name,value):
    assert value,name
    rows.append(dict(name=name,passed=True))
def deny(name,fn,*args):
    try:fn(*args)
    except ValueError as e:rows.append(dict(name=name,passed=True,rejection=str(e)));return
    raise AssertionError(name+' accepted')
local=d.load(d.C/'LOCAL_CONTINUATION.json')
a,plan=d.validate_binding(local)
ok('original and new local identities independently authenticated',True)
for field in ('s8_sha256','remote_approval_sha256','prepared_stdout_sha256'):
    bad=copy.deepcopy(local);bad[field]='0'*64;deny(field,d.validate_binding,bad)
bad=copy.deepcopy(local);bad['local_pins']['native_driver.py']='0'*64;deny('new driver mismatch',d.validate_binding,bad)
prior=d.load(d.S7/'PLAN.json')
bad=copy.deepcopy(plan);bad['local_roots']['F4a']=prior['local_roots']['F4a'];deny('old occupied mapping rejected',d.validate_mapping,bad,prior)
bad=copy.deepcopy(plan);bad['remote_root']+='_other';deny('different remote destination rejected',d.validate_mapping,bad,prior)
infos=d.prepared_records()
ok('all actual S7 archives available in original order',[i['case'] for i in infos]==plan['cases'])
for info in infos:
    files=d.verify_archive(info)
    ok(info['case']+' saved member set',set(files)==set(info['members']))
    ok(info['case']+' local root absent',not os.path.lexists(plan['local_roots'][info['case']]))
first=infos[0]
bad=copy.deepcopy(first);bad['archive_sha256']='0'*64;deny('wrong archive',d.verify_archive,bad)
bad=copy.deepcopy(first);bad['members'].pop(next(iter(bad['members'])));deny('missing member',d.verify_archive,bad)
bad=copy.deepcopy(first);bad['members'][next(iter(bad['members']))]='0'*64;deny('changed member',d.verify_archive,bad)
ok('baseline exact bytes',d.sha(d.C/'SYNTHETIC_BASELINE.md')==d.sha(d.S7/'SYNTHETIC_BASELINE.md'))
for version in ('revision11','revision12'):
    src=d.B/('amendment04_'+version+'_candidate/amendment04/cl286_controller.py')
    tree=ast.parse(src.read_text(encoding='utf8'))
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='bounded_evidence']
    assert len(funcs)==1
    scope=dict(Path=Path,hashlib=hashlib)
    exec(compile(ast.Module(body=funcs,type_ignores=[]),str(src),'exec'),scope)
    for case,root in plan['local_roots'].items():
        for reconnect in (False,True):
            got=scope['bounded_evidence'](Path(root)/'task','truth_run_01','x'*100,False,reconnect)
            length=len(str(got))+len('/connections/'+'0'*24+'_nvidia-smi/connection_failure.json')
            ok(version+' '+case+' bounded '+str(reconnect),length<=240)
    deny(version+' overlong root',scope['bounded_evidence'],Path('D:/')/('x'*220),'truth_run_01','x'*100,False,False)
start=datetime.datetime.fromisoformat(a['not_before_utc']);end=datetime.datetime.fromisoformat(a['expires_at_utc'])
d.validate_time(a,start);ok('inclusive original start',True)
deny('before start',d.validate_time,a,start-datetime.timedelta(microseconds=1))
deny('exclusive original expiry',d.validate_time,a,end)
d.gate(d.S7/'APPROVAL.json',starting=True)
ok('current original window and desktop capacity',True)
d.save(d.C/'records/BINDING_CONTROLS.json',dict(passed=True,checks=rows))
print(json.dumps(dict(passed=True,checks=len(rows))))
